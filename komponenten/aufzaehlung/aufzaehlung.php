<?php
/** Aufzählung – Args: punkte (array von Strings) */
$a = wp_parse_args( $args ?? [], [ 'punkte' => [] ] );
?>
<ul class="ib-liste" role="list" data-ib-stagger>
  <?php foreach ( $a['punkte'] as $p ) : ?><li data-ib-item><?php echo wp_kses_post( $p ); ?></li><?php endforeach; ?>
</ul>
