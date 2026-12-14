<?php
/**
 * Sektion «FAQ mit Ansprechpersonen» – Figma 276:6294 (Desktop) · 278:7867 (Mobile) · 294:10099 (Wide)
 *
 * get_template_part( 'template-parts/sektionen/faq-ansprechpersonen', null, [
 *   'id'            => 'faq',
 *   'flaeche'       => 'creme-warm',
 *   'fragen_tag'    => 'Häufige Fragen',
 *   'fragen_titel'  => 'Gut zu wissen.',
 *   'fragen'        => [ [ 'frage' => 'Was kostet ein Platz im Brüel?', 'antwort' => '…' ], … ],  // Antwort = HTML
 *   'offen'         => 0,                         // Index der offenen Frage, -1 = alle zu
 *   'personen_tag'  => 'Ihre Ansprechpersonen',
 *   'personen_titel'=> 'Wir sind für Sie da.',
 *   'personen'      => [ [ 'name' => '', 'funktion' => '', 'zusatz' => 'Erreichbar: …', 'bild' => 0, 'email' => '', 'telefon' => '' ], … ],
 * ] );
 */
$a = wp_parse_args( $args ?? [], [
  'id'             => 'faq',
  'flaeche'        => 'creme-warm',
  'fragen_tag'     => '',
  'fragen_titel'   => '',
  'fragen'         => [],
  'offen'          => 0,
  'personen_tag'   => '',
  'personen_titel' => '',
  'personen'       => [],
] );
?>
<section class="ib-sektion ib-s-faq" data-flaeche="<?php echo esc_attr( $a['flaeche'] ); ?>">
  <div class="ib-s-faq__raster">
    <div class="ib-s-faq__spalte">
      <?php get_template_part( 'template-parts/komponenten/sektionskopf', null, [
        'tag' => $a['fragen_tag'], 'titel' => $a['fragen_titel'], 'zentriert' => false,
      ] ); ?>
      <div data-ib-reveal>
        <?php get_template_part( 'template-parts/komponenten/akkordeon', null, [
          'id' => $a['id'], 'eintraege' => $a['fragen'], 'offen' => (int) $a['offen'],
        ] ); ?>
      </div>
    </div>

    <?php if ( $a['personen'] ) : ?>
      <div class="ib-s-faq__spalte">
        <?php get_template_part( 'template-parts/komponenten/sektionskopf', null, [
          'tag' => $a['personen_tag'], 'titel' => $a['personen_titel'], 'zentriert' => false,
        ] ); ?>
        <div class="ib-s-faq__personen" data-ib-stagger>
          <?php foreach ( $a['personen'] as $p ) {
            get_template_part( 'template-parts/komponenten/karte', null, [
              'typ'     => 'person',
              'titel'   => $p['name'] ?? '',
              'text'    => $p['funktion'] ?? '',
              'zusatz'  => $p['zusatz'] ?? '',
              'bild'    => $p['bild'] ?? 0,
              'email'   => $p['email'] ?? '',
              'telefon' => $p['telefon'] ?? '',
            ] );
          } ?>
        </div>
      </div>
    <?php endif; ?>
  </div>
</section>
