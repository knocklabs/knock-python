# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Dict, Union, Iterable, Optional
from typing_extensions import Literal, Required, Annotated, TypeAlias, TypedDict

from ..._types import SequenceNotStr
from ..._utils import PropertyInfo
from ..shared_params.condition import Condition
from ..recipients.preference_set_channel_types_param import PreferenceSetChannelTypesParam
from ..recipients.preference_set_channel_setting_param import PreferenceSetChannelSettingParam
from ..preference_set_commercial_subscribed_setting_param import PreferenceSetCommercialSubscribedSettingParam

__all__ = [
    "BulkSetPreferencesParams",
    "Preferences",
    "PreferencesCategories",
    "PreferencesCategoriesPreferenceSetWorkflowCategorySettingObject",
    "PreferencesCategoriesPreferenceSetWorkflowCategorySettingObjectChannels",
    "PreferencesChannels",
    "PreferencesCommercialSubscribed",
    "PreferencesWorkflows",
    "PreferencesWorkflowsPreferenceSetWorkflowCategorySettingObject",
    "PreferencesWorkflowsPreferenceSetWorkflowCategorySettingObjectChannels",
]


class BulkSetPreferencesParams(TypedDict, total=False):
    preferences: Required[Preferences]
    """A preference set to apply in a bulk operation.

    Replaces the specified set by default. Set `__persistence_strategy__` to `merge`
    to preserve unspecified preferences.
    """

    user_ids: Required[SequenceNotStr[str]]
    """A list of user IDs."""


PreferencesCategoriesPreferenceSetWorkflowCategorySettingObjectChannels: TypeAlias = Union[
    bool, PreferenceSetChannelSettingParam
]


class PreferencesCategoriesPreferenceSetWorkflowCategorySettingObject(TypedDict, total=False):
    """
    The settings object for a workflow or category, where you can specify channel types or conditions.
    """

    channel_types: Optional[PreferenceSetChannelTypesParam]
    """Channel type preferences."""

    channels: Optional[Dict[str, PreferencesCategoriesPreferenceSetWorkflowCategorySettingObjectChannels]]
    """Channel preferences."""

    conditions: Optional[Iterable[Condition]]
    """A list of conditions to apply to a channel type."""


PreferencesCategories: TypeAlias = Union[bool, PreferencesCategoriesPreferenceSetWorkflowCategorySettingObject]

PreferencesChannels: TypeAlias = Union[bool, PreferenceSetChannelSettingParam]

PreferencesCommercialSubscribed: TypeAlias = Union[bool, PreferenceSetCommercialSubscribedSettingParam]

PreferencesWorkflowsPreferenceSetWorkflowCategorySettingObjectChannels: TypeAlias = Union[
    bool, PreferenceSetChannelSettingParam
]


class PreferencesWorkflowsPreferenceSetWorkflowCategorySettingObject(TypedDict, total=False):
    """
    The settings object for a workflow or category, where you can specify channel types or conditions.
    """

    channel_types: Optional[PreferenceSetChannelTypesParam]
    """Channel type preferences."""

    channels: Optional[Dict[str, PreferencesWorkflowsPreferenceSetWorkflowCategorySettingObjectChannels]]
    """Channel preferences."""

    conditions: Optional[Iterable[Condition]]
    """A list of conditions to apply to a channel type."""


PreferencesWorkflows: TypeAlias = Union[bool, PreferencesWorkflowsPreferenceSetWorkflowCategorySettingObject]


class Preferences(TypedDict, total=False):
    """A preference set to apply in a bulk operation.

    Replaces the specified set by default. Set `__persistence_strategy__` to `merge` to preserve unspecified preferences.
    """

    id: str
    """Identifier for the preference set to update. Can be `default` or a tenant ID."""

    _persistence_strategy: Annotated[Literal["merge", "replace"], PropertyInfo(alias="__persistence_strategy__")]
    """Controls how the preference set is persisted.

    'replace' will completely replace the preference set, 'merge' will merge with
    existing preferences.
    """

    categories: Optional[Dict[str, PreferencesCategories]]
    """
    An object where the key is the category and the values are the preference
    settings for that category.
    """

    channel_types: Optional[PreferenceSetChannelTypesParam]
    """Channel type preferences."""

    channels: Optional[Dict[str, PreferencesChannels]]
    """Channel preferences."""

    commercial_subscribed: Optional[PreferencesCommercialSubscribed]
    """Whether the recipient is subscribed to commercial communications.

    When false, the recipient will not receive commercial workflow notifications.
    Can also be set to a settings object with conditions that are evaluated at
    notification send time.
    """

    workflows: Optional[Dict[str, PreferencesWorkflows]]
    """
    An object where the key is the workflow key and the values are the preference
    settings for that workflow.
    """
