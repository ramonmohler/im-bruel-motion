<?php
/**
 * Template Name: Beispiel – Im Brüel Motion
 * Zeigt, wie eine Seite aus Sektionen zusammengesetzt wird.
 * Die Sektionen holen ihre Inhalte aus $args – in der Praxis aus ACF Flexible Content.
 */
get_header();
get_template_part( 'template-parts/komponenten/header' );
?>
<main id="inhalt">
  <?php
  // Mit ACF Flexible Content: Layout-Name = Sektions-Slug
  if ( function_exists( 'have_rows' ) && have_rows( 'sektionen' ) ) {
    while ( have_rows( 'sektionen' ) ) {
      the_row();
      get_template_part( 'template-parts/sektionen/' . get_row_layout(), null, get_row( true ) );
    }
  }
  ?>
</main>
<?php
get_template_part( 'template-parts/komponenten/footer' );
get_footer();
