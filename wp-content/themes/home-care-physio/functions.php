<?php
/** Home Care Physio theme setup. */
if ( ! defined( 'ABSPATH' ) ) { exit; }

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
	wp_enqueue_style( 'hcp-google-fonts', 'https://fonts.googleapis.com/css2?family=Caveat:wght@600;700&family=Poppins:wght@400;500;600;700&family=Playfair+Display:ital,wght@1,600;1,700&display=swap', array(), null );
	wp_enqueue_style( 'hcp-original', $uri . '/assets/style.css', array( 'hcp-google-fonts' ), filemtime( $dir . '/assets/style.css' ) );
	wp_enqueue_style( 'hcp-theme', get_stylesheet_uri(), array( 'hcp-original' ), filemtime( $dir . '/style.css' ) );
	wp_enqueue_script( 'hcp-site', $uri . '/assets/site.js', array(), filemtime( $dir . '/assets/site.js' ), true );
	wp_enqueue_script( 'hcp-areas', $uri . '/assets/areas.js', array(), filemtime( $dir . '/assets/areas.js' ), true );
	wp_add_inline_script( 'hcp-site', 'window.HCP_THEME_URL=' . wp_json_encode( $uri ) . ';window.HCP_HOME_URL=' . wp_json_encode( home_url( '/' ) ) . ';', 'before' );
}
add_action( 'wp_enqueue_scripts', 'hcp_assets' );

function hcp_document_title_parts( $parts ) {
	if ( is_singular( 'page' ) ) { unset( $parts['site'] ); }
	return $parts;
}
add_filter( 'document_title_parts', 'hcp_document_title_parts' );

function hcp_shared_markup( $file ) {
	$markup = file_get_contents( get_template_directory() . '/legacy/' . $file );
	$map = array( 'index' => '', 'about' => 'about-us', 'physios' => 'physios', 'services' => 'services', 'pricing' => 'pricing', 'contact' => 'contact', 'faq' => 'faq', 'free-15-minute-triage' => 'free-15-minute-triage', 'your-3-step-plan' => 'your-3-step-plan', 'satisfaction-guarantee' => 'satisfaction-guarantee', 'joint-muscle-pain' => 'joint-muscle-pain', 'neurological-physiotherapy' => 'neurological-physiotherapy', 'sports-injury-rehabilitation' => 'sports-injury-rehabilitation', 'occupational-health-physiotherapy' => 'occupational-health-physiotherapy', 'post-operative-rehabilitation' => 'post-operative-rehabilitation', 'falls-prevention-balance' => 'falls-prevention-balance', 'mobility-walking-rehabilitation' => 'mobility-walking-rehabilitation', 'care-home-physiotherapy' => 'care-home-physiotherapy', 'home-visits-all-ages' => 'home-visits-all-ages' );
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
	$pages = array( 'index' => '', 'about' => 'about-us', 'physios' => 'physios', 'services' => 'services', 'pricing' => 'pricing', 'contact' => 'contact', 'faq' => 'faq', 'free-15-minute-triage' => 'free-15-minute-triage', 'your-3-step-plan' => 'your-3-step-plan', 'satisfaction-guarantee' => 'satisfaction-guarantee', 'joint-muscle-pain' => 'joint-muscle-pain', 'neurological-physiotherapy' => 'neurological-physiotherapy', 'sports-injury-rehabilitation' => 'sports-injury-rehabilitation', 'occupational-health-physiotherapy' => 'occupational-health-physiotherapy', 'post-operative-rehabilitation' => 'post-operative-rehabilitation', 'falls-prevention-balance' => 'falls-prevention-balance', 'mobility-walking-rehabilitation' => 'mobility-walking-rehabilitation', 'care-home-physiotherapy' => 'care-home-physiotherapy', 'home-visits-all-ages' => 'home-visits-all-ages' );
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
