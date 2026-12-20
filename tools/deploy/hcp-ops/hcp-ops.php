<?php
/**
 * Plugin Name: HCP One-time Server Check
 * Description: Temporary. Shows server facts and writes robots.txt to the web root. Delete after use.
 * Version: 1.0
 */
if (!defined('ABSPATH')) exit;
add_action('admin_menu', function () {
  add_management_page('HCP Server Check', 'HCP Server Check', 'manage_options', 'hcp-ops', 'hcp_ops_screen');
});
function hcp_ops_robots() {
  return "User-agent: *\nDisallow: /wp-admin/\nAllow: /wp-admin/admin-ajax.php\n\nSitemap: " . home_url('/wp-sitemap.xml') . "\n";
}
function hcp_ops_info() {
  $o = '';
  $o .= 'ABSPATH: ' . ABSPATH . "\n";
  $o .= 'realpath ABSPATH: ' . realpath(ABSPATH) . "\n";
  foreach (['/home/site/wwwroot', '/var/www/wordpress'] as $d) {
    $o .= "$d: exists=" . (is_dir($d) ? 'y' : 'n') . ' writable=' . (is_writable($d) ? 'y' : 'n') . ' robots=' . (file_exists("$d/robots.txt") ? 'y' : 'n') . ' wp-config=' . (file_exists("$d/wp-config.php") ? 'y' : 'n') . "\n";
  }
  foreach (['FORCE_SSL_ADMIN', 'DISALLOW_FILE_EDIT', 'DISALLOW_FILE_MODS', 'WP_DEBUG', 'WP_DEBUG_DISPLAY', 'WP_AUTO_UPDATE_CORE', 'AUTOMATIC_UPDATER_DISABLED'] as $c) {
    $o .= "$c = " . (defined($c) ? var_export(constant($c), true) : '(undefined)') . "\n";
  }
  $wc = WP_CONTENT_DIR;
  $st = @stat($wc);
  $o .= "wp-content perms: " . substr(sprintf('%o', fileperms($wc)), -4) . ' owner uid=' . ($st ? $st['uid'] : '?') . ' php uid=' . (function_exists('posix_geteuid') ? posix_geteuid() : '?') . "\n";
  $o .= 'uploads perms: ' . substr(sprintf('%o', @fileperms($wc . '/uploads')), -4) . "\n";
  $o .= 'wp-config perms: ' . substr(sprintf('%o', @fileperms(ABSPATH . 'wp-config.php')), -4) . "\n";
  $o .= 'is_ssl: ' . (is_ssl() ? 'y' : 'n') . ' | home: ' . home_url() . ' | siteurl: ' . site_url() . "\n";
  $o .= 'PHP ' . PHP_VERSION . ' | display_errors=' . ini_get('display_errors') . "\n";
  return $o;
}
function hcp_ops_screen() {
  if (!current_user_can('manage_options')) wp_die('No access');
  echo '<div class="wrap"><h1>HCP Server Check</h1>';
  $log = '';
  if (isset($_POST['hcp_robots']) && check_admin_referer('hcp_ops')) {
    $body = hcp_ops_robots();
    foreach (['/home/site/wwwroot', rtrim(ABSPATH, '/')] as $d) {
      if (is_dir($d) && is_writable($d)) {
        $f = "$d/robots.txt";
        if (file_exists($f)) { @copy($f, "$d/robots.txt.bak-" . date('Ymd-His')); }
        $ok = file_put_contents($f, $body);
        $log .= "WROTE $f: " . ($ok !== false ? "$ok bytes" : 'FAILED') . "\n";
      } else { $log .= "SKIP $d (missing or not writable)\n"; }
    }
  }
  echo '<pre id="hcp-ops">' . esc_html($log . hcp_ops_info()) . '</pre>';
  echo '<form method="post">'; wp_nonce_field('hcp_ops');
  echo '<p><button class="button button-primary" name="hcp_robots" value="1" id="hcp-robots">Write robots.txt</button></p></form></div>';
}
