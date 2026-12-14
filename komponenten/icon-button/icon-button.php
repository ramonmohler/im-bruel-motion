<?php
/**
 * Icon-Button – Figma «Icon-Button»
 * Args: icon (pfeil-rechts|pfeil-links|pfeil-runter|plus|minus), label (aria-label),
 *       groesse (s|m|l), stil (primaer|hell|dezent|transparent), url (optional → <a>)
 */
$a = wp_parse_args( $args ?? [], [ 'icon' => 'pfeil-rechts', 'label' => '', 'groesse' => 'm', 'stil' => 'primaer', 'url' => '' ] );
$cls = 'ib-iconbtn';
if ( $a['groesse'] !== 'm' ) $cls .= ' ib-iconbtn--' . $a['groesse'];
if ( $a['stil'] !== 'primaer' ) $cls .= ' ib-iconbtn--' . $a['stil'];
$richtung = str_replace( 'pfeil-', '', $a['icon'] );
$tag = $a['url'] ? 'a' : 'button';
?>
<<?php echo $tag; ?> class="<?php echo esc_attr( $cls ); ?>"<?php echo $a['url'] ? ' href="' . esc_url( $a['url'] ) . '"' : ' type="button"'; ?> aria-label="<?php echo esc_attr( $a['label'] ); ?>"<?php echo in_array( $richtung, [ 'links', 'runter' ], true ) ? ' data-richtung="' . $richtung . '"' : ''; ?>>
  <?php ib_icon( $a['icon'] ); ?>
</<?php echo $tag; ?>>
