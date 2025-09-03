# -*- coding: utf-8 -*-
import pytest
from gilded_rose import Item, GildedRose

#helper function to run updates
def run_days(item, days=1):
    items = [item]
    gr = GildedRose(items)
    for _ in range(days):
        gr.update_quality()
    return items[0]

#testing sell-in rules
def test_sell_in_decrements_for_non_sulfuras():
    item = run_days(Item("+5 Dexterity Vest",2, 10))
    assert item.sell_in == 1

def test_sulfuras_sell_in_does_not_change():
    item = run_days(Item("Sulfuras, Hand of Ragnaros", 5, 80))
    assert item.sell_in == 5


#testing quality rules   
def test_quality_never_negative_normal():
    item = run_days(Item("Elixir of the Mongoose", 0, 0))
    assert item.quality == 0

def test_quality_never_exceeds_50_brie():
    item = run_days(Item("Aged Brie", 1, 50))
    assert item.quality == 50

def test_sulfuras_quality_fixed_at_80():
    item = run_days(Item("Sulfuras, Hand of Ragnaros", 0, 80), days=3)
    assert item.quality == 80


#testing brie rules
def test_brie_increases_by_1_before_expiry():
    item = run_days(Item("Aged Brie", 2, 10))
    assert (item.sell_in, item.quality) == (1, 11)

def test_brie_increases_by_2_after_expiry():
    item = run_days(Item("Aged Brie", 0, 10))
    assert (item.sell_in, item.quality) == (-1, 12)

def test_brie_caps_at_50_even_after_expiry():
    item = run_days(Item("Aged Brie", 0, 49))
    assert item.quality == 50


#testing backstage pass rules
def test_backstage_pass_increases_by_1_past_10_days():
    item = run_days(Item("Backstage passes to a TAFKAL80ETC concert", 15, 20))
    assert (item.sell_in, item.quality) == (14, 21)

def test_backstage_pass_increases_by_2_within_10_days():
    item = run_days(Item("Backstage passes to a TAFKAL80ETC concert", 10, 20))
    assert (item.sell_in, item.quality) == (9, 22)

def test_backstage_pass_increases_by_3_within_5_days():
    item = run_days(Item("Backstage passes to a TAFKAL80ETC concert", 5, 20))
    assert (item.sell_in, item.quality) == (4, 23)

def test_backstage_pass_quality_drops_to_0_after_concert():
    item = run_days(Item("Backstage passes to a TAFKAL80ETC concert", 0, 20))
    assert item.quality == 0

def test_backstage_pass_caps_at_50_in_5_day_band():
    item = run_days(Item("Backstage passes to a TAFKAL80ETC concert", 5, 49))
    assert item.quality == 50

def test_backstage_pass_caps_at_50_in_10_day_band():
    item = run_days(Item("Backstage passes to a TAFKAL80ETC concert", 10, 49))
    assert item.quality == 50

#testing normal item rules
def test_normal_degrades_1_before_expiry_and_2_after():
    item = run_days(Item("Elixir of the Mongoose", 1, 10)) #day 1
    assert (item.sell_in, item.quality) == (0, 9)
    item = run_days(Item("Elixir of the Mongoose", 0, 10)) #after expiry
    assert (item.sell_in, item.quality) == (-1, 8)


#testing conjured rules
def test_conjured_degrades_twice_as_fast():
    item = run_days(Item("Conjured Mana Cake", 3, 6))
    assert (item.sell_in, item.quality) == (2, 4)

def test_conjured_degrades_four_after_expiry():
    item = run_days(Item("Conjured Mana Cake", 0, 6))
    assert (item.sell_in, item.quality) == (-1, 2)

def test_conjured_never_negative():
    item = run_days(Item("Conjured Mana Cake", 1, 1), days=3)
    assert item.quality == 0
