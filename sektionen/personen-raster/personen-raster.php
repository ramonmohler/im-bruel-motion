<?php
/**
 * Sektion «Personen – Raster» – Figma 278:9918 (Desktop) · 278:10034 (Mobile) · 294:10244 (Wide)
 *
 * get_template_part( 'template-parts/sektionen/personen-raster', null, [
 *   'flaeche'  => 'creme',                         // creme | creme-warm
 *   'titel'    => 'Team Pflege & Betreuung',
 *   'anzahl'   => true,                            // «10 Personen» anzeigen
 *   'personen' => [
 *     [ 'name' => 'Stephanie Gschwind', 'funktion' => 'Fachentwicklung Pflege & Betreuung', 'bild' => 123,
 *       'email' => 'stephanie.gschwind@az-imbruel.ch', 'telefon' => '', 'zusatz' => '' ],
 *     // Funktion mehrzeilig: Zeilen mit "\n" trennen
 *   ],
 * ] );
 *
 * Figma: Karten 2–10 ein-/ausblendbar → hier einfach so viele Personen übergeben wie nötig.
 */
$a = wp_parse_args( $args ?? [], [
  'flaeche'  => 'creme',
  'titel'    => '',
  'anzahl'   => true,
  'personen' => [],
] );
$n = count( $a['personen'] );
?>
<section class="ib-sektion ib-s-praster" data-flaeche="<?php echo esc_attr( $a['flaeche'] ); ?>">
  <div class="ib-s-praster__kopf">
    <h2 class="ib-h2" data-ib-split><?php echo esc_html( $a['titel'] ); ?></h2>
    <?php if ( $a['anzahl'] && $n ) : ?>
      <p class="ib-overline ib-s-praster__anzahl" data-ib-reveal="fade">
        <?php echo esc_html( sprintf( _n( '%d Person', '%d Personen', $n, 'ib' ), $n ) ); ?>
      </p>
    <?php endif; ?>
  </div>
  <div class="ib-s-praster__raster" data-ib-stagger>
    <?php foreach ( $a['personen'] as $p ) {
      get_template_part( 'template-parts/komponenten/karte', null, [
        'typ'     => 'person',
        'titel'   => $p['name'] ?? '',
        'text'    => $p['funktion'] ?? '',
        'bild'    => $p['bild'] ?? 0,
        'zusatz'  => $p['zusatz'] ?? '',
        'email'   => $p['email'] ?? '',
        'telefon' => $p['telefon'] ?? '',
      ] );
    } ?>
  </div>
</section>
