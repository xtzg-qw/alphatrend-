from config.settings import settings

def test_config_default_values():
    """测试默认配置值是否正确"""
    assert settings.env == "dev"
    assert settings.default_donchian_period == 20
    assert settings.default_atr_period == 14
    assert abs(settings.default_risk_per_trade - 0.01) < 1e-6

def test_config_types():
    """测试配置类型是否正确"""
    assert isinstance(settings.pg_port, int)
    assert isinstance(settings.default_atr_multiplier, float)
    assert isinstance(settings.max_position_ratio, float)

def test_database_config_exists():
    """测试数据库配置项完整"""
    assert settings.pg_host
    assert settings.ch_host
    assert settings.redis_host
