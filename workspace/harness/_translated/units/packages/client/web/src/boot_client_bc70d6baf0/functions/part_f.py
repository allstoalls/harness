# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_packages_client_web_src_boot_client_ts_t_1a37e55282 = False
def fn_packages_client_web_src_boot_client_ts_t_1a37e55282(state) -> None:
    "Generated function: fn_packages_client_web_src_boot_client_ts_t_1a37e55282"
    global _linked_fn_packages_client_web_src_boot_client_ts_t_1a37e55282, unit_51fda80c043a, unit_73e301235121, unit_9cf40e83cb9a, unit_b302c8ce0eaa, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn_packages_client_web_src_boot_client_ts_t_1a37e55282:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from harness._translated.units.packages.client.web.src import boot_client_bc70d6baf0 as unit_b302c8ce0eaa
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_web_src_boot_client_ts_t_1a37e55282 = True
    try:
        value_1 = state.global_packages_client_web_src_boot_client_ts_r_e278dab6be
        value_1 = value_1._value if not value_1._state else value_1.get()
        value_2 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Set", True, True)
        value_3 = "@deepseek-ai/dsh-client-modules"
        value_4 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_3,))
        value_5 = _Cell(value_4)
        value_6 = "@deepseek-ai/dsh-api-session-controller"
        value_7 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_6,))
        value_8 = _Cell(value_7)
        value_9 = "@deepseek-ai/dsh-client-ui-renderer"
        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_9,))
        value_11 = _Cell(value_10)
        value_12 = "@deepseek-ai/dsh-client-ui-layout"
        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_12,))
        value_14 = _Cell(value_13)
        value_15 = "@deepseek-ai/dsh-client-ui-session"
        value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_15,))
        value_17 = _Cell(value_16)
        value_18 = "@deepseek-ai/dsh-client-ui-session-status"
        value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_18,))
        value_20 = _Cell(value_19)
        value_21 = "@deepseek-ai/dsh-client-ui-chat"
        value_22 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_21,))
        value_23 = _Cell(value_22)
        value_24 = "@deepseek-ai/dsh-client-ui-sidebar"
        value_25 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_24,))
        value_26 = _Cell(value_25)
        value_27 = _Vector([value_5, value_8, value_11, value_14, value_17, value_20, value_23, value_26], 8)
        local_t2p_l17_abcbcd630c_27 = _Cell(value_27)
        value_29 = local_t2p_l17_abcbcd630c_27
        value_30 = value_29
        value_31 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_30, True)
        value_32 = _Cell(value_31)
        value_33 = _Vector([value_32], 1)
        local_t2p_l18_8601e4b9fd_33 = _Cell(value_33)
        value_35 = local_t2p_l18_8601e4b9fd_33
        value_36 = value_35
        value_37 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_2, value_36, True)
        value_38 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_1, value_37, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_boot_client_ts_t_b533ddb899 = False
def fn_packages_client_web_src_boot_client_ts_t_b533ddb899(state, local_t2p_l35_b2aa569bbd_0, _by_value=False) -> None:
    "Generated function: fn_packages_client_web_src_boot_client_ts_t_b533ddb899"
    if not _by_value:
        local_t2p_l35_b2aa569bbd_0 = local_t2p_l35_b2aa569bbd_0._value if not local_t2p_l35_b2aa569bbd_0._state else local_t2p_l35_b2aa569bbd_0.get()
    global _linked_fn_packages_client_web_src_boot_client_ts_t_b533ddb899, unit_a28d0c353178, unit_a3f5c78ce292, unit_e1a6172a35cc, unit_ea5f73aae547
    if not _linked_fn_packages_client_web_src_boot_client_ts_t_b533ddb899:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from harness._translated.units.packages.client.web.src.boot_client_bc70d6baf0.functions import part_7 as unit_e1a6172a35cc
        from harness._translated.units.packages.client.web.src.boot_client_bc70d6baf0.functions import part_3 as unit_ea5f73aae547
        _linked_fn_packages_client_web_src_boot_client_ts_t_b533ddb899 = True
    try:
        value_2 = local_t2p_l35_b2aa569bbd_0
        value_3 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_2, True)
        value_4 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_3, True)
        if value_4:
            value_5 = local_t2p_l35_b2aa569bbd_0
            def value_6():
                def invoke(argument0):
                    return unit_ea5f73aae547.fn_packages_client_web_src_boot_client_ts_t_8b20f8030c(state, _Cell(argument0))
                def clone():
                    return value_6()
                return _Function(unit_ea5f73aae547.fn_packages_client_web_src_boot_client_ts_t_8b20f8030c, invoke, clone, state._function_code(unit_ea5f73aae547.fn_packages_client_web_src_boot_client_ts_t_8b20f8030c), (state, ))
            value_7 = value_6()
            value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_5, value_7, True)
        else:
            value_9 = local_t2p_l35_b2aa569bbd_0
            def value_10():
                def invoke(argument0):
                    return unit_e1a6172a35cc.fn_packages_client_web_src_boot_client_ts_t_13dfadf3af(state, _Cell(argument0))
                def clone():
                    return value_10()
                return _Function(unit_e1a6172a35cc.fn_packages_client_web_src_boot_client_ts_t_13dfadf3af, invoke, clone, state._function_code(unit_e1a6172a35cc.fn_packages_client_web_src_boot_client_ts_t_13dfadf3af), (state, ))
            value_11 = value_10()
            value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_9, value_11, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_boot_client_ts_t_1028a8da5e = False
def fn_packages_client_web_src_boot_client_ts_t_1028a8da5e(state, local_t2p_l42_cf6373f4d7_0, _by_value=False) -> None:
    "Generated function: fn_packages_client_web_src_boot_client_ts_t_1028a8da5e"
    if not _by_value:
        local_t2p_l42_cf6373f4d7_0 = local_t2p_l42_cf6373f4d7_0._value if not local_t2p_l42_cf6373f4d7_0._state else local_t2p_l42_cf6373f4d7_0.get()
    global _linked_fn_packages_client_web_src_boot_client_ts_t_1028a8da5e, unit_38893bb4b46f, unit_51fda80c043a, unit_7b3fe7ddb961, unit_a28d0c353178, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_packages_client_web_src_boot_client_ts_t_1028a8da5e:
        from harness._translated.units.packages.client.web.src.boot_client_bc70d6baf0.functions import part_c as unit_38893bb4b46f
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_packages_client_web_src_boot_client_ts_t_1028a8da5e = True
    try:
        value_2 = local_t2p_l42_cf6373f4d7_0
        value_3 = local_t2p_l42_cf6373f4d7_0
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_3, "loader_2560", True)
        local_t2p_l43_afdf41e8b9_4 = value_4
        value_6 = local_t2p_l43_afdf41e8b9_4
        value_7 = "entries"
        value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_7,))
        value_9 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_6, value_8, True)
        local_t2p_l44_98e87f3811_9 = value_9
        value_11 = local_t2p_l43_afdf41e8b9_4
        value_12 = local_t2p_l44_98e87f3811_9
        value_13 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_11, value_12, True)
        local_t2p_l45_43479e4ff3_13 = value_13
        value_15 = local_t2p_l45_43479e4ff3_13
        value_16 = local_t2p_l43_afdf41e8b9_4
        value_17 = local_t2p_l44_98e87f3811_9
        value_18 = _Vector([], 0)
        local_t2p_l46_1d7e83e9bb_18 = _Cell(value_18)
        value_20 = local_t2p_l46_1d7e83e9bb_18
        value_21 = value_20
        value_22 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_15, value_16, value_17, value_21, True)
        value_23 = value_22
        value_24 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_2, value_23, True)
        value_25 = local_t2p_l42_cf6373f4d7_0
        def value_26():
            def invoke(argument0):
                return unit_38893bb4b46f.fn_packages_client_web_src_boot_client_ts_t_bd1200b1b1(state, _Cell(argument0))
            def clone():
                return value_26()
            return _Function(unit_38893bb4b46f.fn_packages_client_web_src_boot_client_ts_t_bd1200b1b1, invoke, clone, state._function_code(unit_38893bb4b46f.fn_packages_client_web_src_boot_client_ts_t_bd1200b1b1), (state, ))
        value_27 = value_26()
        value_28 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_25, value_27, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_boot_client_ts_t_250babc1f5 = False
def fn_packages_client_web_src_boot_client_ts_t_250babc1f5(state, local_t2p_l60_9f8a8b22eb_0, _by_value=False) -> None:
    "Generated function: fn_packages_client_web_src_boot_client_ts_t_250babc1f5"
    if not _by_value:
        local_t2p_l60_9f8a8b22eb_0 = local_t2p_l60_9f8a8b22eb_0._value if not local_t2p_l60_9f8a8b22eb_0._state else local_t2p_l60_9f8a8b22eb_0.get()
    global _linked_fn_packages_client_web_src_boot_client_ts_t_250babc1f5, unit_a28d0c353178, unit_e1a6172a35cc
    if not _linked_fn_packages_client_web_src_boot_client_ts_t_250babc1f5:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.packages.client.web.src.boot_client_bc70d6baf0.functions import part_7 as unit_e1a6172a35cc
        _linked_fn_packages_client_web_src_boot_client_ts_t_250babc1f5 = True
    try:
        value_2 = local_t2p_l60_9f8a8b22eb_0
        value_3 = local_t2p_l60_9f8a8b22eb_0
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_3, True)
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncBeginForOf_17608__7ca99ba829(state, value_2, value_4, "rows is not iterable", True)
        value_6 = local_t2p_l60_9f8a8b22eb_0
        def value_7():
            def invoke(argument0):
                return unit_e1a6172a35cc.fn_packages_client_web_src_boot_client_ts_t_032f19edb8(state, _Cell(argument0))
            def clone():
                return value_7()
            return _Function(unit_e1a6172a35cc.fn_packages_client_web_src_boot_client_ts_t_032f19edb8, invoke, clone, state._function_code(unit_e1a6172a35cc.fn_packages_client_web_src_boot_client_ts_t_032f19edb8), (state, ))
        value_8 = value_7()
        value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_6, value_8, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_boot_client_ts_t_06af1e8beb = False
def fn_packages_client_web_src_boot_client_ts_t_06af1e8beb(state, local_t2p_l103_c6600a5705_0, _by_value=False) -> None:
    "Generated function: fn_packages_client_web_src_boot_client_ts_t_06af1e8beb"
    if not _by_value:
        local_t2p_l103_c6600a5705_0 = local_t2p_l103_c6600a5705_0._value if not local_t2p_l103_c6600a5705_0._state else local_t2p_l103_c6600a5705_0.get()
    global _linked_fn_packages_client_web_src_boot_client_ts_t_06af1e8beb, unit_51fda80c043a, unit_5f1acd6a945c, unit_67d294ad5d03, unit_7b3fe7ddb961, unit_a28d0c353178, unit_ac2a4879f67a, unit_cd5b24ca1017, unit_d79bc5f7d0bd
    if not _linked_fn_packages_client_web_src_boot_client_ts_t_06af1e8beb:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from harness._translated.units.vendor.loader.src import index_b5ef427193 as unit_67d294ad5d03
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from harness._translated.units.packages.client.web.src.boot_client_bc70d6baf0.functions import part_9 as unit_cd5b24ca1017
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_packages_client_web_src_boot_client_ts_t_06af1e8beb = True
    try:
        value_2 = local_t2p_l103_c6600a5705_0
        value_3 = local_t2p_l103_c6600a5705_0
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_3, "ctx_2488", True)
        local_t2p_l104_7e36effbcb_4 = value_4
        value_6 = local_t2p_l104_7e36effbcb_4
        value_7 = "use"
        value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_7,))
        value_9 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_6, value_8, True)
        local_t2p_l105_94afa48e74_9 = value_9
        value_11 = local_t2p_l104_7e36effbcb_4
        value_12 = local_t2p_l105_94afa48e74_9
        value_13 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_11, value_12, True)
        local_t2p_l106_ce297db04e_13 = value_13
        value_15 = local_t2p_l106_ce297db04e_13
        value_16 = local_t2p_l104_7e36effbcb_4
        value_17 = local_t2p_l105_94afa48e74_9
        value_18 = state.global_vendor_loader_src_index_ts_t2p_module_re_416afaca93
        value_18 = value_18._value if not value_18._state else value_18.get()
        value_19 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_18, "default", "Loader", True)
        value_20 = _Cell(value_19)
        value_21 = _Vector([value_20], 1)
        local_t2p_l107_4e12ac27c8_21 = _Cell(value_21)
        value_23 = local_t2p_l107_4e12ac27c8_21
        value_24 = value_23
        value_25 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_15, value_16, value_17, value_24, True)
        value_26 = value_25
        value_27 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_2, value_26, True)
        value_28 = local_t2p_l103_c6600a5705_0
        def value_29():
            def invoke(argument0):
                return unit_cd5b24ca1017.fn_packages_client_web_src_boot_client_ts_t_89bfc314b7(state, _Cell(argument0))
            def clone():
                return value_29()
            return _Function(unit_cd5b24ca1017.fn_packages_client_web_src_boot_client_ts_t_89bfc314b7, invoke, clone, state._function_code(unit_cd5b24ca1017.fn_packages_client_web_src_boot_client_ts_t_89bfc314b7), (state, ))
        value_30 = value_29()
        value_31 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_28, value_30, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_boot_client_ts_t_0849b87eff = False
def fn_packages_client_web_src_boot_client_ts_t_0849b87eff(state, local_t2p_l146_e0c98ecf34_0, local_t2p_l147_f90dc91665_1, local_t2p_l148_6d4368a803_2, local_t2p_l149_a3697c3e83_3, _by_value=False):
    "Generated function: fn_packages_client_web_src_boot_client_ts_t_0849b87eff"
    if not _by_value:
        local_t2p_l146_e0c98ecf34_0 = local_t2p_l146_e0c98ecf34_0._value if not local_t2p_l146_e0c98ecf34_0._state else local_t2p_l146_e0c98ecf34_0.get()
        local_t2p_l147_f90dc91665_1 = local_t2p_l147_f90dc91665_1._value if not local_t2p_l147_f90dc91665_1._state else local_t2p_l147_f90dc91665_1.get()
        local_t2p_l149_a3697c3e83_3 = local_t2p_l149_a3697c3e83_3._value if not local_t2p_l149_a3697c3e83_3._state else local_t2p_l149_a3697c3e83_3.get()
    global _linked_fn_packages_client_web_src_boot_client_ts_t_0849b87eff, unit_51fda80c043a, unit_93e4950c2289
    if not _linked_fn_packages_client_web_src_boot_client_ts_t_0849b87eff:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.packages.client.web.src.boot_client_bc70d6baf0.functions import part_a as unit_93e4950c2289
        _linked_fn_packages_client_web_src_boot_client_ts_t_0849b87eff = True
    try:
        value_5 = local_t2p_l149_a3697c3e83_3
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l146_e0c98ecf34_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l147_f90dc91665_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l149_a3697c3e83_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = unit_93e4950c2289.fn_packages_client_web_src_boot_client_ts_t_fce7c254f9(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_boot_client_ts_t_2d2b5c15fb = False
def fn_packages_client_web_src_boot_client_ts_t_2d2b5c15fb(state, local_t2p_l293_f687b2b006_0, _by_value=False) -> None:
    "Generated function: fn_packages_client_web_src_boot_client_ts_t_2d2b5c15fb"
    if not _by_value:
        local_t2p_l293_f687b2b006_0 = local_t2p_l293_f687b2b006_0._value if not local_t2p_l293_f687b2b006_0._state else local_t2p_l293_f687b2b006_0.get()
    global _linked_fn_packages_client_web_src_boot_client_ts_t_2d2b5c15fb, unit_a28d0c353178, unit_e1a6172a35cc
    if not _linked_fn_packages_client_web_src_boot_client_ts_t_2d2b5c15fb:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.packages.client.web.src.boot_client_bc70d6baf0.functions import part_7 as unit_e1a6172a35cc
        _linked_fn_packages_client_web_src_boot_client_ts_t_2d2b5c15fb = True
    try:
        value_2 = local_t2p_l293_f687b2b006_0
        value_3 = local_t2p_l293_f687b2b006_0
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_3, True)
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_2, "state_4938", value_4, True)
        value_6 = local_t2p_l293_f687b2b006_0
        def value_7():
            def invoke(argument0):
                return unit_e1a6172a35cc.fn_packages_client_web_src_boot_client_ts_t_dcf804126b(state, _Cell(argument0))
            def clone():
                return value_7()
            return _Function(unit_e1a6172a35cc.fn_packages_client_web_src_boot_client_ts_t_dcf804126b, invoke, clone, state._function_code(unit_e1a6172a35cc.fn_packages_client_web_src_boot_client_ts_t_dcf804126b), (state, ))
        value_8 = value_7()
        value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_6, value_8, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_boot_client_ts_t_239230b551 = False
def fn_packages_client_web_src_boot_client_ts_t_239230b551(state, local_t2p_l309_1a90556cb8_0, _by_value=False) -> None:
    "Generated function: fn_packages_client_web_src_boot_client_ts_t_239230b551"
    if not _by_value:
        local_t2p_l309_1a90556cb8_0 = local_t2p_l309_1a90556cb8_0._value if not local_t2p_l309_1a90556cb8_0._state else local_t2p_l309_1a90556cb8_0.get()
    global _linked_fn_packages_client_web_src_boot_client_ts_t_239230b551, unit_5235196eaa86, unit_a28d0c353178, unit_a3f5c78ce292, unit_cd5b24ca1017
    if not _linked_fn_packages_client_web_src_boot_client_ts_t_239230b551:
        from harness._translated.units.packages.client.web.src.boot_client_bc70d6baf0.functions import part_e as unit_5235196eaa86
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from harness._translated.units.packages.client.web.src.boot_client_bc70d6baf0.functions import part_9 as unit_cd5b24ca1017
        _linked_fn_packages_client_web_src_boot_client_ts_t_239230b551 = True
    try:
        value_2 = local_t2p_l309_1a90556cb8_0
        value_3 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_2, True)
        value_4 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_3, True)
        if value_4:
            value_5 = local_t2p_l309_1a90556cb8_0
            def value_6():
                def invoke(argument0):
                    return unit_cd5b24ca1017.fn_packages_client_web_src_boot_client_ts_t_31db5428c7(state, _Cell(argument0))
                def clone():
                    return value_6()
                return _Function(unit_cd5b24ca1017.fn_packages_client_web_src_boot_client_ts_t_31db5428c7, invoke, clone, state._function_code(unit_cd5b24ca1017.fn_packages_client_web_src_boot_client_ts_t_31db5428c7), (state, ))
            value_7 = value_6()
            value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_5, value_7, True)
        else:
            value_9 = local_t2p_l309_1a90556cb8_0
            def value_10():
                def invoke(argument0):
                    return unit_5235196eaa86.fn_packages_client_web_src_boot_client_ts_t_d0989a899a(state, _Cell(argument0))
                def clone():
                    return value_10()
                return _Function(unit_5235196eaa86.fn_packages_client_web_src_boot_client_ts_t_d0989a899a, invoke, clone, state._function_code(unit_5235196eaa86.fn_packages_client_web_src_boot_client_ts_t_d0989a899a), (state, ))
            value_11 = value_10()
            value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_9, value_11, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_boot_client_ts_t_661857332d = False
def fn_packages_client_web_src_boot_client_ts_t_661857332d(state, local_t2p_l316_152145f1e3_0, _by_value=False) -> None:
    "Generated function: fn_packages_client_web_src_boot_client_ts_t_661857332d"
    if not _by_value:
        local_t2p_l316_152145f1e3_0 = local_t2p_l316_152145f1e3_0._value if not local_t2p_l316_152145f1e3_0._state else local_t2p_l316_152145f1e3_0.get()
    global _linked_fn_packages_client_web_src_boot_client_ts_t_661857332d, unit_a28d0c353178, unit_ea5f73aae547, unit_f31d911e58cc
    if not _linked_fn_packages_client_web_src_boot_client_ts_t_661857332d:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.packages.client.web.src.boot_client_bc70d6baf0.functions import part_3 as unit_ea5f73aae547
        from harness._translated.units.packages.client.web.src.boot_client_bc70d6baf0.functions import part_d as unit_f31d911e58cc
        _linked_fn_packages_client_web_src_boot_client_ts_t_661857332d = True
    try:
        value_2 = local_t2p_l316_152145f1e3_0
        value_3 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncNextForOf_17823___6432ac7f3d(state, value_2, True)
        if value_3:
            value_4 = local_t2p_l316_152145f1e3_0
            def value_5():
                def invoke(argument0):
                    return unit_f31d911e58cc.fn_packages_client_web_src_boot_client_ts_t_8dc1f223f0(state, _Cell(argument0))
                def clone():
                    return value_5()
                return _Function(unit_f31d911e58cc.fn_packages_client_web_src_boot_client_ts_t_8dc1f223f0, invoke, clone, state._function_code(unit_f31d911e58cc.fn_packages_client_web_src_boot_client_ts_t_8dc1f223f0), (state, ))
            value_6 = value_5()
            value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_4, value_6, True)
        else:
            value_8 = local_t2p_l316_152145f1e3_0
            def value_9():
                def invoke(argument0):
                    return unit_ea5f73aae547.fn_packages_client_web_src_boot_client_ts_t_7d4226bbfd(state, _Cell(argument0))
                def clone():
                    return value_9()
                return _Function(unit_ea5f73aae547.fn_packages_client_web_src_boot_client_ts_t_7d4226bbfd, invoke, clone, state._function_code(unit_ea5f73aae547.fn_packages_client_web_src_boot_client_ts_t_7d4226bbfd), (state, ))
            value_10 = value_9()
            value_11 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_8, value_10, True)
        return None
    except _Return as returned:
        return returned.value
