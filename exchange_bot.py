#!/usr/bin/env python3
"""
Exchange Rate Monitor - Real-time exchange rate monitoring
"""

import os
import json
import random
from datetime import datetime


class ExchangeRateMonitor:
    def __init__(self, config_file: str = "config.json"):
        self.config = self.load_config(config_file)
    
    def load_config(self, config_file: str):
        default_config = {
            "schedule": "09:00",
            "platforms": ["feishu"],
            "pairs": ["USD/CNY", "EUR/CNY", "JPY/CNY"]
        }
        
        if os.path.exists(config_file):
            with open(config_file, 'r') as f:
                default_config.update(json.load(f))
        
        return default_config
    
    def get_rate(self, pair: str) -> dict:
        """Get exchange rate (mock)"""
        rates = {
            "USD/CNY": {"rate": 7.24, "change": 0.1},
            "EUR/CNY": {"rate": 7.85, "change": -0.2},
            "JPY/CNY": {"rate": 0.049, "change": 0.3}
        }
        return rates.get(pair, {"rate": 1, "change": 0})
    
    def run(self):
        pairs = self.config.get("pairs", [])
        message = [f"💱 汇率监控 - {datetime.now().strftime('%H:%M')}\n"]
        
        for pair in pairs:
            data = self.get_rate(pair)
            emoji = "📈" if data["change"] >= 0 else "📉"
            message.append(f"{emoji} {pair}: {data['rate']:.4f} ({data['change']:+.2f}%)")
        
        print("\n".join(message))
        return "\n".join(message)


if __name__ == "__main__":
    monitor = ExchangeRateMonitor()
    monitor.run()
