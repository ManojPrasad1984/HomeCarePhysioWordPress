<?php
/**
 * Plugin Name: HCP One-time Page Sync
 * Description: Temporary. Updates/creates the Home Care Physio pages (by slug) from the bundled import XML and applies basic site settings. Delete after use.
 * Version: 2.0
 */
if (!defined('ABSPATH')) exit;

add_action('admin_menu', function () {
  add_management_page('HCP Page Sync', 'HCP Page Sync', 'manage_options', 'hcp-page-sync', 'hcp_page_sync_screen');
});

function hcp_page_sync_screen() {
  if (!current_user_can('manage_options')) wp_die('No access');
  echo '<div class="wrap"><h1>HCP Page Sync</h1>';
  if (isset($_POST['hcp_run']) && check_admin_referer('hcp_page_sync')) {
    echo '<pre id="hcp-log">' . esc_html(hcp_page_sync_run()) . '</pre>';
  } else {
    echo '<form method="post">';
    wp_nonce_field('hcp_page_sync');
    echo '<p>Updates or creates the pages in the bundled XML (matched by slug) and applies site settings.</p>';
    echo '<p><button class="button button-primary" name="hcp_run" value="1" id="hcp-run">Run page sync</button></p></form>';
  }
  echo '</div>';
}

function hcp_set_option($name, $value, &$log) {
  $old = get_option($name);
  if ($old != $value) { update_option($name, $value); $log .= "SET $name: " . var_export($old, true) . " -> " . var_export($value, true) . "\n"; }
  else { $log .= "KEEP $name = " . var_export($old, true) . "\n"; }
}

function hcp_page_sync_run() {
  kses_remove_filters();
  $xml = simplexml_load_file(__DIR__ . '/home-care-physio-import.xml', 'SimpleXMLElement', LIBXML_NOCDATA);
  if (!$xml) return 'Could not read XML';
  $ns = $xml->getNamespaces(true);
  $log = '';
  foreach ($xml->channel->item as $item) {
    $wp = $item->children($ns['wp']);
    $slug = (string) $wp->post_name;
    $content = (string) $item->children($ns['content'])->encoded;
    $data = ['post_title' => (string) $item->title, 'post_content' => $content, 'post_status' => 'publish', 'menu_order' => (int) $wp->menu_order];
    $pages = get_posts(['name' => $slug, 'post_type' => 'page', 'post_status' => ['publish', 'draft', 'pending', 'private', 'future'], 'numberposts' => 2]);
    if (count($pages) > 1) { $log .= "SKIP $slug: found " . count($pages) . " pages\n"; continue; }
    if (count($pages) === 1) {
      $id = $pages[0]->ID; $was = $pages[0]->post_status;
      $r = wp_update_post(wp_slash(['ID' => $id] + $data), true);
      $verb = $was === 'publish' ? 'UPDATED' : "UPDATED (was $was)";
    } else {
      $r = wp_insert_post(wp_slash($data + ['post_type' => 'page', 'post_name' => $slug, 'comment_status' => 'closed', 'ping_status' => 'closed']), true);
      $verb = 'CREATED';
    }
    if (is_wp_error($r)) { $log .= "ERROR $slug: " . $r->get_error_message() . "\n"; continue; }
    $id = (int) $r;
    $n = 0;
    foreach ($wp->postmeta as $pm) {
      $k = (string) $pm->meta_key;
      if (in_array($k, ['_hcp_meta_description', '_hcp_schema_json', '_hcp_front_page'], true)) { update_post_meta($id, $k, wp_slash((string) $pm->meta_value)); $n++; }
    }
    clean_post_cache($id);
    $log .= "$verb $slug (#$id, slug now " . get_post_field('post_name', $id) . "): " . strlen($content) . " bytes, $n meta\n";
  }

  // Privacy policy page setting
  $pp = get_page_by_path('privacy-policy');
  if ($pp) hcp_set_option('wp_page_for_privacy_policy', (string) $pp->ID, $log);

  // Settings
  hcp_set_option('timezone_string', 'Europe/London', $log);
  hcp_set_option('gmt_offset', '', $log);
  hcp_set_option('default_comment_status', 'closed', $log);
  hcp_set_option('default_ping_status', 'closed', $log);
  hcp_set_option('default_pingback_flag', '', $log);
  hcp_set_option('blog_public', '1', $log);
  $tag = get_option('blogdescription');
  if ($tag === '' || stripos($tag, 'just another') !== false) hcp_set_option('blogdescription', 'Physiotherapy at home', $log);
  else $log .= "KEEP blogdescription = '$tag'\n";

  // Default sample content -> trash (recoverable)
  foreach ([['hello-world', 'post'], ['sample-page', 'page']] as $s) {
    $p = get_page_by_path($s[0], OBJECT, $s[1]);
    if ($p && $p->post_status !== 'trash') { wp_trash_post($p->ID); $log .= "TRASHED {$s[1]} {$s[0]} (#{$p->ID})\n"; }
    else $log .= "NONE {$s[1]} {$s[0]}\n";
  }
  $log .= 'front page: ' . get_option('show_on_front') . ' #' . get_option('page_on_front') . "\n";
  if (function_exists('wp_cache_flush')) wp_cache_flush();
  return $log . "DONE\n";
}
