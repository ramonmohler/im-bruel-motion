<?php
/**
 * Sektion «Sprungnavigation» – Figma 278:9589 (Desktop) · 278:9602 (Mobile) · 294:9996 (Wide)
 *
 * get_template_part( 'template-parts/sektionen/sprungnavigation', null, [
 *   'flaeche'   => 'creme',
 *   'sticky'    => true,                          // Leiste bleibt beim Scrollen oben stehen
 *   'label'     => 'Auf dieser Seite',            // aria-label der Navigation
 *   'eintraege' => [
 *     [ 'label' => 'Geschäftsleitung', 'anker' => 'geschaeftsleitung' ],   // anker = id der Ziel-Sektion
 *     …
 *   ],
 * ] );
 *
 * JS: sektionen/sprungnavigation/sprungnavigation.js (Scrollspy) nach ib-motion.js laden.
 * Die Ziel-Sektionen brauchen nur eine passende id (z. B. <section class="ib-sektion" id="geschaeftsleitung">).
 */
$a = wp_parse_args( $args ?? [], [
  'flaeche'   => 'creme',
  'sticky'    => false,
  'label'     => __( 'Auf dieser Seite', 'ib' ),
  'eintraege' => [],
] );
if ( ! $a['eintraege'] ) return;
?>
<div class="ib-sektion ib-s-sprung<?php echo $a['sticky'] ? ' ib-s-sprung--sticky' : ''; ?>" data-flaeche="<?php echo esc_attr( $a['flaeche'] ); ?>" data-ib-sprung>
  <nav class="ib-s-sprung__nav" aria-label="<?php echo esc_attr( $a['label'] ); ?>">
    <div class="ib-s-sprung__liste">
      <span class="ib-s-sprung__indikator" aria-hidden="true"></span>
      <ul class="ib-s-sprung__pillen" role="list">
      <?php foreach ( $a['eintraege'] as $i => $e ) : ?>
        <li><a class="ib-s-sprung__pille" href="#<?php echo esc_attr( sanitize_title( $e['anker'] ?? '' ) ); ?>"<?php echo $i === 0 ? ' aria-current="true"' : ''; ?>><?php echo esc_html( $e['label'] ?? '' ); ?></a></li>
      <?php endforeach; ?>
      </ul>
    </div>
  </nav>
</div>
