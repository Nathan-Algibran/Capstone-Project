<?php

namespace App\Models;

use Illuminate\Database\Eloquent\Model;
use Illuminate\Database\Eloquent\Relations\BelongsTo;

class HabitatOccurrence extends Model
{
    protected $fillable = [
        'species_id',
        'lat',
        'lng',
        'year',
        'basis',
        'dataset',
        'locality',
        'gbif_id',
    ];

    protected $casts = [
        'lat' => 'decimal:6',
        'lng' => 'decimal:6',
        'year' => 'integer',
        'gbif_id' => 'integer',
    ];

    public function species(): BelongsTo
    {
        return $this->belongsTo(Species::class);
    }
}

