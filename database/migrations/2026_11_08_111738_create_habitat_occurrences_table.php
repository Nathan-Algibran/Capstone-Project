<?php

use Illuminate\Database\Migrations\Migration;
use Illuminate\Database\Schema\Blueprint;
use Illuminate\Support\Facades\Schema;

return new class extends Migration
{
    public function up(): void
    {
        Schema::create('habitat_occurrences', function (Blueprint $table) {
            $table->id();
            $table->foreignId('species_id')->constrained('species')->cascadeOnDelete();
            $table->decimal('lat', 10, 6);
            $table->decimal('lng', 10, 6);
            $table->year('year')->nullable();
            $table->string('basis', 50)->nullable();
            $table->string('dataset')->nullable();
            $table->string('locality')->nullable();
            $table->unsignedBigInteger('gbif_id')->nullable()->unique();
            $table->timestamps();

            $table->index(['species_id', 'lat', 'lng']);
        });
    }

    public function down(): void
    {
        Schema::dropIfExists('habitat_occurrences');
    }
};
