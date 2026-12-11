"""Unit tests for track country metadata and db.catalog."""
import os
import sys
import unittest

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, BASE_DIR)


class TestTrackCountryData(unittest.TestCase):
    def test_all_tracks_have_non_empty_country_and_preserve_sugo(self):
        from db.interface import TRACKS_DB
        ids = {str(t.get('id')): t for t in TRACKS_DB}
        self.assertEqual(len(ids), 133)
        self.assertIn('2005', ids)
        self.assertEqual(ids['2005'].get('country'), 'Japan')
        self.assertEqual(ids['2005'].get('bumpiness'), 'high')
        self.assertEqual(ids['4'].get('country'), 'United States')
        self.assertEqual(ids['10'].get('country'), 'Japan')
        missing = [t['id'] for t in TRACKS_DB if not t.get('country')]
        self.assertEqual(missing, [])


class TestBrandCentralCatalog(unittest.TestCase):
    def test_complete_597_car_coverage(self):
        from db.catalog import (
            CAR_CONTINENTS, brand_central_continent_counts,
            list_brands_by_country, list_cars_in_brand,
        )
        from db.interface import CARS_DB
        counts = brand_central_continent_counts()
        self.assertEqual(tuple(counts.keys()), CAR_CONTINENTS)
        self.assertEqual(sum(car_n for _, car_n in counts.values()), len(CARS_DB))
        self.assertEqual(sum(car_n for _, car_n in counts.values()), 597)
        collected = [c.id for cont in CAR_CONTINENTS for cb in list_brands_by_country(cont)
                     for b in cb.brands for c in list_cars_in_brand(cont, b.name)]
        self.assertEqual(len(collected), 597)
        self.assertEqual(len(set(collected)), 597)

    def test_citroen_merge_and_bugatti_france(self):
        from db.catalog import list_brands_by_country, list_cars_in_brand
        europe = {cb.country: {b.name: b.car_count for b in cb.brands}
                  for cb in list_brands_by_country('Europe')}
        self.assertEqual(europe['France']['Citroën'], 6)
        self.assertNotIn('Citroen', europe['France'])
        citroen_ids = {c.id for c in list_cars_in_brand('Europe', 'Citroën')}
        self.assertIn('3613', citroen_ids)
        self.assertEqual({c.id for c in list_cars_in_brand('Europe', 'Citroen')}, citroen_ids)
        self.assertEqual(europe['France']['Bugatti'], 5)
        self.assertNotIn('Bugatti', europe['Germany'])

    def test_gran_turismo_japan_and_no_others_bucket(self):
        from db.catalog import CAR_CONTINENTS, list_brands_by_country
        asia = {cb.country: {b.name: b.car_count for b in cb.brands}
                for cb in list_brands_by_country('Asia-Pacific')}
        self.assertEqual(asia['Japan']['Gran Turismo'], 8)
        self.assertIn('Super Formula (Dallara)', asia['Japan'])
        countries = [cb.country for cont in CAR_CONTINENTS for cb in list_brands_by_country(cont)]
        self.assertNotIn('Others', countries)

    def test_zero_car_partners_omitted_and_stock_pp_none_preserved(self):
        from db.catalog import CAR_CONTINENTS, brand_central_continent_counts, list_brands_by_country, list_cars_in_brand
        brands = {b.name for cont in CAR_CONTINENTS
                  for cb in list_brands_by_country(cont) for b in cb.brands}
        for omitted in ('Fanatec', 'Brembo', 'BBS', 'Sony AI',
                        'SRT', 'Willys', 'Fittipaldi Motors', 'Renault Sport'):
            self.assertNotIn(omitted, brands)
        empty_counts = brand_central_continent_counts(cars=[{'id': 'x', 'manufacturer': '', 'country': 'Japan'}])
        self.assertEqual(empty_counts, {'Americas': (0, 0), 'Europe': (0, 0), 'Asia-Pacific': (0, 0)})
        citroen_3613 = [c for c in list_cars_in_brand('Europe', 'Citroën') if c.id == '3613'][0]
        self.assertIsNone(citroen_3613.stock_pp)

    def test_update_173_cars_present(self):
        from db.catalog import CAR_CONTINENTS, list_brands_by_country, list_cars_in_brand
        by_name = {
            c.name: c
            for cont in CAR_CONTINENTS
            for cb in list_brands_by_country(cont)
            for b in cb.brands
            for c in list_cars_in_brand(cont, b.name)
        }
        expected = {
            "BMW 2002 Turbo '74": ("BMW", "Germany", "Europe", "FR"),
            "BMW M5 '05": ("BMW", "Germany", "Europe", "FR"),
            "HRC NSX Gr.4": ("HRC", "Japan", "Asia-Pacific", "MR"),
            "HRC Prelude Gr.3": ("HRC", "Japan", "Asia-Pacific", "FR"),
            "Toyota GR86 Drift Car '24": ("Toyota", "Japan", "Asia-Pacific", "FR"),
            "Toyota Prius Z Plug-in Hybrid '23": ("Toyota", "Japan", "Asia-Pacific", "FF"),
            "YANGWANG U9 Xtreme '26": ("YANGWANG", "China", "Asia-Pacific", "4WD"),
        }
        for name, exp in expected.items():
            self.assertIn(name, by_name)
            c = by_name[name]
            self.assertEqual((c.manufacturer, c.country, c.continent, c.drivetrain), exp)


class TestWorldCircuitsCatalog(unittest.TestCase):
    def test_complete_43_circuits_and_133_layouts(self):
        from db.catalog import (
            TRACK_CONTINENTS, list_circuits_in_continent,
            list_layouts_for_circuit, world_circuit_continent_counts,
        )
        from db.interface import TRACKS_DB
        counts = world_circuit_continent_counts()
        self.assertEqual(tuple(counts.keys()), TRACK_CONTINENTS)
        self.assertEqual(sum(c_n for c_n, _ in counts.values()), 43)
        self.assertEqual(sum(l_n for _, l_n in counts.values()), len(TRACKS_DB))
        self.assertEqual(sum(l_n for _, l_n in counts.values()), 133)
        circuits = [cs for cont in TRACK_CONTINENTS for cs in list_circuits_in_continent(cont)]
        layouts = [lo for cont in TRACK_CONTINENTS for cs in list_circuits_in_continent(cont)
                   for lo in list_layouts_for_circuit(cont, cs.base_circuit)]
        self.assertEqual(len(circuits), 43)
        self.assertEqual(len(layouts), 133)

    def test_sugo_fallback_without_country_field(self):
        from db.catalog import list_circuits_in_continent
        synthetic_tracks = [
            {'id': '2005', 'name': 'SUGO International Racing Course', 'base_circuit': 'SUGO International Racing Course'},
            {'id': '199', 'name': 'Mount Panorama Motor Racing Circuit', 'base_circuit': 'Mount Panorama Circuit'},
            {'id': '2003', 'name': 'Yas Marina Circuit', 'base_circuit': 'Yas Marina Circuit'},
        ]
        asia = {c.base_circuit: c.country
                for c in list_circuits_in_continent('Asia-Oceania', tracks=synthetic_tracks)}
        self.assertEqual(asia, {
            'SUGO International Racing Course': 'Japan',
            'Mount Panorama Circuit': 'Australia',
            'Yas Marina Circuit': 'UAE',
        })

    def test_autumn_ring_173_layouts_present(self):
        from db.catalog import list_layouts_for_circuit
        layouts = list_layouts_for_circuit('Asia-Oceania', 'Autumn Ring')
        expected_names = [
            'Autumn Ring',
            'Autumn Ring Reverse',
            'Autumn Ring - Mini',
            'Autumn Ring - Mini Reverse',
            'Autumn Ring - East',
            'Autumn Ring - East Reverse',
            'Autumn Ring - West',
            'Autumn Ring - West Reverse',
            'Autumn Ring - Grand Prix',
            'Autumn Ring - Grand Prix Reverse',
        ]
        self.assertEqual(len(layouts), 10)
        self.assertEqual({lo.name for lo in layouts}, set(expected_names))
        self.assertTrue(all(lo.base_circuit == 'Autumn Ring' for lo in layouts))
        self.assertTrue(all(lo.country == 'Japan' for lo in layouts))
        self.assertTrue(all(lo.continent == 'Asia-Oceania' for lo in layouts))


class TestCatalogSearchAndService(unittest.TestCase):
    def test_search_and_service_delegation(self):
        from db.catalog import CarEntry, TrackLayoutEntry
        from gui.service import TuningService
        svc = TuningService()
        cars = svc.search_catalog_cars('mr2 gt-s')
        self.assertTrue(any(isinstance(c, CarEntry) and c.id == '207' and c.short_name == "MR2 GT-S '97" for c in cars))
        self.assertEqual(len(svc.search_catalog_cars('citroen')), 6)
        tracks = svc.search_catalog_tracks('suzuka')
        self.assertEqual(len(tracks), 2)
        self.assertTrue(all(isinstance(t, TrackLayoutEntry) for t in tracks))
        self.assertEqual({t.id for t in tracks}, {'10', '442'})
        self.assertEqual(sum(n for _, n in svc.brand_central_continents().values()), 597)
        self.assertTrue(svc.brands_by_country('Americas'))
        self.assertTrue(svc.cars_in_brand('Asia-Pacific', 'Toyota'))
        self.assertEqual(sum(n for _, n in svc.world_circuit_continents().values()), 133)
        self.assertTrue(svc.circuits_in_continent('Europe'))
        self.assertEqual(len(svc.layouts_for_circuit('Asia-Oceania', 'Suzuka Circuit')), 2)

    def test_update_173_engine_swaps_present(self):
        import json
        with open(os.path.join(BASE_DIR, 'data', 'engine_swaps_master.json'), encoding='utf-8') as f:
            swaps = json.load(f)
        with open(os.path.join(BASE_DIR, 'data', 'cars_master.json'), encoding='utf-8') as f:
            car_ids = {str(c['id']) for c in json.load(f)}
        engines = {s.get('engine') for s in swaps}
        self.assertIn('2JZ-GTE-GR86', engines)
        self.assertIn('1JZ-GTE-Chaser', engines)
        new_car_ids = {'173001', '173002', '173003', '173004', '173005', '173006', '173007'}
        new_engines = {'2JZ-GTE-GR86', '1JZ-GTE-Chaser', 'S85B50-M5'}
        for s in swaps:
            if s.get('engine') in new_engines or str(s.get('target_id')) in new_car_ids or str(s.get('donor_id')) in new_car_ids:
                self.assertIn(str(s.get('target_id')), car_ids, f"Missing target_id in {s}")
                self.assertIn(str(s.get('donor_id')), car_ids, f"Missing donor_id in {s}")


if __name__ == '__main__':
    unittest.main()
