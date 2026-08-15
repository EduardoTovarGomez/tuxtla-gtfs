"""
UrbanTransit GTFS Builder MX
---------------------------------
Archivo:
frequency_generator.py

Descripción:
Genera el archivo frequencies.txt del feed GTFS.
"""

from gtfs_builder import config
from gtfs_builder.models import Frequency


class FrequencyGenerator:

    def generate(self, trips):

        print("\n===================================")
        print("GENERANDO FRECUENCIAS")
        print("===================================")

        frequencies = []

        headway_secs = config.HEADWAY_MINUTES * 60

        for trip in trips:

            frequency = Frequency(

                trip_id=trip.trip_id,

                start_time=config.FIRST_TRIP,

                end_time=config.LAST_TRIP,

                headway_secs=headway_secs,

                exact_times=1

            )

            frequencies.append(frequency)

            if config.DEBUG:

                print(
                    f"🚌 {trip.trip_id:<10}"
                    f"{config.FIRST_TRIP}"
                    f" → "
                    f"{config.LAST_TRIP}"
                    f"  ({config.HEADWAY_MINUTES} min)"
                )

        print(
            f"\n✅ {len(frequencies)} frecuencias generadas."
        )

        return frequencies