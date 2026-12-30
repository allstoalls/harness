# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_boot_2_global_mjs_t2p_top_0____a923f6238e = False
def fn_boot_2_global_mjs_t2p_top_0____a923f6238e(state) -> None:
    "Generated function: fn_boot_2_global_mjs_t2p_top_0____a923f6238e"
    global _linked_fn_boot_2_global_mjs_t2p_top_0____a923f6238e, unit_4d89f1d7a209, unit_51fda80c043a, unit_7b3fe7ddb961, unit_9cf40e83cb9a, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_boot_2_global_mjs_t2p_top_0____a923f6238e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_boot_2_global_mjs_t2p_top_0____a923f6238e = True
    try:
        value_1 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "globalThis", True, True)
        local_t2p_l1_135d58562b_1 = value_1
        value_3 = "__DSH_BOOT__"
        value_4 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_3,))
        local_t2p_l2_2f5406a576_4 = value_4
        value_6 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "JSON", True, True)
        local_t2p_l3_4724bf89c3_6 = value_6
        value_8 = local_t2p_l3_4724bf89c3_6
        value_9 = "parse"
        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_9,))
        value_11 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_8, value_10, True)
        local_t2p_l4_683efe3e44_11 = value_11
        value_13 = local_t2p_l3_4724bf89c3_6
        value_14 = local_t2p_l4_683efe3e44_11
        value_15 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_13, value_14, True)
        local_t2p_l5_b0cb50bf84_15 = value_15
        value_17 = local_t2p_l5_b0cb50bf84_15
        value_18 = local_t2p_l3_4724bf89c3_6
        value_19 = local_t2p_l4_683efe3e44_11
        value_20 = "{\"rev\":\"f62c0512ba72\",\"release\":{\"version\":\"0.4.1-alpha.1\"},\"entries\":[{\"id\":\"@deepseek-ai/dsh-typert-registry\",\"url\":\"plugins/??@deepseek-ai/dsh-typert-registry/client.js&rev=05291030f9ea\",\"rev\":\"05291030f9ea\",\"inject\":[],\"immediately\":true},{\"id\":\"@deepseek-ai/dsh-api-gateway\",\"url\":\"plugins/??@deepseek-ai/dsh-api-gateway/client.js&rev=edc20ce3b635\",\"rev\":\"edc20ce3b635\",\"inject\":[\"@deepseek-ai/dsh-typert-registry\",\"@deepseek-ai/dsh-client-connection\"],\"immediately\":true},{\"id\":\"@deepseek-ai/dsh-api-remote-access\",\"url\":\"plugins/??@deepseek-ai/dsh-api-remote-access/client.js&rev=5bc1bb2fc156\",\"rev\":\"5bc1bb2fc156\",\"inject\":[\"@deepseek-ai/dsh-api-gateway\",\"@deepseek-ai/dsh-client-ui-renderer\"],\"external\":[\"@deepseek-ai/dsh-api-gateway/client\"]},{\"id\":\"@deepseek-ai/dsh-client-ui-context-menu\",\"url\":\"plugins/??@deepseek-ai/dsh-client-ui-context-menu/client.js&rev=e324a8158f9f\",\"rev\":\"e324a8158f9f\",\"inject\":[\"@deepseek-ai/dsh-client-locale\",\"@deepseek-ai/dsh-client-ui-layout\",\"@deepseek-ai/dsh-client-shortcuts\"],\"config\":{\"resolutionTimeoutMs\":1000}},{\"id\":\"@deepseek-ai/dsh-api-session-controller\",\"url\":\"plugins/??@deepseek-ai/dsh-api-session-controller/client.js&rev=8df3112b6676\",\"rev\":\"8df3112b6676\",\"inject\":[\"@deepseek-ai/dsh-api-gateway\",\"@deepseek-ai/dsh-client-file-upload\"],\"external\":[\"@deepseek-ai/dsh-api-gateway/client\"]},{\"id\":\"@deepseek-ai/dsh-api-workspace-controller\",\"url\":\"plugins/??@deepseek-ai/dsh-api-workspace-controller/client.js&rev=d940bafe4a82\",\"rev\":\"d940bafe4a82\",\"inject\":[\"@deepseek-ai/dsh-api-gateway\",\"@deepseek-ai/dsh-client-connection\"],\"external\":[\"@deepseek-ai/dsh-api-gateway/client\"]},{\"id\":\"@deepseek-ai/dsh-client-modules\",\"url\":\"plugins/??@deepseek-ai/dsh-client-modules/client.js&rev=4a81c2d3ba48\",\"rev\":\"4a81c2d3ba48\",\"inject\":[],\"immediately\":true},{\"id\":\"@deepseek-ai/dsh-client-script-realm\",\"url\":\"plugins/??@deepseek-ai/dsh-client-script-realm/client.js&rev=1e6974c65b31\",\"rev\":\"1e6974c65b31\"},{\"id\":\"@deepseek-ai/dsh-client-script-realm-iframe\",\"url\":\"plugins/??@deepseek-ai/dsh-client-script-realm-iframe/client.js&rev=5bf4a617e56d\",\"rev\":\"5bf4a617e56d\",\"external\":[\"@deepseek-ai/dsh-client-script-realm/client\"]},{\"id\":\"@deepseek-ai/dsh-client-connection\",\"url\":\"plugins/??@deepseek-ai/dsh-client-connection/client.js&rev=3157361d4ddd\",\"rev\":\"3157361d4ddd\",\"inject\":[],\"immediately\":true,\"config\":{\"recovery\":{\"backoffBaseMs\":500,\"backoffFactor\":2,\"backoffMaxMs\":10000,\"generationReadyWarnMs\":3000,\"generationReadyTimeoutMs\":15000,\"followBrowserNetwork\":true}}},{\"id\":\"@deepseek-ai/dsh-client-file-upload\",\"url\":\"plugins/??@deepseek-ai/dsh-client-file-upload/client.js&rev=6d0d80e5665a\",\"rev\":\"6d0d80e5665a\",\"inject\":[\"@deepseek-ai/dsh-api-remotes\"],\"immediately\":true},{\"id\":\"@deepseek-ai/dsh-api-remotes\",\"url\":\"plugins/??@deepseek-ai/dsh-api-remotes/client.js&rev=4dc79b026d98\",\"rev\":\"4dc79b026d98\",\"inject\":[\"@deepseek-ai/dsh-api-gateway\"],\"immediately\":true},{\"id\":\"@deepseek-ai/dsh-client-ui-theme\",\"url\":\"plugins/??@deepseek-ai/dsh-client-ui-theme/client.js&rev=96fa230e6fe7\",\"rev\":\"96fa230e6fe7\",\"inject\":[\"@deepseek-ai/dsh-client-connection\",\"@deepseek-ai/dsh-client-locale\",\"@deepseek-ai/dsh-client-shortcuts\",\"@deepseek-ai/dsh-client-ui-renderer\",\"@deepseek-ai/dsh-client-ui-settings\",\"@deepseek-ai/dsh-api-remotes\"],\"immediately\":true,\"config\":{\"preference\":\"system\",\"fontSize\":14,\"codeFontSize\":11,\"terminalFontSize\":13,\"textFontFamily\":\"\",\"codeFontFamily\":\"\",\"terminalFontFamily\":\"\"}},{\"id\":\"@deepseek-ai/dsh-client-locale\",\"url\":\"plugins/??@deepseek-ai/dsh-client-locale/client.js&rev=67e836dee16c\",\"rev\":\"67e836dee16c\",\"inject\":[\"@deepseek-ai/dsh-client-connection\",\"@deepseek-ai/dsh-client-ui-renderer\",\"@deepseek-ai/dsh-client-ui-settings\",\"@deepseek-ai/dsh-api-remotes\"],\"immediately\":true,\"config\":{}},{\"id\":\"@deepseek-ai/dsh-client-shortcuts\",\"url\":\"plugins/??@deepseek-ai/dsh-client-shortcuts/client.js&rev=ef34cd3641a6\",\"rev\":\"ef34cd3641a6\",\"inject\":[\"@deepseek-ai/dsh-client-locale\"],\"config\":{\"stopSequenceMs\":500}},{\"id\":\"@deepseek-ai/dsh-client-ui-layout\",\"url\":\"plugins/??@deepseek-ai/dsh-client-ui-layout/client.js&rev=e34e2c6517ff\",\"rev\":\"e34e2c6517ff\",\"inject\":[\"@deepseek-ai/dsh-client-locale\",\"@deepseek-ai/dsh-client-ui-renderer\",\"@deepseek-ai/dsh-client-ui-session\",\"@deepseek-ai/dsh-client-ui-theme\",\"@deepseek-ai/dsh-client-shortcuts\"]},{\"id\":\"@deepseek-ai/dsh-client-ui-responsive\",\"url\":\"plugins/??@deepseek-ai/dsh-client-ui-responsive/client.js&rev=ef4a916f4ac5\",\"rev\":\"ef4a916f4ac5\",\"inject\":[\"@deepseek-ai/dsh-client-ui-renderer\"]},{\"id\":\"@deepseek-ai/dsh-client-ui-react\",\"url\":\"plugins/??@deepseek-ai/dsh-client-ui-react/client.js&rev=49a7b8adf6be\",\"rev\":\"49a7b8adf6be\",\"immediately\":true},{\"id\":\"@deepseek-ai/dsh-client-ui-slots\",\"url\":\"plugins/??@deepseek-ai/dsh-client-ui-slots/client.js&rev=66d772c72414\",\"rev\":\"66d772c72414\",\"inject\":[],\"immediately\":true},{\"id\":\"@deepseek-ai/dsh-client-ui-primitives\",\"url\":\"plugins/??@deepseek-ai/dsh-client-ui-primitives/client.js&rev=71d41ede21f8\",\"rev\":\"71d41ede21f8\",\"inject\":[],\"immediately\":true},{\"id\":\"@deepseek-ai/dsh-client-ui-dockkit\",\"url\":\"plugins/??@deepseek-ai/dsh-client-ui-dockkit/client.js&rev=ca1fa1293f0a\",\"rev\":\"ca1fa1293f0a\",\"inject\":[],\"immediately\":true},{\"id\":\"@deepseek-ai/dsh-client-ui-renderer\",\"url\":\"plugins/??@deepseek-ai/dsh-client-ui-renderer/client.js&rev=827f2f52b4c1\",\"rev\":\"827f2f52b4c1\",\"inject\":[\"@deepseek-ai/dsh-client-modules\"],\"immediately\":true},{\"id\":\"@deepseek-ai/dsh-client-ui-session\",\"url\":\"plugins/??@deepseek-ai/dsh-client-ui-session/client.js&rev=bb22f2d3245b\",\"rev\":\"bb22f2d3245b\",\"inject\":[\"@deepseek-ai/dsh-api-remote-access\",\"@deepseek-ai/dsh-api-session-controller\",\"@deepseek-ai/dsh-client-ui-renderer\"]},{\"id\":\"@deepseek-ai/dsh-client-ui-session-status\",\"url\":\"plugins/??@deepseek-ai/dsh-client-ui-session-status/client.js&rev=d959768a9b69\",\"rev\":\"d959768a9b69\",\"inject\":[\"@deepseek-ai/dsh-api-gateway\",\"@deepseek-ai/dsh-api-remote-access\",\"@deepseek-ai/dsh-api-remotes\",\"@deepseek-ai/dsh-api-session-controller\",\"@deepseek-ai/dsh-client-ui-renderer\",\"@deepseek-ai/dsh-client-ui-session\"],\"external\":[\"@deepseek-ai/dsh-api-gateway/client\"]},{\"id\":\"@deepseek-ai/dsh-client-resources\",\"url\":\"plugins/??@deepseek-ai/dsh-client-resources/client.js&rev=127bf2fe7542\",\"rev\":\"127bf2fe7542\",\"inject\":[\"@deepseek-ai/dsh-client-ui-renderer\"]},{\"id\":\"@deepseek-ai/dsh-client-ui-sidebar-right\",\"url\":\"plugins/??@deepseek-ai/dsh-client-ui-sidebar-right/client.js&rev=65293d08bfac\",\"rev\":\"65293d08bfac\",\"inject\":[\"@deepseek-ai/dsh-api-session-controller\",\"@deepseek-ai/dsh-client-resources\",\"@deepseek-ai/dsh-client-ui-conversation\",\"@deepseek-ai/dsh-client-ui-layout\",\"@deepseek-ai/dsh-client-ui-session\",\"@deepseek-ai/dsh-client-shortcuts\",\"@deepseek-ai/dsh-client-ui-context-menu\",\"@deepseek-ai/dsh-client-ui-responsive\"]},{\"id\":\"@deepseek-ai/dsh-client-ui-settings\",\"url\":\"plugins/??@deepseek-ai/dsh-client-ui-settings/client.js&rev=180499e899d6\",\"rev\":\"180499e899d6\",\"inject\":[\"@deepseek-ai/dsh-api-remotes\"],\"config\":{\"enabled\":true}},{\"id\":\"@deepseek-ai/dsh-client-ui-settings-models\",\"url\":\"plugins/??@deepseek-ai/dsh-client-ui-settings-models/client.js&rev=13214bb51e0f\",\"rev\":\"13214bb51e0f\",\"inject\":[\"@deepseek-ai/dsh-client-ui-settings\",\"@deepseek-ai/dsh-client-locale\",\"@deepseek-ai/dsh-api-remotes\"],\"config\":{\"credentialOnboarding\":true}},{\"id\":\"@deepseek-ai/dsh-client-ui-conversation\",\"url\":\"plugins/??@deepseek-ai/dsh-client-ui-conversation/client.js&rev=6657fd287cb3\",\"rev\":\"6657fd287cb3\",\"inject\":[\"@deepseek-ai/dsh-api-session-controller\",\"@deepseek-ai/dsh-client-commands\",\"@deepseek-ai/dsh-client-file-upload\",\"@deepseek-ai/dsh-client-input-trigger\",\"@deepseek-ai/dsh-client-locale\",\"@deepseek-ai/dsh-client-ui-layout\",\"@deepseek-ai/dsh-client-ui-renderer\",\"@deepseek-ai/dsh-client-ui-session\",\"@deepseek-ai/dsh-client-ui-session-status\",\"@deepseek-ai/dsh-client-ui-settings\",\"@deepseek-ai/dsh-client-ui-workspace\",\"@deepseek-ai/dsh-client-ui-context-menu\",\"@deepseek-ai/dsh-client-ui-responsive\"],\"config\":{\"busyEnter\":\"queue\",\"maxConcurrentFileUploads\":2}},{\"id\":\"@deepseek-ai/dsh-client-ui-chat\",\"url\":\"plugins/??@deepseek-ai/dsh-client-ui-chat/client.js&rev=2dc7c4369578\",\"rev\":\"2dc7c4369578\",\"inject\":[\"@deepseek-ai/dsh-api-session-controller\",\"@deepseek-ai/dsh-api-workspace-controller\",\"@deepseek-ai/dsh-client-connection\",\"@deepseek-ai/dsh-client-locale\",\"@deepseek-ai/dsh-client-ui-conversation\",\"@deepseek-ai/dsh-client-input-trigger\",\"@deepseek-ai/dsh-client-ui-layout\",\"@deepseek-ai/dsh-client-ui-renderer\",\"@deepseek-ai/dsh-client-ui-session\",\"@deepseek-ai/dsh-client-ui-settings\",\"@deepseek-ai/dsh-client-ui-sidebar-right\",\"@deepseek-ai/dsh-client-ui-workspace\",\"@deepseek-ai/dsh-client-ui-file-drag\",\"@deepseek-ai/dsh-client-ui-context-menu\"],\"config\":{\"collapseTiming\":\"completion\",\"foldedReplies\":\"all\",\"performanceUsage\":\"detailed\",\"linkOpening\":\"sidebar\"}},{\"id\":\"@deepseek-ai/dsh-client-ui-file-drag\",\"url\":\"plugins/??@deepseek-ai/dsh-client-ui-file-drag/client.js&rev=305b5c3ffd41\",\"rev\":\"305b5c3ffd41\",\"inject\":[\"@deepseek-ai/dsh-client-ui-layout\"]},{\"id\":\"@deepseek-ai/dsh-client-ui-workspace\",\"url\":\"plugins/??@deepseek-ai/dsh-client-ui-workspace/client.js&rev=d97111066e91\",\"rev\":\"d97111066e91\",\"inject\":[\"@deepseek-ai/dsh-api-remote-access\",\"@deepseek-ai/dsh-api-remotes\",\"@deepseek-ai/dsh-api-session-controller\",\"@deepseek-ai/dsh-api-workspace-controller\",\"@deepseek-ai/dsh-client-connection\",\"@deepseek-ai/dsh-client-locale\",\"@deepseek-ai/dsh-client-shortcuts\",\"@deepseek-ai/dsh-client-ui-conversation\",\"@deepseek-ai/dsh-client-ui-layout\",\"@deepseek-ai/dsh-client-ui-renderer\",\"@deepseek-ai/dsh-client-ui-session\",\"@deepseek-ai/dsh-client-ui-session-status\",\"@deepseek-ai/dsh-client-ui-sidebar\",\"@deepseek-ai/dsh-client-ui-context-menu\"],\"config\":{\"recentViewLimit\":10,\"searchRetryMs\":2000,\"searchRetryMaxMs\":30000}}],\"batches\":[{\"phase\":\"bootstrap\",\"url\":\"plugins/??@deepseek-ai/dsh-client-modules/client.js&rev=f7fe0485105b\",\"rev\":\"f7fe0485105b\",\"entries\":[\"@deepseek-ai/dsh-client-modules\"]},{\"phase\":\"application\",\"url\":\"plugins/??@deepseek-ai/dsh-typert-registry/client.js,@deepseek-ai/dsh-api-gateway/client.js,@deepseek-ai/dsh-api-remote-access/client.js,@deepseek-ai/dsh-client-ui-context-menu/client.js,@deepseek-ai/dsh-api-session-controller/client.js,@deepseek-ai/dsh-api-workspace-controller/client.js,@deepseek-ai/dsh-client-script-realm/client.js,@deepseek-ai/dsh-client-script-realm-iframe/client.js,@deepseek-ai/dsh-client-connection/client.js,@deepseek-ai/dsh-client-file-upload/client.js,@deepseek-ai/dsh-api-remotes/client.js,@deepseek-ai/dsh-client-ui-theme/client.js,@deepseek-ai/dsh-client-locale/client.js,@deepseek-ai/dsh-client-shortcuts/client.js,@deepseek-ai/dsh-client-ui-layout/client.js,@deepseek-ai/dsh-client-ui-responsive/client.js,@deepseek-ai/dsh-client-ui-react/client.js,@deepseek-ai/dsh-client-ui-slots/client.js,@deepseek-ai/dsh-client-ui-primitives/client.js,@deepseek-ai/dsh-client-ui-dockkit/client.js,@deepseek-ai/dsh-client-ui-renderer/client.js,@deepseek-ai/dsh-client-ui-session/client.js,@deepseek-ai/dsh-client-ui-session-status/client.js,@deepseek-ai/dsh-client-resources/client.js,@deepseek-ai/dsh-client-ui-sidebar-right/client.js,@deepseek-ai/dsh-client-ui-settings/client.js,@deepseek-ai/dsh-client-ui-settings-models/client.js,@deepseek-ai/dsh-client-ui-conversation/client.js,@deepseek-ai/dsh-client-ui-chat/client.js,@deepseek-ai/dsh-client-ui-file-drag/client.js,@deepseek-ai/dsh-client-ui-workspace/client.js&rev=3e2d3ef8e203\",\"rev\":\"3e2d3ef8e203\",\"entries\":[\"@deepseek-ai/dsh-typert-registry\",\"@deepseek-ai/dsh-api-gateway\",\"@deepseek-ai/dsh-api-remote-access\",\"@deepseek-ai/dsh-client-ui-context-menu\",\"@deepseek-ai/dsh-api-session-controller\",\"@deepseek-ai/dsh-api-workspace-controller\",\"@deepseek-ai/dsh-client-script-realm\",\"@deepseek-ai/dsh-client-script-realm-iframe\",\"@deepseek-ai/dsh-client-connection\",\"@deepseek-ai/dsh-client-file-upload\",\"@deepseek-ai/dsh-api-remotes\",\"@deepseek-ai/dsh-client-ui-theme\",\"@deepseek-ai/dsh-client-locale\",\"@deepseek-ai/dsh-client-shortcuts\",\"@deepseek-ai/dsh-client-ui-layout\",\"@deepseek-ai/dsh-client-ui-responsive\",\"@deepseek-ai/dsh-client-ui-react\",\"@deepseek-ai/dsh-client-ui-slots\",\"@deepseek-ai/dsh-client-ui-primitives\",\"@deepseek-ai/dsh-client-ui-dockkit\",\"@deepseek-ai/dsh-client-ui-renderer\",\"@deepseek-ai/dsh-client-ui-session\",\"@deepseek-ai/dsh-client-ui-session-status\",\"@deepseek-ai/dsh-client-resources\",\"@deepseek-ai/dsh-client-ui-sidebar-right\",\"@deepseek-ai/dsh-client-ui-settings\",\"@deepseek-ai/dsh-client-ui-settings-models\",\"@deepseek-ai/dsh-client-ui-conversation\",\"@deepseek-ai/dsh-client-ui-chat\",\"@deepseek-ai/dsh-client-ui-file-drag\",\"@deepseek-ai/dsh-client-ui-workspace\"]}]}"
        value_21 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_20,))
        value_22 = _Cell(value_21)
        value_23 = _Vector([value_22], 1)
        local_t2p_l6_67104717c4_23 = _Cell(value_23)
        value_25 = local_t2p_l6_67104717c4_23
        value_26 = value_25
        value_27 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_17, value_18, value_19, value_26, True)
        value_28 = value_27
        local_t2p_l7_cf2c831fd4_28 = value_28
        value_30 = local_t2p_l1_135d58562b_1
        value_31 = local_t2p_l2_2f5406a576_4
        value_32 = local_t2p_l7_cf2c831fd4_28
        value_33 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_30, value_31, value_32, True, True)
        value_34 = local_t2p_l7_cf2c831fd4_28
        value_35 = value_34
        value_36 = value_35
        return None
    except _Return as returned:
        return returned.value

def fn_boot_2_global_mjs_t2p_module_body____0b714e3abe(state) -> None:
    "Generated function: fn_boot_2_global_mjs_t2p_module_body____0b714e3abe"
    try:
        value_1 = fn_boot_2_global_mjs_t2p_top_0____a923f6238e(state)
        local_t2p_l8_73d7c64049_1 = value_1
        return None
    except _Return as returned:
        return returned.value

def fn_boot_2_global_mjs_t2p_module_dependencie_6f1ebd9dc8(state):
    "Generated function: fn_boot_2_global_mjs_t2p_module_dependencie_6f1ebd9dc8"
    try:
        value_1 = _Vector([], 0)
        local_t2p_l9_48b1474cb7_1 = _Cell(value_1)
        value_3 = local_t2p_l9_48b1474cb7_1
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn_boot_2_global_mjs_t2p_module_evaluate____d3d78bea45 = False
def fn_boot_2_global_mjs_t2p_module_evaluate____d3d78bea45(state) -> None:
    "Generated function: fn_boot_2_global_mjs_t2p_module_evaluate____d3d78bea45"
    global _linked_fn_boot_2_global_mjs_t2p_module_evaluate____d3d78bea45, unit_5f1acd6a945c, unit_fa6768f26563
    if not _linked_fn_boot_2_global_mjs_t2p_module_evaluate____d3d78bea45:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_boot_2_global_mjs_t2p_module_evaluate____d3d78bea45 = True
    try:
        value_1 = state.global_boot_2_global_mjs_t2p_module_record____c63ab7a6f5
        value_1 = value_1._value if not value_1._state else value_1.get()
        value_2 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleSetEntry_2655___ad1e06fb20(state, value_1, True)
        value_3 = state.global_boot_2_global_mjs_t2p_module_record____c63ab7a6f5
        value_3 = value_3._value if not value_3._state else value_3.get()
        value_4 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleLink_10_6092b55bac(state, value_3, True)
        value_5 = state.global_boot_2_global_mjs_t2p_module_record____c63ab7a6f5
        value_5 = value_5._value if not value_5._state else value_5.get()
        value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleStart_14678____e20f16cd43(state, value_5, True)
        return None
    except _Return as returned:
        return returned.value

def fn_boot_2_global_mjs_t2p_module_exports____406743add4(state):
    "Generated function: fn_boot_2_global_mjs_t2p_module_exports____406743add4"
    try:
        value_1 = _Vector([], 0)
        local_t2p_l10_bfb1783f2d_1 = _Cell(value_1)
        value_3 = local_t2p_l10_bfb1783f2d_1
        return value_3
        return None
    except _Return as returned:
        return returned.value

def fn_boot_2_global_mjs_t2p_module_imports____ba3b6730f1(state):
    "Generated function: fn_boot_2_global_mjs_t2p_module_imports____ba3b6730f1"
    try:
        value_1 = _Vector([], 0)
        local_t2p_l11_3de17e38ad_1 = _Cell(value_1)
        value_3 = local_t2p_l11_3de17e38ad_1
        return value_3
        return None
    except _Return as returned:
        return returned.value

def fn_boot_2_global_mjs_t2p_module_reference_b_3feb45c994(state):
    "Generated function: fn_boot_2_global_mjs_t2p_module_reference_b_3feb45c994"
    _leaf_result = None
    value_1 = state.global_boot_2_global_mjs_t2p_module_record____c63ab7a6f5
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn_boot_2_global_mjs__initialization_____8487d0d35c = False
def fn_boot_2_global_mjs__initialization_____8487d0d35c(state) -> None:
    "Generated function: fn_boot_2_global_mjs__initialization_____8487d0d35c"
    global _linked_fn_boot_2_global_mjs__initialization_____8487d0d35c, unit_5f1acd6a945c, unit_fa6768f26563
    if not _linked_fn_boot_2_global_mjs__initialization_____8487d0d35c:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_boot_2_global_mjs__initialization_____8487d0d35c = True
    try:
        value_1 = state.global_boot_2_global_mjs_t2p_module_record____c63ab7a6f5
        value_1 = value_1._value if not value_1._state else value_1.get()
        def value_2():
            def invoke():
                return fn_boot_2_global_mjs_t2p_module_dependencie_6f1ebd9dc8(state)
            def clone():
                return value_2()
            return _Function(fn_boot_2_global_mjs_t2p_module_dependencie_6f1ebd9dc8, invoke, clone, state._function_code(fn_boot_2_global_mjs_t2p_module_dependencie_6f1ebd9dc8), (state, ))
        value_3 = value_2()
        def value_4():
            def invoke():
                return fn_boot_2_global_mjs_t2p_module_body____0b714e3abe(state)
            def clone():
                return value_4()
            return _Function(fn_boot_2_global_mjs_t2p_module_body____0b714e3abe, invoke, clone, state._function_code(fn_boot_2_global_mjs_t2p_module_body____0b714e3abe), (state, ))
        value_5 = value_4()
        value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleConfigure_4875__aba4a9a57c(state, value_1, value_3, value_5, True)
        value_7 = state.global_boot_2_global_mjs_t2p_module_record____c63ab7a6f5
        value_7 = value_7._value if not value_7._state else value_7.get()
        def value_8():
            def invoke():
                return fn_boot_2_global_mjs_t2p_module_exports____406743add4(state)
            def clone():
                return value_8()
            return _Function(fn_boot_2_global_mjs_t2p_module_exports____406743add4, invoke, clone, state._function_code(fn_boot_2_global_mjs_t2p_module_exports____406743add4), (state, ))
        value_9 = value_8()
        def value_10():
            def invoke():
                return fn_boot_2_global_mjs_t2p_module_imports____ba3b6730f1(state)
            def clone():
                return value_10()
            return _Function(fn_boot_2_global_mjs_t2p_module_imports____ba3b6730f1, invoke, clone, state._function_code(fn_boot_2_global_mjs_t2p_module_imports____ba3b6730f1), (state, ))
        value_11 = value_10()
        value_12 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleExports_e8b085077c(state, value_7, value_9, value_11, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_boot_2_global_mjs_t2p_module_record___in_f8dc4dc2c5 = False
def fn_boot_2_global_mjs_t2p_module_record___in_f8dc4dc2c5(state):
    "Generated function: fn_boot_2_global_mjs_t2p_module_record___in_f8dc4dc2c5"
    global _linked_fn_boot_2_global_mjs_t2p_module_record___in_f8dc4dc2c5, unit_fa6768f26563
    if not _linked_fn_boot_2_global_mjs_t2p_module_record___in_f8dc4dc2c5:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_boot_2_global_mjs_t2p_module_record___in_f8dc4dc2c5 = True
    try:
        value_1 = _Vector([], 0)
        local_t2p_l0_f2d30b3280_1 = _Cell(value_1)
        value_3 = local_t2p_l0_f2d30b3280_1
        value_4 = value_3
        value_5 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleNew_2069____adae88c456(state, value_4, True)
        return value_5
        return None
    except _Return as returned:
        return returned.value

def fn_boot_2_global_mjs__initialization_cell___e307542d8d(state) -> None:
    "Generated function: fn_boot_2_global_mjs__initialization_cell___e307542d8d"
    try:
        value_1 = fn_boot_2_global_mjs__initialization_____8487d0d35c(state)
        return value_1
        return None
    except _Return as returned:
        return returned.value
