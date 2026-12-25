<?php
declare(strict_types=1);

header('Content-Type: application/json; charset=utf-8');
header('Access-Control-Allow-Origin: *');
header('Access-Control-Allow-Methods: GET, POST, OPTIONS');
header('Access-Control-Allow-Headers: Content-Type, Accept, MCP-Protocol-Version, Mcp-Session-Id');
header('Cache-Control: no-store');

if ($_SERVER['REQUEST_METHOD'] === 'OPTIONS') {
    http_response_code(204);
    exit;
}

$payload = json_decode((string) file_get_contents(__DIR__ . '/facts.json'), true);
if (!is_array($payload) || !isset($payload['facts'], $payload['tools'])) {
    http_response_code(500);
    echo json_encode(['error' => 'Snapnotch MCP facts are unavailable.']);
    exit;
}

$facts = $payload['facts'];
$tools = $payload['tools'];

function json_out($data, int $status = 200): void
{
    http_response_code($status);
    echo json_encode($data, JSON_UNESCAPED_SLASHES | JSON_UNESCAPED_UNICODE);
    exit;
}

function rpc_error($id, int $code, string $message)
{
    return [
        'jsonrpc' => '2.0',
        'id' => $id,
        'error' => ['code' => $code, 'message' => $message],
    ];
}

function rpc_result($id, $result): array
{
    return [
        'jsonrpc' => '2.0',
        'id' => $id,
        'result' => $result,
    ];
}

function tool_text(array $data): array
{
    return [
        'content' => [
            [
                'type' => 'text',
                'text' => json_encode($data, JSON_UNESCAPED_SLASHES | JSON_UNESCAPED_UNICODE | JSON_PRETTY_PRINT),
            ],
        ],
        'structuredContent' => $data,
        'isError' => false,
    ];
}

function call_tool(string $name, array $facts): ?array
{
    if ($name === 'get_snapnotch_info') {
        return tool_text([
            'name' => $facts['name'],
            'alternateName' => $facts['alternateName'],
            'url' => $facts['url'],
            'description' => $facts['description'],
            'formerNameNote' => $facts['formerNameNote'],
            'unrelatedNote' => $facts['unrelatedNote'],
            'publisher' => $facts['publisher'],
            'availability' => $facts['availability'],
            'previewNote' => $facts['previewNote'],
            'features' => $facts['features'],
            'sisterApps' => $facts['sisterApps'],
        ]);
    }
    if ($name === 'get_contact') {
        return tool_text($facts['contact']);
    }
    if ($name === 'list_guides') {
        return tool_text([
            'guides' => $facts['guides'],
            'compare' => $facts['compare'],
            'pages' => $facts['pages'],
        ]);
    }
    if ($name === 'get_faq') {
        return tool_text(['faq' => $facts['faq']]);
    }
    return null;
}

function handle_rpc($message, array $facts, array $tools)
{
    if (!is_array($message) || ($message['jsonrpc'] ?? null) !== '2.0' || !isset($message['method'])) {
        return rpc_error($message['id'] ?? null, -32600, 'Invalid Request');
    }

    $id = $message['id'] ?? null;
    $method = (string) $message['method'];
    $params = is_array($message['params'] ?? null) ? $message['params'] : [];
    $isNotification = !array_key_exists('id', $message);

    if ($method === 'notifications/initialized' || $method === 'notifications/cancelled') {
        return null;
    }

    if ($method === 'initialize') {
        $requested = (string) ($params['protocolVersion'] ?? '2025-06-18');
        $supported = ['2025-06-18', '2025-03-26', '2024-11-05'];
        $version = in_array($requested, $supported, true) ? $requested : '2025-06-18';
        return rpc_result($id, [
            'protocolVersion' => $version,
            'capabilities' => [
                'tools' => ['listChanged' => false],
            ],
            'serverInfo' => [
                'name' => 'snapnotch',
                'title' => 'Snapnotch',
                'version' => '1.0.0',
            ],
            'instructions' => 'Read-only tools for public Snapnotch site facts. This server does not take payment, capture a screen, or change site state.',
        ]);
    }

    if ($method === 'ping') {
        return rpc_result($id, new stdClass());
    }

    if ($method === 'tools/list') {
        return rpc_result($id, ['tools' => $tools]);
    }

    if ($method === 'tools/call') {
        $name = (string) ($params['name'] ?? '');
        $result = call_tool($name, $facts);
        if ($result === null) {
            return rpc_error($id, -32602, 'Unknown tool');
        }
        return rpc_result($id, $result);
    }

    if ($isNotification) {
        return null;
    }

    return rpc_error($id, -32601, 'Method not found');
}

if ($_SERVER['REQUEST_METHOD'] === 'GET') {
    json_out([
        'name' => 'Snapnotch',
        'version' => '1.0.0',
        'transport' => 'streamable-http',
        'endpoint' => '/mcp/',
        'protocol' => 'JSON-RPC 2.0',
        'methods' => ['initialize', 'tools/list', 'tools/call', 'ping'],
        'tools' => array_map(static fn(array $tool): string => $tool['name'], $tools),
        'serverCard' => '/.well-known/mcp/server-card.json',
    ]);
}

if ($_SERVER['REQUEST_METHOD'] !== 'POST') {
    header('Allow: GET, POST, OPTIONS');
    json_out(['error' => 'Use POST with a JSON-RPC body.'], 405);
}

$raw = (string) file_get_contents('php://input');
$decoded = json_decode($raw, true);
if ($decoded === null) {
    json_out(rpc_error(null, -32700, 'Parse error'), 400);
}

if (array_is_list($decoded)) {
    $replies = [];
    foreach ($decoded as $item) {
        $reply = handle_rpc($item, $facts, $tools);
        if ($reply !== null) {
            $replies[] = $reply;
        }
    }
    if ($replies === []) {
        http_response_code(202);
        exit;
    }
    json_out($replies);
}

$reply = handle_rpc($decoded, $facts, $tools);
if ($reply === null) {
    http_response_code(202);
    exit;
}
json_out($reply);
