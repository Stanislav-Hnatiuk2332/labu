# тут свої кастомні помилки, шоб можна було норм ловити через try/except


class InventoryFullError(Exception):
    """Вилітає коли слоти в рюкзаку вже забиті під зав'язку"""
    pass


class NotEnoughItemsError(Exception):
    """Коли хочеш шось зварить чи продать, а в тебе його нема або замало"""
    pass


class InvalidChoiceError(Exception):
    """Коли юзер тикнув якусь фігню замість нормального пункту меню"""
    pass


class BrewingFailError(Exception):
    """Коли зілля не вийшло або котел бабахнув"""
    pass
