<?php
/** Kennzahlen-Box – Args: zahlen => [ [ 'wert' => 160, 'bez' => 'Mitarbeitende', 'suffix' => '' ], … ], kompakt (bool) */
$a = wp_parse_args( $args ?? [], [ 'zahlen' => [], 'kompakt' => false ] );
?>
<div class="ib-kennzahlen<?php echo $a['kompakt'] ? ' ib-kennzahlen--kompakt' : ''; ?>" data-ib-reveal="scale">
  <?php foreach ( $a['zahlen'] as $i => $z ) : ?>
    <?php if ( $i ) : ?><span class="ib-kennzahlen__trenner" aria-hidden="true"></span><?php endif; ?>
    <div class="ib-kennzahlen__item">
      <span class="ib-kennzahl ib-kennzahlen__zahl" data-ib-zahl="<?php echo esc_attr( $z['wert'] ); ?>"<?php echo ! empty( $z['suffix'] ) ? ' data-suffix="' . esc_attr( $z['suffix'] ) . '"' : ''; ?>><?php echo esc_html( $z['wert'] . ( $z['suffix'] ?? '' ) ); ?></span>
      <span class="ib-kennzahlen__bez"><?php echo esc_html( $z['bez'] ); ?></span>
    </div>
  <?php endforeach; ?>
</div>
