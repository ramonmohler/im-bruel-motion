<?php
/**
 * Sektion «Zwei Spalten – Text mit Button» – Figma 278:8848 (Desktop) · 278:8878 (Mobile) · 294:9898 (Wide)
 *
 * get_template_part( 'template-parts/sektionen/zwei-spalten-text-button', null, [
 *   'flaeche' => 'creme-warm',
 *   'tag'     => 'Feedback & Spenden',
 *   'titel'   => 'Gemeinsam machen wir das Brüel besser.',
 *   'bloecke' => [
 *     [ 'tag' => 'Feedback', 'titel' => 'Ihre Meinung zählt.', 'text' => '…',
 *       'button' => [ 'label' => 'Feedback geben', 'url' => '/kontakt/' ] ],
 *     [ 'tag' => 'Spenden', 'titel' => 'Freude schenken.', 'text' => '…',
 *       'hinweis' => 'Spendenkonto: IBAN …', 'bild' => 123,          // mit Bild → Foto-Block mit Verlauf
 *       'button' => [ 'label' => 'Jetzt spenden', 'url' => '/spenden/' ] ],
 *   ],
 * ] );
 *
 * Block ohne 'bild' = Fläche gruen-dunkel (Feedback), mit 'bild' = Foto-Block (Spenden).
 */
$a = wp_parse_args( $args ?? [], [
  'flaeche' => 'creme-warm',
  'tag'     => '',
  'titel'   => '',
  'bloecke' => [],
] );
?>
<section class="ib-sektion ib-s-zweisp" data-flaeche="<?php echo esc_attr( $a['flaeche'] ); ?>">
  <div class="ib-s-zweisp__inhalt">
    <?php get_template_part( 'template-parts/komponenten/sektionskopf', null, [
      'tag' => $a['tag'], 'titel' => $a['titel'], 'zentriert' => true,
    ] ); ?>

    <div class="ib-s-zweisp__spalten">
      <?php foreach ( $a['bloecke'] as $i => $b ) :
        $bild = ! empty( $b['bild'] ); ?>
        <div class="ib-s-zweisp__block ib-s-zweisp__block--<?php echo $bild ? 'bild' : 'feedback'; ?>" data-ib-reveal="<?php echo $i % 2 ? 'rechts' : 'links'; ?>">
          <?php if ( $bild ) : ?>
            <div class="ib-bild ib-s-zweisp__foto">
              <?php echo wp_get_attachment_image( $b['bild'], 'large', false, [ 'alt' => '', 'loading' => 'lazy', 'data-ib-parallax' => '' ] ); ?>
            </div>
          <?php endif; ?>
          <?php if ( ! empty( $b['tag'] ) ) : ?><span class="ib-tag ib-tag--invers"><?php echo esc_html( $b['tag'] ); ?></span><?php endif; ?>
          <h3 class="ib-s-zweisp__titel"><?php echo esc_html( $b['titel'] ?? '' ); ?></h3>
          <?php if ( ! empty( $b['text'] ) ) : ?><p class="ib-body"><?php echo wp_kses_post( $b['text'] ); ?></p><?php endif; ?>
          <?php if ( ! empty( $b['hinweis'] ) ) : ?><p class="ib-klein-b"><?php echo esc_html( $b['hinweis'] ); ?></p><?php endif; ?>
          <?php if ( ! empty( $b['button']['label'] ) ) get_template_part( 'template-parts/komponenten/button', null, [
            'label' => $b['button']['label'], 'url' => $b['button']['url'] ?? '#',
          ] ); ?>
        </div>
      <?php endforeach; ?>
    </div>
  </div>
</section>
