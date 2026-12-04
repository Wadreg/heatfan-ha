"""Select platform for Heatfan operating mode."""
from homeassistant.components.select import SelectEntity
from homeassistant.config_entries import ConfigEntry
from homeassistant.core import HomeAssistant
from homeassistant.helpers.device_registry import DeviceInfo
from homeassistant.helpers.entity_platform import AddEntitiesCallback
from homeassistant.helpers.update_coordinator import CoordinatorEntity

from .const import DOMAIN, MODE_OPTIONS


async def async_setup_entry(
    hass: HomeAssistant, entry: ConfigEntry, async_add_entities: AddEntitiesCallback
) -> None:
    """Set up Heatfan mode selectors."""
    data = hass.data[DOMAIN][entry.entry_id]
    coordinator = data["coordinator"]
    api = data["api"]

    entities = [
        HeatfanModeSelect(coordinator, api, dev_id)
        for dev_id in coordinator.data
    ]
    async_add_entities(entities)


class HeatfanModeSelect(CoordinatorEntity, SelectEntity):
    """Selector for Heatfan mode (0-6)."""

    def __init__(self, coordinator, api, dev_id: str) -> None:
        super().__init__(coordinator)
        self._api = api
        self._dev_id = dev_id
        dev = coordinator.data[dev_id]
        self._attr_name = f"{dev['room']} {dev['name']} Modus"
        self._attr_unique_id = f"heatfan_{dev_id}_mode"
        self._attr_options = list(MODE_OPTIONS.values())
        self._attr_device_info = DeviceInfo(
            identifiers={(DOMAIN, dev_id)},
            name=f"{dev['room']} - {dev['name']}",
            manufacturer="Heatfan",
            model="WiFi Controller",
        )

    @property
    def current_option(self) -> str | None:
        dev = self.coordinator.data.get(self._dev_id)
        if not dev:
            return None
        mode_num = dev.get("user", {}).get("mode")
        return MODE_OPTIONS.get(mode_num)

    async def async_select_option(self, option: str) -> None:
        """Change the selected mode."""
        dev = self.coordinator.data.get(self._dev_id)
        if not dev:
            return
        mode_num = next((k for k, v in MODE_OPTIONS.items() if v == option), None)
        if mode_num is not None:
            await self._api.set_mode(dev["room"], self._dev_id, mode_num)
            await self.coordinator.async_request_refresh()
