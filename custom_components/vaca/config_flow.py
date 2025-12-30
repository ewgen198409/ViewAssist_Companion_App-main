"""Config flow for Wyoming integration."""

from __future__ import annotations

import logging
import voluptuous as vol

from homeassistant.config_entries import ConfigEntry, OptionsFlow
from homeassistant.core import callback

# pylint: disable-next=hass-component-root-import
from homeassistant.components.wyoming.config_flow import WyomingConfigFlow

from .const import DOMAIN

_LOGGER = logging.getLogger(__name__)


class VAWyomingConfigFlow(WyomingConfigFlow, domain=DOMAIN):
    """Handle a config flow for Wyoming integration."""

    async def async_step_user(self, user_input=None):
        """Handle the initial step."""
        errors = {}

        if user_input is not None:
            # Validate and create entry
            return self.async_create_entry(title=self._title, data=user_input)

        return self.async_show_form(
            step_id="user",
            data_schema=vol.Schema(
                {
                    vol.Required("host"): str,
                    vol.Required("port"): int,
                    vol.Optional("home_url"): str,
                    vol.Optional("auto_redirect_time"): vol.All(vol.Coerce(int), vol.Range(min=0)),
                }
            ),
            errors=errors,
        )

    @staticmethod
    @callback
    def async_get_options_flow(config_entry: ConfigEntry) -> OptionsFlow:
        """Get the options flow for this handler."""
        return VAOptionsFlowHandler(config_entry)


class VAOptionsFlowHandler(OptionsFlow):
    """Handle an option flow for View Assist Companion App."""

    def __init__(self, config_entry: ConfigEntry) -> None:
        """Initialize options flow."""
        self._config_entry = config_entry

    async def async_step_init(self, user_input=None):
        """Handle options flow."""
        if user_input is not None:
            return self.async_create_entry(title="", data=user_input)

        data_schema = vol.Schema(
            {
                vol.Optional(
                    "home_url",
                    default=self._config_entry.options.get("home_url", self._config_entry.data.get("home_url", "")),
                ): str,
                vol.Optional(
                    "auto_redirect_time",
                    default=self._config_entry.options.get("auto_redirect_time", self._config_entry.data.get("auto_redirect_time", 0)),
                ): vol.All(vol.Coerce(int), vol.Range(min=0)),
            }
        )

        return self.async_show_form(step_id="init", data_schema=data_schema)
