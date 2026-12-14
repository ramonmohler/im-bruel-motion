<?php
/**
 * News-Karte – im Loop verwenden:
 * while ( have_posts() ) { the_post(); get_template_part( 'template-parts/komponenten/news-karte' ); }
 */
$kat = get_the_category();
?>
<article class="ib-news" data-ib-hover data-ib-item>
  <div class="ib-bild"><?php the_post_thumbnail( 'medium_large', [ 'loading' => 'lazy', 'alt' => '' ] ); ?></div>
  <div class="ib-news__meta">
    <?php if ( $kat ) : ?><span class="ib-tag"><?php echo esc_html( $kat[0]->name ); ?></span><?php endif; ?>
    <time class="ib-news__datum" datetime="<?php echo esc_attr( get_the_date( 'c' ) ); ?>"><?php echo esc_html( get_the_date( 'j. F Y' ) ); ?></time>
  </div>
  <h3 class="ib-news__titel"><a href="<?php the_permalink(); ?>"><?php the_title(); ?></a></h3>
  <p class="ib-news__teaser"><?php echo esc_html( get_the_excerpt() ); ?></p>
  <span class="ib-news__link" aria-hidden="true">Weiterlesen <span data-ib-hover-pfeil>→</span></span>
</article>
