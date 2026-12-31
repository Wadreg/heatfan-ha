"""Config flow for Heatfan integration."""
import logging
from typing import Any
import voluptuous as vol
from homeassistant import config_entries
from homeassistant.const import CONF_EMAIL, CONF_PASSWORD
from homeassistant.helpers.aiohttp_client import async_get_clientsession
from homeassistant.helpers.selector import (
    TextSelector,
    TextSelectorConfig,
    TextSelectorType,
)

from .api import HeatfanApi, HeatfanApiError
from .const import DOMAIN

_LOGGER = logging.getLogger(__name__)

DATA_SCHEMA = vol.Schema(
    {
        vol.Required(CONF_EMAIL): TextSelector(
            TextSelectorConfig(type=TextSelectorType.EMAIL)
        ),
        vol.Required(CONF_PASSWORD): TextSelector(
            TextSelectorConfig(type=TextSelectorType.PASSWORD)
        ),
    }
)


class HeatfanConfigFlow(config_entries.ConfigFlow, domain=DOMAIN):
    """Handle a config flow for Heatfan."""

    VERSION = 1

    async def async_step_user(self, user_input: dict[str, Any] | None = None):
        errors: dict[str, str] = {}
        if user_input is not None:
            session = async_get_clientsession(self.hass)
            api = HeatfanApi(session, user_input[CONF_EMAIL], user_input[CONF_PASSWORD])
            try:
                await api.authenticate()
            except HeatfanApiError as err:
                _LOGGER.error("Heatfan login geweigerd: %s", err)
                errors["base"] = "invalid_auth"
            except Exception:
                _LOGGER.exception("Onverwachte fout bij verbinden met Heatfan")
                errors["base"] = "cannot_connect"
            else:
                await self.async_set_unique_id(user_input[CONF_EMAIL].lower())
                self._abort_if_unique_id_configured()
                return self.async_create_entry(
                    title=f"Heatfan ({user_input[CONF_EMAIL]})",
                    data=user_input,
                )

        return self.async_show_form(step_id="user", data_schema=DATA_SCHEMA, errors=errors)
