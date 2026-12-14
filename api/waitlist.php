<?php
/**
 * Snapnotch waitlist.
 *
 * Posts land in the shared `waitlist` table (sql/010_waitlist.sql) in the MySQL
 * database Bondi already uses. Every row is product = 'snapnotch'. Wiggle writes
 * product = 'wiggle' to the same table. Bondi's own `signups` table is not used:
 * it is one email per row, and Bondi's admin counts every row in it.
 *
 * Credentials are config.php in the directory that contains this site (the parent
 * of public_html). That file is never in git. config.sample.php in the repo names
 * the keys. A local test can point SNAPNOTCH_CONFIG at a copy of that file.
 */

declare(strict_types=1);

const PRODUCT = 'snapnotch';

function success_message(string $name): string
{
    $name = rtrim($name, " \t.");
    return 'You\'re on the waitlist, ' . $name . '. There is no download yet.';
}

if (($_SERVER['REQUEST_METHOD'] ?? '') !== 'POST') {
    header('Allow: POST');
    respond(405, 'Join the waitlist from the form on the page.', false);
}

if (!origin_ok()) {
    respond(403, 'Couldn\'t add you to the waitlist. Try again from snapnotch.app.', false);
}

$input = request_input();
if (trim((string)($input['website'] ?? '')) !== '') {
    // Same answer as a real sign-up. Nothing is saved.
    respond(200, 'You\'re on the waitlist. There is no download yet.', true);
}

$name = trim(preg_replace('/\s+/u', ' ', (string)($input['name'] ?? '')) ?? '');
$email = strtolower(trim((string)($input['email'] ?? '')));
if ($name === '' || mb_strlen($name) > 100) {
    respond(400, 'Enter your name.', false, 'name');
}
if (!filter_var($email, FILTER_VALIDATE_EMAIL) || strlen($email) > 254 || preg_match('/[\r\n]/', $email)) {
    respond(400, 'Enter a valid email address.', false, 'email');
}

$timeZone = trim((string)($input['time_zone'] ?? ''));
if ($timeZone !== '' && !preg_match('#^[A-Za-z0-9_/+-]{1,64}$#', $timeZone)) {
    $timeZone = '';
}

try {
    $db = db();
    rate_limit($db);
    save_signup($db, [
        'email' => $email,
        'name' => $name,
        'page' => page_from_request($input),
        'time_zone' => $timeZone,
        'ip' => client_ip(),
    ]);
} catch (Throwable $error) {
    error_log('Snapnotch waitlist: ' . $error->getMessage());
    respond(503, 'The waitlist isn’t set up yet. Try again later.', false);
}

notify($name, $email, page_from_request($input), $timeZone);
respond(200, success_message($name), true);

function request_input(): array
{
    $length = (int)($_SERVER['CONTENT_LENGTH'] ?? 0);
    if ($length > 8192) {
        respond(413, 'Couldn’t join the waitlist just now. Try again in a minute.', false);
    }
    $type = $_SERVER['CONTENT_TYPE'] ?? '';
    if (str_contains($type, 'application/json')) {
        $raw = file_get_contents('php://input') ?: '';
        if (strlen($raw) > 8192) {
            respond(413, 'Couldn’t join the waitlist just now. Try again in a minute.', false);
        }
        $data = json_decode($raw, true);
        return is_array($data) ? $data : [];
    }
    return $_POST;
}

function wants_json(): bool
{
    $accept = $_SERVER['HTTP_ACCEPT'] ?? '';
    $type = $_SERVER['CONTENT_TYPE'] ?? '';
    return str_contains($type, 'application/json') || str_contains($accept, 'application/json');
}

function respond(int $code, string $message, bool $ok, string $field = ''): never
{
    http_response_code($code);
    header('X-Content-Type-Options: nosniff');
    header('Cache-Control: no-store');
    if (wants_json()) {
        header('Content-Type: application/json; charset=utf-8');
        $payload = ['status' => $ok ? 'ok' : 'error', 'message' => $message];
        if ($field !== '') {
            $payload['field'] = $field;
        }
        echo json_encode($payload, JSON_UNESCAPED_UNICODE);
        exit;
    }
    header('Content-Type: text/html; charset=utf-8');
    $safe = htmlspecialchars($message, ENT_QUOTES | ENT_SUBSTITUTE, 'UTF-8');
    $title = $ok ? 'You’re on the waitlist' : 'Waitlist';
    echo '<!doctype html><html lang="en"><head><meta charset="utf-8">'
        . '<meta name="viewport" content="width=device-width, initial-scale=1">'
        . '<title>' . $title . ' · Snapnotch</title></head>'
        . '<body><main><p class="eyebrow">Snapnotch</p><h1>' . $title . '</h1>'
        . '<p role="' . ($ok ? 'status' : 'alert') . '">' . $safe . '</p>'
        . '<p><a href="/">Back to Snapnotch</a></p></main></body></html>';
    exit;
}

function origin_ok(): bool
{
    $origin = (string)($_SERVER['HTTP_ORIGIN'] ?? '');
    $referer = (string)($_SERVER['HTTP_REFERER'] ?? '');
    $candidate = $origin !== '' ? $origin : $referer;
    if ($candidate === '') {
        return true;
    }
    $host = strtolower((string)parse_url($candidate, PHP_URL_HOST));
    return in_array($host, [
        'snapnotch.app',
        'www.snapnotch.app',
        'trynotchy.app',
        'www.trynotchy.app',
        'localhost',
        '127.0.0.1',
    ], true);
}

function config_path(): string
{
    $env = getenv('SNAPNOTCH_CONFIG');
    if (is_string($env) && $env !== '') {
        return $env;
    }
    // api/waitlist.php → site root → the directory that contains the site.
    return dirname(__DIR__, 2) . '/config.php';
}

function db(): PDO
{
    static $pdo = null;
    if ($pdo instanceof PDO) {
        return $pdo;
    }
    $path = config_path();
    if (!is_file($path)) {
        throw new RuntimeException('Missing config.php outside the site.');
    }
    $config = require $path;
    if (!is_array($config)) {
        throw new RuntimeException('config.php did not return an array.');
    }
    foreach (['db_host', 'db_name', 'db_user', 'db_pass'] as $key) {
        if (!isset($config[$key]) || !is_string($config[$key]) || $config[$key] === '') {
            throw new RuntimeException('config.php is missing ' . $key . '.');
        }
    }
    if (!preg_match('/^[A-Za-z0-9.-]{1,253}$/', $config['db_host'])
        || !preg_match('/^[A-Za-z0-9_-]{1,64}$/', $config['db_name'])
        || !preg_match('/^[A-Za-z0-9_-]{1,80}$/', $config['db_user'])) {
        throw new RuntimeException('config.php has a database name, user, or host this endpoint will not use.');
    }
    $port = isset($config['db_port']) ? (int)$config['db_port'] : 3306;
    if ($port < 1 || $port > 65535) {
        $port = 3306;
    }
    $pdo = new PDO(
        'mysql:host=' . $config['db_host'] . ';port=' . $port . ';dbname=' . $config['db_name'] . ';charset=utf8mb4',
        $config['db_user'],
        $config['db_pass'],
        [
            PDO::ATTR_ERRMODE => PDO::ERRMODE_EXCEPTION,
            PDO::ATTR_DEFAULT_FETCH_MODE => PDO::FETCH_ASSOC,
            PDO::ATTR_EMULATE_PREPARES => false,
        ]
    );
    $pdo->exec("SET time_zone = '+00:00'");
    return $pdo;
}

function client_ip(): string
{
    $forwarded = trim(explode(',', (string)($_SERVER['HTTP_CF_CONNECTING_IP'] ?? ''))[0]);
    if (filter_var($forwarded, FILTER_VALIDATE_IP)) {
        return $forwarded;
    }
    $remote = $_SERVER['REMOTE_ADDR'] ?? '';
    return filter_var($remote, FILTER_VALIDATE_IP) ? $remote : '';
}

function page_from_request(array $input): string
{
    $candidates = [$input['page'] ?? ''];
    $ref = $_SERVER['HTTP_REFERER'] ?? '';
    if (is_string($ref) && $ref !== '') {
        $path = parse_url($ref, PHP_URL_PATH);
        if (is_string($path)) {
            $candidates[] = $path;
        }
    }
    foreach ($candidates as $path) {
        $clean = clean_page($path);
        if ($clean !== null) {
            return $clean;
        }
    }
    return '/';
}

function clean_page(mixed $path): ?string
{
    if (!is_string($path)) {
        return null;
    }
    $path = rawurldecode($path);
    if (strlen($path) > 200 || !str_starts_with($path, '/') || str_contains($path, '..')
        || str_contains($path, '\\') || str_contains($path, '//') || preg_match('/[\s?#]/', $path)
        || !preg_match('#^/[A-Za-z0-9._/-]*$#', $path)) {
        return null;
    }
    return $path;
}

function rate_limit(PDO $db): void
{
    $limit = (int)(getenv('SNAPNOTCH_SIGNUPS_LIMIT') ?: 10);
    if ($limit < 1) {
        $limit = 10;
    }
    $bucket = PRODUCT . ':' . hash('sha256', client_ip());
    $window = gmdate('Y-m-d H:i:s', intdiv(time(), 3600) * 3600);
    $db->prepare(
        'INSERT INTO waitlist_rate_limits (bucket, window_start, hits) VALUES (?, ?, 1)
         ON DUPLICATE KEY UPDATE hits = hits + 1'
    )->execute([$bucket, $window]);
    $read = $db->prepare('SELECT hits FROM waitlist_rate_limits WHERE bucket = ? AND window_start = ?');
    $read->execute([$bucket, $window]);
    if ((int)$read->fetchColumn() > $limit) {
        respond(429, 'Too many sign-ups from this network. Try again in an hour.', false);
    }
}

function save_signup(PDO $db, array $row): void
{
    // product is fixed here. A posted product value is ignored, so this endpoint
    // cannot write a Wiggle or Bondi row.
    $db->prepare(
        'INSERT INTO waitlist (product, email, name, ip, time_zone, page)
         VALUES (?, ?, ?, ?, ?, ?)
         ON DUPLICATE KEY UPDATE
            name = VALUES(name),
            ip = VALUES(ip),
            time_zone = VALUES(time_zone),
            page = VALUES(page),
            updated_at = CURRENT_TIMESTAMP'
    )->execute([
        PRODUCT,
        $row['email'],
        $row['name'],
        $row['ip'] !== '' ? $row['ip'] : '',
        $row['time_zone'] !== '' ? $row['time_zone'] : null,
        $row['page'],
    ]);
}

function notify(string $name, string $email, string $page, string $timeZone): void
{
    if (getenv('SNAPNOTCH_SIGNUPS_MAIL') === '0') {
        return;
    }
    $body = "A Snapnotch waitlist sign-up.\n\n"
        . "product: snapnotch\n"
        . 'name: ' . $name . "\n"
        . 'email: ' . $email . "\n"
        . 'page: ' . $page . "\n"
        . 'time_zone: ' . $timeZone . "\n\n"
        . "The list is the waitlist table in the Bondi MySQL database. Filter product = 'snapnotch'.\n";
    $headers = "MIME-Version: 1.0\r\nContent-Type: text/plain; charset=utf-8\r\nFrom: Snapnotch <hello@jabble.si>\r\n";
    @mail('hello@jabble.si', 'Snapnotch waitlist', $body, $headers);
}
