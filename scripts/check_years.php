<?php
$results = App\Models\HabitatOccurrence::selectRaw('year, count(*) as total')
    ->groupBy('year')
    ->orderBy('year', 'desc')
    ->get();

foreach ($results as $r) {
    echo ($r->year ?? 'NULL') . ': ' . $r->total . PHP_EOL;
}

