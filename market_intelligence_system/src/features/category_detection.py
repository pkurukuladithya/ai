from typing import Dict

def get_product_category(name: str) -> str:
    if not isinstance(name, str):
        return 'Other'
    name_lower = name.lower()
    category_map = {
        'Audio': ['headphone', 'earphone', 'speaker', 'mic', 'microphone', 'audio', 'soundbar', 'earbuds', 'headset', 'airpods', 'sound card', 'fm transmitter'],
        'Networking': ['router', 'repeater', 'wifi', 'switch', 'poe', 'ethernet', 'rj45', 'network', 'splitter', 'modem', 'cat6', 'cat5', 'transceiver', 'antennas'],
        'Accessories': ['cable', 'adapter', 'otg', 'hdmi', 'aux', 'converter', 'case', 'stand', 'strap', 'holder', 'mount', 'charger', 'usb hub', 'keychain', 'sleeve'],
        'Mobile': ['phone', 'smartphone', 'mobile', 'iphone', 'samsung', 'xiaomi', 'redmi', 'realme', 'huawei', 'screen protector'],
        'Computer': ['mouse', 'keyboard', 'laptop', 'desktop', 'monitor', 'pc', 'cpu', 'cooler', 'ram', 'graphics card', 'gpu', 'motherboard', 'stylus', 'thermal paste'],
        'Camera': ['camera', 'lens', 'tripod', 'gimbal', 'cam', 'cctv', 'webcam', 'ring light', 'dslr', 'telescope'],
        'Storage': ['flash drive', 'memory card', 'ssd', 'hdd', 'otg card', 'micro sd', 'micro sdxc', 'storage', 'pendrive', 'pen drive'],
        'Power': ['power bank', 'powerbank', 'battery', 'charger', 'extension', 'plug', 'socket', 'ups', 'adapter', 'power strip'],
        'Smart Home': ['smart plug', 'alexa', 'google home', 'ir remote', 'smart bulb', 'tuya', 'automation'],
        'Security': ['security camera', 'lock', 'motion sensor', 'alarm', 'cctv', 'ip camera', 'surveillance'],
        'Gaming': ['gaming', 'gamepad', 'joystick', 'console', 'controller', 'ps4', 'ps5', 'xbox', 'switch controller']
    }
    for category, keywords in category_map.items():
        if any(k in name_lower for k in keywords):
            return category
    return 'Other'


def apply_categorization(df, name_col='Product_Name'):
    df = df.copy()
    df['Category'] = df[name_col].apply(get_product_category)
    return df
