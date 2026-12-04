<?php
use App\Models\HabitatOccurrence;
use App\Models\Species;

echo "=== Data Habitat Final ===" . PHP_EOL;
echo "Total: " . HabitatOccurrence::count() . " titik" . PHP_EOL;
echo "Lat: " . HabitatOccurrence::min('lat') . " s/d " . HabitatOccurrence::max('lat') . PHP_EOL;
echo "Lng: " . HabitatOccurrence::min('lng') . " s/d " . HabitatOccurrence::max('lng') . PHP_EOL . PHP_EOL;

echo str_pad("Spesies", 28) . str_pad("Titik", 8) . "Sample Koordinat" . PHP_EOL;
echo str_repeat("-", 70) . PHP_EOL;

foreach (Species::orderBy('nama_umum')->get() as $sp) {
    $count = HabitatOccurrence::where('species_id', $sp->id)->count();
    $sample = HabitatOccurrence::where('species_id', $sp->id)->first();
    $coord = $sample ? round($sample->lat, 2) . ", " . round($sample->lng, 2) : "-";
    echo str_pad($sp->nama_umum, 28) . str_pad($count, 8) . $coord . PHP_EOL;
}

echo PHP_EOL . "Per tahun (top 10):" . PHP_EOL;
$years = HabitatOccurrence::selectRaw('COALESCE(year, 0) as yr, count(*) as cnt')
    ->groupByRaw('COALESCE(year, 0)')
    ->orderBy('cnt', 'desc')
    ->limit(10)->get();
foreach ($years as $y) {
    echo "  " . ($y->yr ?: 'N/A') . ": " . $y->cnt . PHP_EOL;
}
