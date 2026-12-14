<?php
/**
 * Sektion «Video-Slider» – Figma 276:9132 (Desktop) · 276:9193 (Mobile) · 294:10113 (Wide)
 *
 * get_template_part( 'template-parts/sektionen/video-slider', null, [
 *   'flaeche' => 'creme-warm',
 *   'tag'     => 'Team-Videos',
 *   'titel'   => 'Hören Sie, was unser Team erzählt.',
 *   'videos'  => [
 *     [ 'titel' => 'Warum ich gerne im Brüel arbeite', 'bild' => 123, 'url' => 'https://www.youtube.com/watch?v=…' ],
 *     …
 *   ],
 * ] );
 *
 * Play-Button = Link auf das Video (z. B. YouTube/Vimeo oder Mediathek-Datei). Für eine Lightbox/Inline-Player
 * den Link per JS abfangen; die Sektion selbst braucht kein eigenes JS (Slider = data-ib-slider in ib-motion.js).
 */
$a = wp_parse_args( $args ?? [], [
  'flaeche' => 'creme-warm',
  'tag'     => '',
  'titel'   => '',
  'videos'  => [],
] );
$n = count( $a['videos'] );
?>
<section class="ib-sektion ib-s-video" data-flaeche="<?php echo esc_attr( $a['flaeche'] ); ?>">
  <div class="ib-s-video__inhalt">
    <?php get_template_part( 'template-parts/komponenten/sektionskopf', null, [
      'tag' => $a['tag'], 'titel' => $a['titel'], 'zentriert' => true,
    ] ); ?>

    <div class="ib-s-video__slider" data-ib-slider aria-roledescription="carousel" aria-label="<?php echo esc_attr( $a['titel'] ); ?>">
      <div class="ib-s-video__viewport" data-slider-viewport tabindex="0" data-ib-reveal="scale">
        <?php foreach ( $a['videos'] as $i => $v ) : ?>
          <article class="ib-s-video__slide" aria-roledescription="slide" aria-label="<?php echo esc_attr( sprintf( '%d / %d', $i + 1, $n ) ); ?>">
            <div class="ib-bild">
              <?php echo wp_get_attachment_image( $v['bild'] ?? 0, 'full', false, [ 'alt' => '', 'loading' => $i ? 'lazy' : 'eager', 'data-ib-parallax' => '' ] ); ?>
            </div>
            <?php if ( ! empty( $v['url'] ) ) : ?>
              <a class="ib-s-video__play" href="<?php echo esc_url( $v['url'] ); ?>" aria-label="<?php echo esc_attr( sprintf( __( 'Video abspielen: %s', 'ib' ), $v['titel'] ?? '' ) ); ?>">
                <?php ib_icon( 'play' ); ?>
              </a>
            <?php endif; ?>
            <div class="ib-s-video__unterschrift">
              <p class="ib-klein"><?php echo esc_html( sprintf( __( 'Video %1$d von %2$d', 'ib' ), $i + 1, $n ) ); ?></p>
              <h3 class="ib-h3"><?php echo esc_html( $v['titel'] ?? '' ); ?></h3>
            </div>
          </article>
        <?php endforeach; ?>
      </div>

      <?php if ( $n > 1 ) : ?>
        <div class="ib-s-video__steuerung" data-ib-reveal="fade">
          <button type="button" class="ib-iconbtn ib-iconbtn--l ib-iconbtn--dezent" data-richtung="links" data-slider-prev aria-label="<?php esc_attr_e( 'Vorheriges Video', 'ib' ); ?>"><?php ib_icon( 'pfeil-links' ); ?></button>
          <div class="ib-s-video__punkte" data-slider-dots></div>
          <button type="button" class="ib-iconbtn ib-iconbtn--l ib-iconbtn--dezent" data-slider-next aria-label="<?php esc_attr_e( 'Nächstes Video', 'ib' ); ?>"><?php ib_icon( 'pfeil-rechts' ); ?></button>
        </div>
      <?php endif; ?>
    </div>
  </div>
</section>
