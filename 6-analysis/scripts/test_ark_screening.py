#!/usr/bin/env python3
"""Tests for ark_screening.py (PDP-05-001).

The expected values are the illustrative values registered in the
2026-12-01 work package request, recomputed independently. They pin the
arithmetic, including rounding; they do not validate the inputs.
"""

import unittest

import ark_screening as s


class TestGeometry(unittest.TestCase):
    def test_geometry_18_inch_cubit(self):
        volume, area = s.ark_geometry(1.5)
        self.assertEqual(volume, 1518750.0)
        self.assertEqual(area, 101250.0)

    def test_geometry_scales(self):
        volume, area = s.ark_geometry(1.0)
        self.assertEqual(volume, 450000.0)
        self.assertEqual(area, 45000.0)


class TestAnimalCount(unittest.TestCase):
    def test_pairs_only(self):
        self.assertEqual(s.animals_for_kinds(1000, 0.0), 2000.0)

    def test_all_seven_pairs(self):
        self.assertEqual(s.animals_for_kinds(1000, 1.0), 14000.0)

    def test_illustrative_fraction(self):
        self.assertAlmostEqual(s.animals_for_kinds(1000, 0.24), 4880.0)


class TestCapacity(unittest.TestCase):
    def test_capacity_18_inch_cubit(self):
        cap = s.capacity(1.5)
        self.assertEqual(cap["volume_limited"], 34171)
        self.assertEqual(cap["floor_limited"], 30375)
        self.assertEqual(cap["capacity"], 30375)

    def test_max_kinds_illustrative(self):
        cap = s.capacity(1.5)
        self.assertEqual(s.max_kinds(cap["capacity"], 0.24), 6224)

    def test_capacity_is_minimum_of_limits(self):
        cap = s.capacity(1.5)
        self.assertEqual(cap["capacity"],
                         min(cap["volume_limited"], cap["floor_limited"]))


class TestProvisioning(unittest.TestCase):
    def test_zero_reduction(self):
        feed, water = s.provisioning(30000)
        self.assertAlmostEqual(feed, 2220.0)
        self.assertAlmostEqual(water, 6660.0)

    def test_eighty_percent_reduction_both(self):
        feed, water = s.provisioning(30000, feed_reduction=0.8,
                                     water_reduction=0.8)
        self.assertAlmostEqual(feed, 444.0)
        self.assertAlmostEqual(water, 1332.0)

    def test_reduction_factors_are_separate(self):
        feed, water = s.provisioning(30000, feed_reduction=0.8)
        self.assertAlmostEqual(feed, 444.0)
        self.assertAlmostEqual(water, 6660.0)
        feed, water = s.provisioning(30000, water_reduction=0.8)
        self.assertAlmostEqual(feed, 2220.0)
        self.assertAlmostEqual(water, 1332.0)


if __name__ == "__main__":
    unittest.main()
