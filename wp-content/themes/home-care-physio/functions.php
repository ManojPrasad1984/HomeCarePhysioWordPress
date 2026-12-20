<?php
/** Home Care Physio theme setup. */
if ( ! defined( 'ABSPATH' ) ) { exit; }

/* Turn off the theme and plugin file editors in wp-admin (a common route for attackers with a stolen admin login). */
if ( ! defined( 'DISALLOW_FILE_EDIT' ) ) { define( 'DISALLOW_FILE_EDIT', true ); }

function hcp_setup() {
	add_theme_support( 'title-tag' );
	add_theme_support( 'post-thumbnails' );
	add_theme_support( 'html5', array( 'search-form', 'comment-form', 'comment-list', 'gallery', 'caption', 'style', 'script' ) );
	register_nav_menus( array( 'primary' => __( 'Primary navigation', 'home-care-physio' ) ) );
}
add_action( 'after_setup_theme', 'hcp_setup' );

function hcp_customize_register( $customizer ) {
	$customizer->add_section( 'hcp_contact', array( 'title' => __( 'Home Care Physio contact details', 'home-care-physio' ), 'priority' => 35 ) );
	$fields = array(
		'hcp_phone_display' => array( 'Phone number', '0333 339 9024' ),
		'hcp_phone_link' => array( 'Phone link', '+443333399024' ),
		'hcp_email' => array( 'Email address', 'admins@homecarephysio.co.uk' ),
		'hcp_whatsapp' => array( 'WhatsApp number for quick enquiries (international format, e.g. 447700900123; leave empty to hide the WhatsApp button)', '' ),
	);
	foreach ( $fields as $id => $field ) {
		$customizer->add_setting( $id, array( 'default' => $field[1], 'sanitize_callback' => 'sanitize_text_field' ) );
		$customizer->add_control( $id, array( 'label' => $field[0], 'section' => 'hcp_contact', 'type' => 'text' ) );
	}
}
add_action( 'customize_register', 'hcp_customize_register' );

function hcp_assets() {
	$uri = get_template_directory_uri();
	$dir = get_template_directory();
	wp_enqueue_style( 'hcp-fonts', $uri . '/assets/fonts.css', array(), filemtime( $dir . '/assets/fonts.css' ) );
	wp_enqueue_style( 'hcp-original', $uri . '/assets/style.css', array( 'hcp-fonts' ), filemtime( $dir . '/assets/style.css' ) );
	wp_enqueue_style( 'hcp-theme', get_stylesheet_uri(), array( 'hcp-original' ), filemtime( $dir . '/style.css' ) );
	wp_enqueue_script( 'hcp-site', $uri . '/assets/site.js', array(), filemtime( $dir . '/assets/site.js' ), true );
	wp_enqueue_script( 'hcp-areas', $uri . '/assets/areas.js', array(), filemtime( $dir . '/assets/areas.js' ), true );
	$form = array( 'url' => admin_url( 'admin-ajax.php' ), 'nonce' => wp_create_nonce( 'hcp_enquiry' ) );
	wp_add_inline_script( 'hcp-site', 'window.HCP_THEME_URL=' . wp_json_encode( $uri ) . ';window.HCP_HOME_URL=' . wp_json_encode( home_url( '/' ) ) . ';window.HCP_FORM=' . wp_json_encode( $form ) . ';', 'before' );
}
add_action( 'wp_enqueue_scripts', 'hcp_assets' );

function hcp_document_title_parts( $parts ) {
	if ( is_singular( 'page' ) ) { unset( $parts['site'] ); }
	return $parts;
}
add_filter( 'document_title_parts', 'hcp_document_title_parts' );

function hcp_shared_markup( $file ) {
	$markup = file_get_contents( get_template_directory() . '/legacy/' . $file );
	$map = array( 'index' => '', 'about' => 'about-us', 'physios' => 'physios', 'services' => 'services', 'pricing' => 'pricing', 'contact' => 'contact', 'faq' => 'faq', 'free-15-minute-triage' => 'free-15-minute-triage', 'your-3-step-plan' => 'your-3-step-plan', 'satisfaction-guarantee' => 'satisfaction-guarantee', 'joint-muscle-pain' => 'joint-muscle-pain', 'neurological-physiotherapy' => 'neurological-physiotherapy', 'sports-injury-rehabilitation' => 'sports-injury-rehabilitation', 'occupational-health-physiotherapy' => 'occupational-health-physiotherapy', 'post-operative-rehabilitation' => 'post-operative-rehabilitation', 'falls-prevention-balance' => 'falls-prevention-balance', 'mobility-walking-rehabilitation' => 'mobility-walking-rehabilitation', 'care-home-physiotherapy' => 'care-home-physiotherapy', 'home-visits-all-ages' => 'home-visits-all-ages', 'privacy-policy' => 'privacy-policy', 'terms' => 'terms' );
	foreach ( $map as $source => $slug ) {
		$target = $slug ? home_url( '/' . $slug . '/' ) : home_url( '/' );
		$markup = str_replace( 'href="' . $source . '.html', 'href="' . esc_url( $target ), $markup );
	}
	$phone = get_theme_mod( 'hcp_phone_display', '0333 339 9024' );
	$phone_link = get_theme_mod( 'hcp_phone_link', '+443333399024' );
	$email = get_theme_mod( 'hcp_email', 'admins@homecarephysio.co.uk' );
	$markup = str_replace( array( '0333 339 9024', '+443333399024', 'admins@homecarephysio.co.uk' ), array( esc_html( $phone ), esc_attr( $phone_link ), esc_html( $email ) ), $markup );
	$whatsapp = preg_replace( '/[^0-9]/', '', (string) get_theme_mod( 'hcp_whatsapp', '' ) );
	$markup = str_replace( 'data-whatsapp=""', 'data-whatsapp="' . esc_attr( $whatsapp ) . '"', $markup );
	$markup = str_replace( 'src="images/', 'src="' . esc_url( get_template_directory_uri() . '/assets/images/' ), $markup );
	if ( 'header.html' === $file && has_nav_menu( 'primary' ) ) {
		$menu = wp_nav_menu( array( 'theme_location' => 'primary', 'container' => false, 'menu_id' => 'menu', 'menu_class' => 'menu', 'echo' => false ) );
		if ( preg_match( '~<ul\b[^>]*id="menu"[^>]*>~i', $markup, $opening, PREG_OFFSET_CAPTURE ) ) {
			$start = $opening[0][1];
			$tags = array();
			preg_match_all( '~</?ul\b[^>]*>~i', $markup, $tags, PREG_OFFSET_CAPTURE, $start );
			$depth = 0;
			foreach ( $tags[0] as $tag ) {
				if ( 0 === stripos( $tag[0], '</ul' ) ) { --$depth; } else { ++$depth; }
				if ( 0 === $depth ) {
					$markup = substr_replace( $markup, $menu, $start, $tag[1] + strlen( $tag[0] ) - $start );
					break;
				}
			}
		}
	}
	return $markup;
}

function hcp_favicon() {
	echo '<link rel="icon" href="' . esc_url( get_template_directory_uri() . '/assets/favicon.svg' ) . '" type="image/svg+xml">';
	if ( is_singular() ) {
		$description = get_post_meta( get_queried_object_id(), '_hcp_meta_description', true );
		if ( $description ) { echo '<meta name="description" content="' . esc_attr( $description ) . '">'; }
		$schema = get_post_meta( get_queried_object_id(), '_hcp_schema_json', true );
		if ( $schema ) {
			$data = json_decode( $schema, true );
			if ( is_array( $data ) ) { echo '<script type="application/ld+json">' . wp_json_encode( $data, JSON_UNESCAPED_SLASHES | JSON_UNESCAPED_UNICODE ) . '</script>'; }
		}
	}
}
add_action( 'wp_head', 'hcp_favicon' );

/** Convert source-site relative assets and links to their WordPress equivalents. */
function hcp_content_urls( $content ) {
	$base = trailingslashit( get_template_directory_uri() ) . 'assets/';
	$content = preg_replace( '~(["\'(])(?:\./|/)?images/~', '$1' . $base . 'images/', $content );
	$content = preg_replace( '~(["\'(])(?:\./|/)?videos/~', '$1' . $base . 'videos/', $content );
	$content = preg_replace( '~<script\b[^>]*src=["\']/?(?:site|areas)\.js["\'][^>]*>\s*</script>~i', '', $content );
	$pages = array( 'index' => '', 'about' => 'about-us', 'physios' => 'physios', 'services' => 'services', 'pricing' => 'pricing', 'contact' => 'contact', 'faq' => 'faq', 'free-15-minute-triage' => 'free-15-minute-triage', 'your-3-step-plan' => 'your-3-step-plan', 'satisfaction-guarantee' => 'satisfaction-guarantee', 'joint-muscle-pain' => 'joint-muscle-pain', 'neurological-physiotherapy' => 'neurological-physiotherapy', 'sports-injury-rehabilitation' => 'sports-injury-rehabilitation', 'occupational-health-physiotherapy' => 'occupational-health-physiotherapy', 'post-operative-rehabilitation' => 'post-operative-rehabilitation', 'falls-prevention-balance' => 'falls-prevention-balance', 'mobility-walking-rehabilitation' => 'mobility-walking-rehabilitation', 'care-home-physiotherapy' => 'care-home-physiotherapy', 'home-visits-all-ages' => 'home-visits-all-ages', 'privacy-policy' => 'privacy-policy', 'terms' => 'terms' );
	foreach ( $pages as $file => $slug ) {
		$replacement = $slug ? home_url( '/' . $slug . '/' ) : home_url( '/' );
		$content = str_replace(
			array( 'href="' . $file . '.html', 'href="/' . $file . '.html', "href='" . $file . ".html", "href='/" . $file . ".html" ),
			array( 'href="' . esc_url( $replacement ), 'href="' . esc_url( $replacement ), "href='" . esc_url( $replacement ), "href='" . esc_url( $replacement ) ),
			$content
		);
	}
	return $content;
}
add_filter( 'the_content', 'hcp_content_urls', 20 );

function hcp_menu_link_attributes( $atts ) {
	$atts['class'] = isset( $atts['class'] ) ? $atts['class'] . ' lnk' : 'lnk';
	return $atts;
}
add_filter( 'nav_menu_link_attributes', 'hcp_menu_link_attributes' );
function hcp_submenu_class( $classes ) {
	$classes[] = 'drop';
	return $classes;
}
add_filter( 'nav_menu_submenu_css_class', 'hcp_submenu_class' );

function hcp_fallback_menu() {
	$services = array( 'Joint &amp; Muscle Pain' => 'joint-muscle-pain', 'Neurological Physiotherapy' => 'neurological-physiotherapy', 'Sports Injury Rehabilitation' => 'sports-injury-rehabilitation', 'Occupational Health Physiotherapy' => 'occupational-health-physiotherapy', 'Post-Operative Rehabilitation' => 'post-operative-rehabilitation', 'Falls Prevention &amp; Balance Rehabilitation' => 'falls-prevention-balance', 'Mobility &amp; Walking Rehabilitation' => 'mobility-walking-rehabilitation', 'Care Home Physiotherapy' => 'care-home-physiotherapy', 'Home Visits for All Ages' => 'home-visits-all-ages' );
	$items = array( 'Home' => '', 'About Us' => 'about-us', 'Services' => 'services', 'Our Physios' => 'physios', 'Pricing' => 'pricing', 'Contact' => 'contact' );
	echo '<ul class="menu" id="menu">';
	foreach ( $items as $label => $slug ) {
		printf( '<li><a class="lnk" href="%s">%s</a>', esc_url( $slug ? home_url( '/' . $slug . '/' ) : home_url( '/' ) ), esc_html( $label ) );
		if ( 'Services' === $label ) { echo '<div class="drop">'; foreach ( $services as $name => $service_slug ) { printf( '<a href="%s">%s</a>', esc_url( home_url( '/' . $service_slug . '/' ) ), $name ); } echo '</div>'; }
		echo '</li>';
	}
	echo '<li class="ctas"><a class="btn" href="' . esc_url( home_url( '/contact/' ) ) . '">Book Today</a><a class="btn green navphone" href="tel:+443333399024">0333 339 9024</a></li></ul>';
}


/* ------------------------------------------------------------------ Social sharing tags */
function hcp_social_meta() {
	if ( ! is_singular() ) { return; }
	$id    = get_queried_object_id();
	$title = wp_strip_all_tags( get_the_title( $id ) );
	$desc  = get_post_meta( $id, '_hcp_meta_description', true );
	$image = get_template_directory_uri() . '/assets/images/physio-session.jpg';
	printf( '<meta property="og:type" content="website"><meta property="og:site_name" content="Home Care Physio"><meta property="og:locale" content="en_GB"><meta property="og:title" content="%s"><meta property="og:url" content="%s"><meta property="og:image" content="%s"><meta name="twitter:card" content="summary_large_image">', esc_attr( $title ), esc_url( get_permalink( $id ) ), esc_url( $image ) );
	if ( $desc ) { printf( '<meta property="og:description" content="%s">', esc_attr( $desc ) ); }
}
add_action( 'wp_head', 'hcp_social_meta', 5 );

/* ------------------------------------------------------------------ robots.txt (served by WordPress when no physical file exists) */
function hcp_robots_txt( $output, $public ) {
	if ( ! $public ) { return $output; }
	return "User-agent: *\nDisallow: /wp-admin/\nAllow: /wp-admin/admin-ajax.php\n\nSitemap: " . home_url( '/wp-sitemap.xml' ) . "\n";
}
add_filter( 'robots_txt', 'hcp_robots_txt', 10, 2 );

/* ------------------------------------------------------------------ Security hardening */
remove_action( 'wp_head', 'wp_generator' );
add_filter( 'the_generator', '__return_empty_string' );
remove_action( 'wp_head', 'rsd_link' );
remove_action( 'wp_head', 'wlwmanifest_link' );
add_filter( 'xmlrpc_enabled', '__return_false' );
add_filter( 'xmlrpc_methods', '__return_empty_array' );
add_filter( 'wp_headers', function ( $headers ) { unset( $headers['X-Pingback'] ); return $headers; } );

function hcp_security_headers() {
	if ( headers_sent() ) { return; }
	header( 'X-Content-Type-Options: nosniff' );
	header( 'X-Frame-Options: SAMEORIGIN' );
	header( 'Referrer-Policy: strict-origin-when-cross-origin' );
	header( 'Permissions-Policy: camera=(), microphone=(), geolocation=(), payment=()' );
	if ( is_ssl() ) { header( 'Strict-Transport-Security: max-age=31536000' ); }
}
add_action( 'send_headers', 'hcp_security_headers' );
add_action( 'login_init', 'hcp_security_headers' );

/* Don't reveal usernames: block ?author= scans and the public users REST endpoint */
function hcp_block_author_scan() {
	if ( is_admin() ) { return; }
	if ( isset( $_GET['author'] ) || is_author() ) { // phpcs:ignore WordPress.Security.NonceVerification.Recommended
		wp_safe_redirect( home_url( '/' ), 301 );
		exit;
	}
}
add_action( 'template_redirect', 'hcp_block_author_scan', 1 ); // before redirect_canonical, which would reveal the username in its redirect
add_filter( 'rest_endpoints', function ( $endpoints ) {
	if ( ! is_user_logged_in() ) {
		unset( $endpoints['/wp/v2/users'], $endpoints['/wp/v2/users/(?P<id>[\d]+)'] );
	}
	return $endpoints;
} );
add_filter( 'wp_sitemaps_add_provider', function ( $provider, $name ) { return 'users' === $name ? false : $provider; }, 10, 2 );
add_filter( 'login_errors', function () { return __( 'The username or password is incorrect.', 'home-care-physio' ); } );

/* The site has no comments: close them everywhere */
add_filter( 'comments_open', '__return_false', 20 );
add_filter( 'pings_open', '__return_false', 20 );
add_filter( 'comments_array', '__return_empty_array', 10 );

/* ------------------------------------------------------------------ Contact form enquiries */
function hcp_register_enquiries() {
	register_post_type( 'hcp_enquiry', array(
		'labels'          => array( 'name' => __( 'Enquiries', 'home-care-physio' ), 'singular_name' => __( 'Enquiry', 'home-care-physio' ) ),
		'public'          => false,
		'show_ui'         => true,
		'show_in_menu'    => true,
		'menu_icon'       => 'dashicons-email-alt',
		'supports'        => array( 'title', 'editor' ),
		'capability_type' => 'post',
		'capabilities'    => array( 'create_posts' => 'do_not_allow' ),
		'map_meta_cap'    => true,
	) );
}
add_action( 'init', 'hcp_register_enquiries' );

function hcp_handle_enquiry() {
	if ( ! check_ajax_referer( 'hcp_enquiry', 'nonce', false ) ) {
		wp_send_json_error( array( 'message' => __( 'This page has expired. Please refresh it and try again.', 'home-care-physio' ) ), 403 );
	}
	// Honeypot: real visitors never fill this hidden field.
	if ( ! empty( $_POST['website'] ) ) { wp_send_json_success(); }
	$ip  = isset( $_SERVER['REMOTE_ADDR'] ) ? sanitize_text_field( wp_unslash( $_SERVER['REMOTE_ADDR'] ) ) : '';
	$key = 'hcp_enq_' . md5( $ip );
	$n   = (int) get_transient( $key );
	if ( $n >= 5 ) {
		wp_send_json_error( array( 'message' => __( 'Too many enquiries from this connection. Please call us instead.', 'home-care-physio' ) ), 429 );
	}
	set_transient( $key, $n + 1, HOUR_IN_SECONDS );

	$f = array();
	foreach ( array( 'name', 'mobile', 'email', 'visit', 'service', 'triage' ) as $k ) {
		$f[ $k ] = isset( $_POST[ $k ] ) ? sanitize_text_field( wp_unslash( $_POST[ $k ] ) ) : '';
	}
	$f['email']   = sanitize_email( $f['email'] );
	$f['message'] = isset( $_POST['message'] ) ? sanitize_textarea_field( wp_unslash( $_POST['message'] ) ) : '';
	if ( '' === $f['name'] || '' === $f['mobile'] || ! is_email( $f['email'] ) ) {
		wp_send_json_error( array( 'message' => __( 'Please fill in your name, mobile and a valid email.', 'home-care-physio' ) ), 400 );
	}
	foreach ( $f as $k => $v ) { $f[ $k ] = mb_substr( $v, 0, 'message' === $k ? 3000 : 200 ); }

	$body = sprintf(
		"Name: %s\nMobile: %s\nEmail: %s\nVisit type: %s\nService: %s\nFree triage call: %s\n\nMessage:\n%s\n",
		$f['name'], $f['mobile'], $f['email'], $f['visit'], $f['service'], $f['triage'] ? 'yes' : 'no', $f['message']
	);
	// Keep a copy in WordPress admin (Enquiries), so nothing is lost if email delivery fails.
	wp_insert_post( array( 'post_type' => 'hcp_enquiry', 'post_status' => 'private', 'post_title' => $f['name'] . ' (' . $f['mobile'] . ')', 'post_content' => $body ) );
	$to = get_theme_mod( 'hcp_email', 'admins@homecarephysio.co.uk' );
	wp_mail( $to, 'Website enquiry from ' . $f['name'], $body, array( 'Reply-To: ' . $f['name'] . ' <' . $f['email'] . '>' ) );
	wp_send_json_success();
}
add_action( 'wp_ajax_hcp_enquiry', 'hcp_handle_enquiry' );
add_action( 'wp_ajax_nopriv_hcp_enquiry', 'hcp_handle_enquiry' );
