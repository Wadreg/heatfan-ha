"""Sensor platform for Heatfan."""
from homeassistant.components.sensor import (
    SensorDeviceClass,
    SensorEntity,
    SensorStateClass,
)
from homeassistant.config_entries import ConfigEntry
from homeassistant.const import SIGNAL_STRENGTH_DECIBELS_MILLIWATT, UnitOfTemperature
from homeassistant.core import HomeAssistant
from homeassistant.helpers.device_registry import DeviceInfo
from homeassistant.helpers.entity_platform import AddEntitiesCallback
from homeassistant.helpers.update_coordinator import CoordinatorEntity

from .const import DOMAIN


async def async_setup_entry(
    hass: HomeAssistant, entry: ConfigEntry, async_add_entities: AddEntitiesCallback
) -> None:
    """Set up Heatfan sensors."""
    coordinator = hass.data[DOMAIN][entry.entry_id]["coordinator"]
    entities = []

    for dev_id, dev in coordinator.data.items():
        entities.extend(
            [
                HeatfanSensor(coordinator, dev_id, "temp_ext", "Radiator Temperatuur", UnitOfTemperature.CELSIUS, SensorDeviceClass.TEMPERATURE, SensorStateClass.MEASUREMENT),
                HeatfanSensor(coordinator, dev_id, "speed", "Ventilatorsnelheid", None, None, SensorStateClass.MEASUREMENT),
                HeatfanSensor(coordinator, dev_id, "temp_slope", "Temperatuurtrend", None, None, None),
                HeatfanSensor(coordinator, dev_id, "rssi", "Wifi Signaal", SIGNAL_STRENGTH_DECIBELS_MILLIWATT, SensorDeviceClass.SIGNAL_STRENGTH, SensorStateClass.MEASUREMENT),
                HeatfanSensor(coordinator, dev_id, "temp_board", "Printplaat Temperatuur", UnitOfTemperature.CELSIUS, SensorDeviceClass.TEMPERATURE, SensorStateClass.MEASUREMENT),
            ]
        )

    async_add_entities(entities)


class HeatfanSensor(CoordinatorEntity, SensorEntity):
    """Representation of a Heatfan sensor."""

    def __init__(self, coordinator, dev_id: str, key: str, name: str, unit, device_class, state_class) -> None:
        super().__init__(coordinator)
        self._dev_id = dev_id
        self._key = key
        dev = coordinator.data[dev_id]
        self._attr_name = f"{dev['room']} {dev['name']} {name}"
        self._attr_unique_id = f"heatfan_{dev_id}_{key}"
        self._attr_native_unit_of_measurement = unit
        self._attr_device_class = device_class
        self._attr_state_class = state_class
        self._attr_device_info = DeviceInfo(
            identifiers={(DOMAIN, dev_id)},
            name=f"{dev['room']} - {dev['name']}",
            manufacturer="Heatfan",
            model="WiFi Controller",
            sw_version=str(dev.get("firmware", "")),
        )

    @property
    def native_value(self):
        dev = self.coordinator.data.get(self._dev_id)
        if not dev:
            return None
        val = dev.get("status", {}).get(self._key)
        if isinstance(val, float):
            return round(val, 1)
        return val
