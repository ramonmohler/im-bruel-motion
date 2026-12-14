<?php
/**
 * Button – Figma «Button»
 *
 * get_template_part( 'template-parts/komponenten/button', null, [
 *   'label' => 'Gespräch vereinbaren',
 *   'url'   => '/kontakt/',
 *   'stil'  => 'primaer',   // primaer | sekundaer | ghost | akzent
 *   'klein' => false,       // true = 36 px, ohne Icon
 *   'icon'  => true,        // Figma-Boolean «Icon anzeigen»
 * ] );
 */
$a = wp_parse_args( $args ?? [], [ 'label' => '', 'url' => '#', 'stil' => 'primaer', 'klein' => false, 'icon' => true ] );
$cls = [ 'ib-btn' ];
if ( $a['stil'] !== 'primaer' ) $cls[] = 'ib-btn--' . sanitize_html_class( $a['stil'] );
if ( $a['klein'] ) $cls[] = 'ib-btn--klein';
?>
<a class="<?php echo esc_attr( implode( ' ', $cls ) ); ?>" href="<?php echo esc_url( $a['url'] ); ?>">
  <span><?php echo esc_html( $a['label'] ); ?></span>
  <?php if ( $a['icon'] && ! $a['klein'] ) : ?>
    <span class="ib-btn__icon"><?php ib_icon( 'pfeil-rechts' ); ?></span>
  <?php endif; ?>
</a>
