# -*- coding: utf-8 -*-

#setting the strategy pattern
class NormalItem:
    def __init__(self,conjured=False):
        self.conjured = conjured #included conjured items as normal with different degradation rate, i think it looks cleaner

    def update(self,item):
        item.sell_in -= 1
        rate =  2 if self.conjured else 1
        degrade = rate if item.sell_in >= 0 else 2 * rate 
        item.quality = max(0, item.quality - degrade)

class Sulfuras:
    def update(self,item):
        pass

class Brie:
    def update(self,item):
        item.sell_in -= 1
        item.quality = min(50,item.quality+(2 if item.sell_in <0 else 1))
       
class BackstagePass:
    def update(self,item):
        item.sell_in -= 1
        if item.sell_in < 0:
            item.quality = 0
        elif item.sell_in < 5:
            item.quality = min(50,item.quality + 3)
        elif item.sell_in < 10:
            item.quality = min(50,item.quality + 2)
        else:
            item.quality = min(50,item.quality + 1)

#strategy mapping
def get_strategy(item):
    if item.name == "Aged Brie":
        return Brie()
    elif item.name == "Sulfuras, Hand of Ragnaros":
        return Sulfuras()
    elif item.name == "Backstage passes to a TAFKAL80ETC concert":
        return BackstagePass()
    elif item.name.startswith("Conjured"):
        return NormalItem(conjured=True)
    else:
        return NormalItem()

class GildedRose(object):
    def __init__(self, items):
        self.items = items

    def update_quality(self):
        for item in self.items:
            strategy = get_strategy(item)
            strategy.update(item)

class Item:
    def __init__(self, name, sell_in, quality):
        self.name = name
        self.sell_in = sell_in
        self.quality = quality

    def __repr__(self):
        return "%s, %s, %s" % (self.name, self.sell_in, self.quality)
