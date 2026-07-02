import os

APP_ENV = os.getenv("APP_ENV", "production")
print(APP_ENV)
if APP_ENV == "development":
    from app.mock_ai.marketfactory import MarketFactoryMock as MarketFactory
    from app.mock_ai.scenario_engine import SimpleScenarioEngineMock as ScenarioEngine
else:
    from app.game.marketfactory import MarketFactory
    from app.game.scenario_engine import SimpleScenarioEngine as ScenarioEngine

def get_market_factory(*args, **kwargs):
    return MarketFactory(*args, **kwargs)

def get_scenario_engine(*args, **kwargs):
    return ScenarioEngine(*args, **kwargs)
