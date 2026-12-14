<?php
/**
 * Sektion «News – mit Tabs» – Figma 278:8090 (Desktop) · 278:8132 (Mobile) · 294:9815 (Wide)
 *
 * get_template_part( 'template-parts/sektionen/news-tabs', null, [
 *   'id'      => 'aktuelles',
 *   'flaeche' => 'creme',
 *   'tag'     => 'Aktuelles',
 *   'titel'   => 'Was gerade los ist.',
 *   'anzahl'  => 3,                                   // Beiträge pro Tab
 *   'tabs'    => [                                    // ein Tab pro Kategorie (Slug); leer = alle Beiträge
 *     [ 'titel' => 'News',        'kategorie' => '' ],
 *     [ 'titel' => 'Wochenpläne', 'kategorie' => 'wochenplan' ],
 *     [ 'titel' => 'Menüplan',    'kategorie' => 'menueplan' ],
 *   ],
 *   'button'  => [ 'label' => 'Alle News & Agenda', 'url' => '/news-agenda/' ],
 * ] );
 *
 * Karten = Komponente news-karte (im Loop). Datum blendet die Sektions-CSS aus (Figma ohne Datum).
 */
$a = wp_parse_args( $args ?? [], [
  'id'      => 'aktuelles',
  'flaeche' => 'creme',
  'tag'     => '',
  'titel'   => '',
  'anzahl'  => 3,
  'tabs'    => [],
  'button'  => [],
] );

$tabs = [];
foreach ( $a['tabs'] as $t ) {
  $kategorie = $t['kategorie'] ?? '';
  $anzahl    = (int) $a['anzahl'];
  $tabs[] = [
    'titel'  => $t['titel'] ?? '',
    'inhalt' => function () use ( $kategorie, $anzahl ) {
      $q = new WP_Query( array_filter( [
        'post_type'           => 'post',
        'posts_per_page'      => $anzahl,
        'category_name'       => $kategorie,
        'ignore_sticky_posts' => true,
      ] ) );
      echo '<div class="ib-s-ntabs__raster" data-ib-stagger>';
      while ( $q->have_posts() ) {
        $q->the_post();
        get_template_part( 'template-parts/komponenten/news-karte' );
      }
      echo '</div>';
      wp_reset_postdata();
    },
  ];
}
?>
<section class="ib-sektion ib-s-ntabs" data-flaeche="<?php echo esc_attr( $a['flaeche'] ); ?>">
  <div class="ib-s-ntabs__inhalt">
    <?php get_template_part( 'template-parts/komponenten/sektionskopf', null, [
      'tag' => $a['tag'], 'titel' => $a['titel'], 'zentriert' => true,
    ] ); ?>

    <?php if ( $tabs ) get_template_part( 'template-parts/komponenten/tabs', null, [
      'id' => $a['id'], 'label' => __( 'Kategorie', 'ib' ), 'tabs' => $tabs,
    ] ); ?>

    <?php if ( ! empty( $a['button']['label'] ) ) : ?>
      <div class="ib-s-ntabs__aktion" data-ib-reveal>
        <?php get_template_part( 'template-parts/komponenten/button', null, [
          'label' => $a['button']['label'], 'url' => $a['button']['url'] ?? '#',
        ] ); ?>
      </div>
    <?php endif; ?>
  </div>
</section>
