<?php
/**
 * Sektion «Personen – mit Tabs» – Figma 278:8616 (Desktop) · 278:8684 (Mobile) · 294:9885 (Wide)
 *
 * get_template_part( 'template-parts/sektionen/personen-tabs', null, [
 *   'id'      => 'team',                 // eindeutig pro Seite (Tab-IDs)
 *   'flaeche' => 'creme',                // creme | creme-warm
 *   'tag'     => 'Team',
 *   'titel'   => 'Menschen, die für Sie da sind.',
 *   'text'    => 'Leitung, Pflege, Küche, Therapie und Verwaltung – …',
 *   'bereiche' => [                      // ein Tab pro Bereich
 *     [ 'titel' => 'Geschäftsleitung', 'personen' => [
 *         [ 'name' => 'Martin Vecchi', 'funktion' => "Geschäftsführer", 'bild' => 123, 'email' => 'martin.vecchi@az-imbruel.ch', 'telefon' => '', 'zusatz' => '' ],
 *         // Funktion mehrzeilig: Zeilen mit "\n" trennen (CSS white-space: pre-line)
 *     ] ],
 *   ],
 *   'button'  => [ 'label' => 'Ganzes Team kennenlernen', 'url' => '/ueber-uns/team/' ], // leer = kein Button
 * ] );
 *
 * Tipp: Bereiche aus einer Taxonomie «Bereich» am CPT «Person» laden (ACF-Felder Funktion, E-Mail, Telefon, Erreichbarkeit).
 */
$a = wp_parse_args( $args ?? [], [
  'id'       => 'team',
  'flaeche'  => 'creme',
  'tag'      => '',
  'titel'    => '',
  'text'     => '',
  'bereiche' => [],
  'button'   => [],
] );

$tabs = [];
foreach ( $a['bereiche'] as $bereich ) {
  $personen = $bereich['personen'] ?? [];
  $tabs[] = [
    'titel'  => $bereich['titel'] ?? '',
    'inhalt' => function () use ( $personen ) {
      echo '<div class="ib-s-ptabs__raster" data-ib-stagger>';
      foreach ( $personen as $p ) {
        get_template_part( 'template-parts/komponenten/karte', null, [
          'typ'     => 'person',
          'titel'   => $p['name'] ?? '',
          'text'    => $p['funktion'] ?? '',
          'bild'    => $p['bild'] ?? 0,
          'zusatz'  => $p['zusatz'] ?? '',
          'email'   => $p['email'] ?? '',
          'telefon' => $p['telefon'] ?? '',
        ] );
      }
      echo '</div>';
    },
  ];
}
?>
<section class="ib-sektion ib-s-ptabs" data-flaeche="<?php echo esc_attr( $a['flaeche'] ); ?>">
  <div class="ib-s-ptabs__inhalt">
    <?php get_template_part( 'template-parts/komponenten/sektionskopf', null, [
      'tag' => $a['tag'], 'titel' => $a['titel'], 'text' => $a['text'], 'zentriert' => true,
    ] ); ?>

    <?php if ( $tabs ) get_template_part( 'template-parts/komponenten/tabs', null, [
      'id' => $a['id'], 'label' => __( 'Bereich', 'ib' ), 'tabs' => $tabs,
    ] ); ?>

    <?php if ( ! empty( $a['button']['label'] ) ) : ?>
      <div class="ib-s-ptabs__aktion" data-ib-reveal>
        <?php get_template_part( 'template-parts/komponenten/button', null, [
          'label' => $a['button']['label'], 'url' => $a['button']['url'] ?? '#',
        ] ); ?>
      </div>
    <?php endif; ?>
  </div>
</section>
