<?php if ( ! defined( 'ABSPATH' ) ) { exit; } ?><!doctype html>
<html <?php language_attributes(); ?>><head><meta charset="<?php bloginfo( 'charset' ); ?>"><meta name="viewport" content="width=device-width,initial-scale=1"><?php wp_head(); ?></head>
<body <?php body_class(); ?>><?php wp_body_open(); ?>
<?php echo hcp_shared_markup( 'header.html' ); // phpcs:ignore WordPress.Security.EscapeOutput.OutputNotEscaped -- curated theme fragment with escaped dynamic URLs. ?>
