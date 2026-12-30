# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_packages_client_web_src_boot_client_ts_t_2abb31a5be = False
def fn_packages_client_web_src_boot_client_ts_t_2abb31a5be(state) -> None:
    "Generated function: fn_packages_client_web_src_boot_client_ts_t_2abb31a5be"
    global _linked_fn_packages_client_web_src_boot_client_ts_t_2abb31a5be, unit_5f1acd6a945c, unit_b302c8ce0eaa, unit_fa6768f26563
    if not _linked_fn_packages_client_web_src_boot_client_ts_t_2abb31a5be:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from harness._translated.units.packages.client.web.src import boot_client_bc70d6baf0 as unit_b302c8ce0eaa
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_web_src_boot_client_ts_t_2abb31a5be = True
    try:
        value_1 = state.global_packages_client_web_src_boot_client_ts_t_32a2918cad
        value_1 = value_1._value if not value_1._state else value_1.get()
        value_2 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleSetEntry_2655___ad1e06fb20(state, value_1, True)
        value_3 = state.global_packages_client_web_src_boot_client_ts_t_32a2918cad
        value_3 = value_3._value if not value_3._state else value_3.get()
        value_4 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleLink_10_6092b55bac(state, value_3, True)
        value_5 = state.global_packages_client_web_src_boot_client_ts_t_32a2918cad
        value_5 = value_5._value if not value_5._state else value_5.get()
        value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleStart_14678____e20f16cd43(state, value_5, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_boot_client_ts_t_8b20f8030c = False
def fn_packages_client_web_src_boot_client_ts_t_8b20f8030c(state, local_t2p_l32_adacdc6612_0, _by_value=False) -> None:
    "Generated function: fn_packages_client_web_src_boot_client_ts_t_8b20f8030c"
    if not _by_value:
        local_t2p_l32_adacdc6612_0 = local_t2p_l32_adacdc6612_0._value if not local_t2p_l32_adacdc6612_0._state else local_t2p_l32_adacdc6612_0.get()
    global _linked_fn_packages_client_web_src_boot_client_ts_t_8b20f8030c, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_e1a6172a35cc
    if not _linked_fn_packages_client_web_src_boot_client_ts_t_8b20f8030c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from harness._translated.units.packages.client.web.src.boot_client_bc70d6baf0.functions import part_7 as unit_e1a6172a35cc
        _linked_fn_packages_client_web_src_boot_client_ts_t_8b20f8030c = True
    try:
        value_2 = local_t2p_l32_adacdc6612_0
        value_3 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_2, "onEntryState_2503", True)
        local_t2p_l33_2273933e52_3 = value_3
        value_5 = local_t2p_l33_2273933e52_3
        value_6 = value_5.tag
        value_7 = value_6 == 0
        value_8 = value_7
        if not value_7:
            value_9 = local_t2p_l33_2273933e52_3
            value_10 = value_9.tag
            value_11 = value_10 == 1
            value_8 = value_11
        if value_8:
            value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_12 = value_13
        else:
            value_14 = local_t2p_l33_2273933e52_3
            value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_16 = local_t2p_l32_adacdc6612_0
            value_17 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_16, "entry_3019", True)
            value_18 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_17, "options", True)
            value_19 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_18, "name", True)
            value_20 = _Cell(value_19)
            value_21 = "failed"
            value_22 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_21,))
            value_23 = _Cell(value_22)
            value_24 = _Vector([value_20, value_23], 2)
            local_t2p_l34_ff37ecc8ca_24 = _Cell(value_24)
            value_26 = local_t2p_l34_ff37ecc8ca_24
            value_27 = value_26
            value_28 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_14, value_15, value_27, "onEntryState", True, True)
            value_12 = value_28
        value_29 = value_12
        value_30 = local_t2p_l32_adacdc6612_0
        def value_31():
            def invoke(argument0):
                return unit_e1a6172a35cc.fn_packages_client_web_src_boot_client_ts_t_13dfadf3af(state, _Cell(argument0))
            def clone():
                return value_31()
            return _Function(unit_e1a6172a35cc.fn_packages_client_web_src_boot_client_ts_t_13dfadf3af, invoke, clone, state._function_code(unit_e1a6172a35cc.fn_packages_client_web_src_boot_client_ts_t_13dfadf3af), (state, ))
        value_32 = value_31()
        value_33 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_30, value_32, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_boot_client_ts_t_215cc86900 = False
def fn_packages_client_web_src_boot_client_ts_t_215cc86900(state, local_t2p_l108_d9cd7b3475_0, _by_value=False) -> None:
    "Generated function: fn_packages_client_web_src_boot_client_ts_t_215cc86900"
    if not _by_value:
        local_t2p_l108_d9cd7b3475_0 = local_t2p_l108_d9cd7b3475_0._value if not local_t2p_l108_d9cd7b3475_0._state else local_t2p_l108_d9cd7b3475_0.get()
    global _linked_fn_packages_client_web_src_boot_client_ts_t_215cc86900, unit_a28d0c353178, unit_cfff9b7372dd
    if not _linked_fn_packages_client_web_src_boot_client_ts_t_215cc86900:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.packages.client.web.src.boot_client_bc70d6baf0.functions import part_f as unit_cfff9b7372dd
        _linked_fn_packages_client_web_src_boot_client_ts_t_215cc86900 = True
    try:
        value_2 = local_t2p_l108_d9cd7b3475_0
        value_3 = local_t2p_l108_d9cd7b3475_0
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_3, True)
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_2, "onEntryState_2503", value_4, True)
        value_6 = local_t2p_l108_d9cd7b3475_0
        def value_7():
            def invoke(argument0):
                return unit_cfff9b7372dd.fn_packages_client_web_src_boot_client_ts_t_06af1e8beb(state, _Cell(argument0))
            def clone():
                return value_7()
            return _Function(unit_cfff9b7372dd.fn_packages_client_web_src_boot_client_ts_t_06af1e8beb, invoke, clone, state._function_code(unit_cfff9b7372dd.fn_packages_client_web_src_boot_client_ts_t_06af1e8beb), (state, ))
        value_8 = value_7()
        value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_6, value_8, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_boot_client_ts_t_f801ebd32b = False
def fn_packages_client_web_src_boot_client_ts_t_f801ebd32b(state, local_t2p_l112_d2555c70f0_0, _by_value=False) -> None:
    "Generated function: fn_packages_client_web_src_boot_client_ts_t_f801ebd32b"
    if not _by_value:
        local_t2p_l112_d2555c70f0_0 = local_t2p_l112_d2555c70f0_0._value if not local_t2p_l112_d2555c70f0_0._state else local_t2p_l112_d2555c70f0_0.get()
    global _linked_fn_packages_client_web_src_boot_client_ts_t_f801ebd32b, unit_888e6706d892, unit_a28d0c353178
    if not _linked_fn_packages_client_web_src_boot_client_ts_t_f801ebd32b:
        from harness._translated.units.packages.client.web.src.boot_client_bc70d6baf0.functions import part_b as unit_888e6706d892
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_packages_client_web_src_boot_client_ts_t_f801ebd32b = True
    try:
        value_2 = local_t2p_l112_d2555c70f0_0
        value_3 = local_t2p_l112_d2555c70f0_0
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_3, True)
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_2, "manifest_2493", value_4, True)
        value_6 = local_t2p_l112_d2555c70f0_0
        def value_7():
            def invoke(argument0):
                return unit_888e6706d892.fn_packages_client_web_src_boot_client_ts_t_c6aca5de89(state, _Cell(argument0))
            def clone():
                return value_7()
            return _Function(unit_888e6706d892.fn_packages_client_web_src_boot_client_ts_t_c6aca5de89, invoke, clone, state._function_code(unit_888e6706d892.fn_packages_client_web_src_boot_client_ts_t_c6aca5de89), (state, ))
        value_8 = value_7()
        value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_6, value_8, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_boot_client_ts_t_29bb56ebed = False
def fn_packages_client_web_src_boot_client_ts_t_29bb56ebed(state, local_t2p_l156_cfe87aebb9_0, _by_value=False) -> None:
    "Generated function: fn_packages_client_web_src_boot_client_ts_t_29bb56ebed"
    if not _by_value:
        local_t2p_l156_cfe87aebb9_0 = local_t2p_l156_cfe87aebb9_0._value if not local_t2p_l156_cfe87aebb9_0._state else local_t2p_l156_cfe87aebb9_0.get()
    global _linked_fn_packages_client_web_src_boot_client_ts_t_29bb56ebed, unit_4bfcc7e927f9, unit_51fda80c043a, unit_6c5cccf173a0, unit_73e301235121, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_packages_client_web_src_boot_client_ts_t_29bb56ebed:
        from harness._translated.units.packages.client.web.src.boot_client_bc70d6baf0.functions import part_5 as unit_4bfcc7e927f9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.packages.client.web.src.boot_client_bc70d6baf0.functions import part_2 as unit_6c5cccf173a0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_packages_client_web_src_boot_client_ts_t_29bb56ebed = True
    try:
        value_2 = local_t2p_l156_cfe87aebb9_0
        value_3 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Error", True, True)
        value_4 = "web boot: "
        value_5 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_4,))
        value_6 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "String", True, True)
        value_7 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_8 = local_t2p_l156_cfe87aebb9_0
        value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_8, "required_5599", True)
        value_10 = _Cell(value_9)
        value_11 = _Vector([value_10], 1)
        local_t2p_l157_50fb04dc1b_11 = _Cell(value_11)
        value_13 = local_t2p_l157_50fb04dc1b_11
        value_14 = value_13
        value_15 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_6, value_7, value_14, "String", True, True)
        value_16 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_15, True)
        value_17 = " required "
        value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_17,))
        value_19 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_16, value_18, True)
        value_20 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_5, value_19, True)
        def value_21():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_6c5cccf173a0.fn_packages_client_web_src_boot_client_ts_t_21e994f4c0(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_21()
            return _Function(unit_6c5cccf173a0.fn_packages_client_web_src_boot_client_ts_t_21e994f4c0, invoke, clone, state._function_code(unit_6c5cccf173a0.fn_packages_client_web_src_boot_client_ts_t_21e994f4c0), (state, ))
        value_22 = value_21()
        value_23 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "packages_client_web_src_boot_client_ts:6206", "entryNoun", 1.0, "", True, True, value_22, True)
        value_24 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_25 = local_t2p_l156_cfe87aebb9_0
        value_26 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_25, "required_5599", True)
        value_27 = _Cell(value_26)
        value_28 = _Vector([value_27], 1)
        local_t2p_l158_d72a5b5a82_28 = _Cell(value_28)
        value_30 = local_t2p_l158_d72a5b5a82_28
        value_31 = value_30
        value_32 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_23, value_24, value_31, "entryNoun", True, True)
        value_33 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_32, True)
        value_34 = " did not activate\n"
        value_35 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_34,))
        value_36 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_33, value_35, True)
        value_37 = local_t2p_l156_cfe87aebb9_0
        value_38 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_37, "lines_5697", True)
        local_t2p_l159_6525af1b89_38 = value_38
        value_40 = local_t2p_l159_6525af1b89_38
        value_41 = "join"
        value_42 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_41,))
        value_43 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_40, value_42, True)
        local_t2p_l160_dba3228c45_43 = value_43
        value_45 = local_t2p_l159_6525af1b89_38
        value_46 = local_t2p_l160_dba3228c45_43
        value_47 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_45, value_46, True)
        local_t2p_l161_56399994a4_47 = value_47
        value_49 = local_t2p_l161_56399994a4_47
        value_50 = local_t2p_l159_6525af1b89_38
        value_51 = local_t2p_l160_dba3228c45_43
        value_52 = "\n"
        value_53 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_52,))
        value_54 = _Cell(value_53)
        value_55 = _Vector([value_54], 1)
        local_t2p_l162_8080691cd2_55 = _Cell(value_55)
        value_57 = local_t2p_l162_8080691cd2_55
        value_58 = value_57
        value_59 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_49, value_50, value_51, value_58, True)
        value_60 = value_59
        value_61 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_60, True)
        value_62 = ""
        value_63 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_62,))
        value_64 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_61, value_63, True)
        value_65 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_36, value_64, True)
        value_66 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_20, value_65, True)
        value_67 = _Cell(value_66)
        value_68 = _Vector([value_67], 1)
        local_t2p_l163_2b47db7f96_68 = _Cell(value_68)
        value_70 = local_t2p_l163_2b47db7f96_68
        value_71 = value_70
        value_72 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_3, value_71, True)
        value_73 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_2, value_72, True)
        value_74 = local_t2p_l156_cfe87aebb9_0
        def value_75():
            def invoke(argument0):
                return unit_4bfcc7e927f9.fn_packages_client_web_src_boot_client_ts_t_6c15538505(state, _Cell(argument0))
            def clone():
                return value_75()
            return _Function(unit_4bfcc7e927f9.fn_packages_client_web_src_boot_client_ts_t_6c15538505, invoke, clone, state._function_code(unit_4bfcc7e927f9.fn_packages_client_web_src_boot_client_ts_t_6c15538505), (state, ))
        value_76 = value_75()
        value_77 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_74, value_76, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_boot_client_ts_t_7d4226bbfd = False
def fn_packages_client_web_src_boot_client_ts_t_7d4226bbfd(state, local_t2p_l222_6f0d581dde_0, _by_value=False) -> None:
    "Generated function: fn_packages_client_web_src_boot_client_ts_t_7d4226bbfd"
    if not _by_value:
        local_t2p_l222_6f0d581dde_0 = local_t2p_l222_6f0d581dde_0._value if not local_t2p_l222_6f0d581dde_0._state else local_t2p_l222_6f0d581dde_0.get()
    global _linked_fn_packages_client_web_src_boot_client_ts_t_7d4226bbfd, unit_a28d0c353178, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_e5795a3a2abf
    if not _linked_fn_packages_client_web_src_boot_client_ts_t_7d4226bbfd:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from harness._translated.units.packages.client.web.src.boot_client_bc70d6baf0.functions import part_0 as unit_e5795a3a2abf
        _linked_fn_packages_client_web_src_boot_client_ts_t_7d4226bbfd = True
    try:
        value_2 = local_t2p_l222_6f0d581dde_0
        value_3 = local_t2p_l222_6f0d581dde_0
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_3, "failures_4483", True)
        value_5 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_4, "length", True)
        value_6 = 0.0
        value_7 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_6,))
        value_8 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_5, value_7, True)
        value_9 = value_8
        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_9,))
        value_11 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_2, value_10, True)
        value_12 = local_t2p_l222_6f0d581dde_0
        def value_13():
            def invoke(argument0):
                return unit_e5795a3a2abf.fn_packages_client_web_src_boot_client_ts_t_b537aeaf69(state, _Cell(argument0))
            def clone():
                return value_13()
            return _Function(unit_e5795a3a2abf.fn_packages_client_web_src_boot_client_ts_t_b537aeaf69, invoke, clone, state._function_code(unit_e5795a3a2abf.fn_packages_client_web_src_boot_client_ts_t_b537aeaf69), (state, ))
        value_14 = value_13()
        value_15 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_12, value_14, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_boot_client_ts_t_b93a80192c = False
def fn_packages_client_web_src_boot_client_ts_t_b93a80192c(state, local_t2p_l287_01dde00aec_0, _by_value=False) -> None:
    "Generated function: fn_packages_client_web_src_boot_client_ts_t_b93a80192c"
    if not _by_value:
        local_t2p_l287_01dde00aec_0 = local_t2p_l287_01dde00aec_0._value if not local_t2p_l287_01dde00aec_0._state else local_t2p_l287_01dde00aec_0.get()
    global _linked_fn_packages_client_web_src_boot_client_ts_t_b93a80192c, unit_5235196eaa86, unit_a28d0c353178, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn_packages_client_web_src_boot_client_ts_t_b93a80192c:
        from harness._translated.units.packages.client.web.src.boot_client_bc70d6baf0.functions import part_e as unit_5235196eaa86
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_packages_client_web_src_boot_client_ts_t_b93a80192c = True
    try:
        value_2 = local_t2p_l287_01dde00aec_0
        value_3 = local_t2p_l287_01dde00aec_0
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_3, "state_4938", True)
        value_5 = "failed"
        value_6 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_5,))
        value_7 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_4, value_6, True)
        value_8 = value_7
        value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_8,))
        value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_2, value_9, True)
        value_11 = local_t2p_l287_01dde00aec_0
        def value_12():
            def invoke(argument0):
                return unit_5235196eaa86.fn_packages_client_web_src_boot_client_ts_t_7fd95ef324(state, _Cell(argument0))
            def clone():
                return value_12()
            return _Function(unit_5235196eaa86.fn_packages_client_web_src_boot_client_ts_t_7fd95ef324, invoke, clone, state._function_code(unit_5235196eaa86.fn_packages_client_web_src_boot_client_ts_t_7fd95ef324), (state, ))
        value_13 = value_12()
        value_14 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_11, value_13, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_boot_client_ts_t_fbe6000940 = False
def fn_packages_client_web_src_boot_client_ts_t_fbe6000940(state, local_t2p_l312_ab6f8b126c_0, _by_value=False) -> None:
    "Generated function: fn_packages_client_web_src_boot_client_ts_t_fbe6000940"
    if not _by_value:
        local_t2p_l312_ab6f8b126c_0 = local_t2p_l312_ab6f8b126c_0._value if not local_t2p_l312_ab6f8b126c_0._state else local_t2p_l312_ab6f8b126c_0.get()
    global _linked_fn_packages_client_web_src_boot_client_ts_t_fbe6000940, unit_a28d0c353178, unit_a3f5c78ce292, unit_e1a6172a35cc
    if not _linked_fn_packages_client_web_src_boot_client_ts_t_fbe6000940:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from harness._translated.units.packages.client.web.src.boot_client_bc70d6baf0.functions import part_7 as unit_e1a6172a35cc
        _linked_fn_packages_client_web_src_boot_client_ts_t_fbe6000940 = True
    try:
        value_2 = local_t2p_l312_ab6f8b126c_0
        value_3 = local_t2p_l312_ab6f8b126c_0
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_3, "entry_4546", True)
        value_5 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_4, "options", True)
        value_6 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_5, "name", True)
        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_2, value_6, True)
        value_8 = local_t2p_l312_ab6f8b126c_0
        def value_9():
            def invoke(argument0):
                return unit_e1a6172a35cc.fn_packages_client_web_src_boot_client_ts_t_d99a62d205(state, _Cell(argument0))
            def clone():
                return value_9()
            return _Function(unit_e1a6172a35cc.fn_packages_client_web_src_boot_client_ts_t_d99a62d205, invoke, clone, state._function_code(unit_e1a6172a35cc.fn_packages_client_web_src_boot_client_ts_t_d99a62d205), (state, ))
        value_10 = value_9()
        value_11 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_8, value_10, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_boot_client_ts_t_a5d5ee7631 = False
def fn_packages_client_web_src_boot_client_ts_t_a5d5ee7631(state, local_t2p_l318_9016ab678c_0, _by_value=False) -> None:
    "Generated function: fn_packages_client_web_src_boot_client_ts_t_a5d5ee7631"
    if not _by_value:
        local_t2p_l318_9016ab678c_0 = local_t2p_l318_9016ab678c_0._value if not local_t2p_l318_9016ab678c_0._state else local_t2p_l318_9016ab678c_0.get()
    global _linked_fn_packages_client_web_src_boot_client_ts_t_a5d5ee7631, unit_51fda80c043a, unit_7b3fe7ddb961, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_e5795a3a2abf
    if not _linked_fn_packages_client_web_src_boot_client_ts_t_a5d5ee7631:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from harness._translated.units.packages.client.web.src.boot_client_bc70d6baf0.functions import part_0 as unit_e5795a3a2abf
        _linked_fn_packages_client_web_src_boot_client_ts_t_a5d5ee7631 = True
    try:
        value_2 = local_t2p_l318_9016ab678c_0
        value_3 = local_t2p_l318_9016ab678c_0
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_3, "ctx_4314", True)
        value_5 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_4, "loader", True)
        local_t2p_l319_55f9447d0a_5 = value_5
        value_7 = local_t2p_l319_55f9447d0a_5
        value_8 = "entries"
        value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_8,))
        value_10 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_7, value_9, True)
        local_t2p_l320_011cf9de93_10 = value_10
        value_12 = local_t2p_l319_55f9447d0a_5
        value_13 = local_t2p_l320_011cf9de93_10
        value_14 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_12, value_13, True)
        local_t2p_l321_fbd27d887b_14 = value_14
        value_16 = local_t2p_l321_fbd27d887b_14
        value_17 = local_t2p_l319_55f9447d0a_5
        value_18 = local_t2p_l320_011cf9de93_10
        value_19 = _Vector([], 0)
        local_t2p_l322_de35ee4485_19 = _Cell(value_19)
        value_21 = local_t2p_l322_de35ee4485_19
        value_22 = value_21
        value_23 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_16, value_17, value_18, value_22, True)
        value_24 = value_23
        value_25 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_2, value_24, True)
        value_26 = local_t2p_l318_9016ab678c_0
        def value_27():
            def invoke(argument0):
                return unit_e5795a3a2abf.fn_packages_client_web_src_boot_client_ts_t_a8c8432b4d(state, _Cell(argument0))
            def clone():
                return value_27()
            return _Function(unit_e5795a3a2abf.fn_packages_client_web_src_boot_client_ts_t_a8c8432b4d, invoke, clone, state._function_code(unit_e5795a3a2abf.fn_packages_client_web_src_boot_client_ts_t_a8c8432b4d), (state, ))
        value_28 = value_27()
        value_29 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_26, value_28, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_boot_client_ts_t_dbc3e0defd = False
def fn_packages_client_web_src_boot_client_ts_t_dbc3e0defd(state, local_t2p_l325_70cef00322_0, _by_value=False) -> None:
    "Generated function: fn_packages_client_web_src_boot_client_ts_t_dbc3e0defd"
    if not _by_value:
        local_t2p_l325_70cef00322_0 = local_t2p_l325_70cef00322_0._value if not local_t2p_l325_70cef00322_0._state else local_t2p_l325_70cef00322_0.get()
    global _linked_fn_packages_client_web_src_boot_client_ts_t_dbc3e0defd, unit_51fda80c043a, unit_a28d0c353178, unit_f14490d39ac4
    if not _linked_fn_packages_client_web_src_boot_client_ts_t_dbc3e0defd:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.packages.client.web.src.boot_client_bc70d6baf0.functions import part_8 as unit_f14490d39ac4
        _linked_fn_packages_client_web_src_boot_client_ts_t_dbc3e0defd = True
    try:
        value_2 = local_t2p_l325_70cef00322_0
        value_3 = _Vector([], 0)
        local_t2p_l326_c078a6d1d4_3 = _Cell(value_3)
        value_5 = local_t2p_l326_c078a6d1d4_3
        value_6 = value_5
        value_7 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_6, True)
        value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_2, value_7, True)
        value_9 = local_t2p_l325_70cef00322_0
        def value_10():
            def invoke(argument0):
                return unit_f14490d39ac4.fn_packages_client_web_src_boot_client_ts_t_b0c2a22c80(state, _Cell(argument0))
            def clone():
                return value_10()
            return _Function(unit_f14490d39ac4.fn_packages_client_web_src_boot_client_ts_t_b0c2a22c80, invoke, clone, state._function_code(unit_f14490d39ac4.fn_packages_client_web_src_boot_client_ts_t_b0c2a22c80), (state, ))
        value_11 = value_10()
        value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_9, value_11, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_boot_client_ts_t_42fc5fcab2 = False
def fn_packages_client_web_src_boot_client_ts_t_42fc5fcab2(state, local_t2p_l337_e2a8cb9c5b_0, local_t2p_l338_73e917c1d2_1, local_t2p_l339_697156627f_2, local_t2p_l340_8671252379_3, _by_value=False):
    "Generated function: fn_packages_client_web_src_boot_client_ts_t_42fc5fcab2"
    if not _by_value:
        local_t2p_l337_e2a8cb9c5b_0 = local_t2p_l337_e2a8cb9c5b_0._value if not local_t2p_l337_e2a8cb9c5b_0._state else local_t2p_l337_e2a8cb9c5b_0.get()
        local_t2p_l338_73e917c1d2_1 = local_t2p_l338_73e917c1d2_1._value if not local_t2p_l338_73e917c1d2_1._state else local_t2p_l338_73e917c1d2_1.get()
        local_t2p_l340_8671252379_3 = local_t2p_l340_8671252379_3._value if not local_t2p_l340_8671252379_3._state else local_t2p_l340_8671252379_3.get()
    global _linked_fn_packages_client_web_src_boot_client_ts_t_42fc5fcab2, unit_51fda80c043a, unit_f31d911e58cc
    if not _linked_fn_packages_client_web_src_boot_client_ts_t_42fc5fcab2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.packages.client.web.src.boot_client_bc70d6baf0.functions import part_d as unit_f31d911e58cc
        _linked_fn_packages_client_web_src_boot_client_ts_t_42fc5fcab2 = True
    try:
        value_5 = local_t2p_l340_8671252379_3
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l337_e2a8cb9c5b_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l338_73e917c1d2_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l340_8671252379_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = unit_f31d911e58cc.fn_packages_client_web_src_boot_client_ts_t_ac32463031(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_boot_client_ts_t_25047411db = False
def fn_packages_client_web_src_boot_client_ts_t_25047411db(state, local_t2p_l353_e7ab0aad91_0, _by_value=False) -> None:
    "Generated function: fn_packages_client_web_src_boot_client_ts_t_25047411db"
    if not _by_value:
        local_t2p_l353_e7ab0aad91_0 = local_t2p_l353_e7ab0aad91_0._value if not local_t2p_l353_e7ab0aad91_0._state else local_t2p_l353_e7ab0aad91_0.get()
    global _linked_fn_packages_client_web_src_boot_client_ts_t_25047411db, unit_71f191ac0b89, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_packages_client_web_src_boot_client_ts_t_25047411db:
        from harness._translated.units.packages.client.web.src.boot_client_bc70d6baf0.functions import part_1 as unit_71f191ac0b89
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_packages_client_web_src_boot_client_ts_t_25047411db = True
    try:
        value_2 = local_t2p_l353_e7ab0aad91_0
        value_3 = "failed: "
        value_4 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_3,))
        value_5 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "String", True, True)
        value_6 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_7 = local_t2p_l353_e7ab0aad91_0
        value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_7, "error_6523", True)
        value_9 = _Cell(value_8)
        value_10 = _Vector([value_9], 1)
        local_t2p_l354_3cc7795cc5_10 = _Cell(value_10)
        value_12 = local_t2p_l354_3cc7795cc5_10
        value_13 = value_12
        value_14 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_5, value_6, value_13, "String", True, True)
        value_15 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_14, True)
        value_16 = ""
        value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_16,))
        value_18 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_15, value_17, True)
        value_19 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_4, value_18, True)
        value_20 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_2, value_19, True)
        value_21 = local_t2p_l353_e7ab0aad91_0
        def value_22():
            def invoke(argument0):
                return unit_71f191ac0b89.fn_packages_client_web_src_boot_client_ts_t_f00a4b2750(state, _Cell(argument0))
            def clone():
                return value_22()
            return _Function(unit_71f191ac0b89.fn_packages_client_web_src_boot_client_ts_t_f00a4b2750, invoke, clone, state._function_code(unit_71f191ac0b89.fn_packages_client_web_src_boot_client_ts_t_f00a4b2750), (state, ))
        value_23 = value_22()
        value_24 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_21, value_23, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_boot_client_ts_t_9849b2fa99 = False
def fn_packages_client_web_src_boot_client_ts_t_9849b2fa99(state, local_t2p_l356_bd67c8ae33_0, _by_value=False) -> None:
    "Generated function: fn_packages_client_web_src_boot_client_ts_t_9849b2fa99"
    if not _by_value:
        local_t2p_l356_bd67c8ae33_0 = local_t2p_l356_bd67c8ae33_0._value if not local_t2p_l356_bd67c8ae33_0._state else local_t2p_l356_bd67c8ae33_0.get()
    global _linked_fn_packages_client_web_src_boot_client_ts_t_9849b2fa99, unit_a28d0c353178, unit_e1a6172a35cc
    if not _linked_fn_packages_client_web_src_boot_client_ts_t_9849b2fa99:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.packages.client.web.src.boot_client_bc70d6baf0.functions import part_7 as unit_e1a6172a35cc
        _linked_fn_packages_client_web_src_boot_client_ts_t_9849b2fa99 = True
    try:
        value_2 = local_t2p_l356_bd67c8ae33_0
        value_3 = local_t2p_l356_bd67c8ae33_0
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_3, True)
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_2, "error_6523", value_4, True)
        value_6 = local_t2p_l356_bd67c8ae33_0
        def value_7():
            def invoke(argument0):
                return unit_e1a6172a35cc.fn_packages_client_web_src_boot_client_ts_t_8db9c8dd0a(state, _Cell(argument0))
            def clone():
                return value_7()
            return _Function(unit_e1a6172a35cc.fn_packages_client_web_src_boot_client_ts_t_8db9c8dd0a, invoke, clone, state._function_code(unit_e1a6172a35cc.fn_packages_client_web_src_boot_client_ts_t_8db9c8dd0a), (state, ))
        value_8 = value_7()
        value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_6, value_8, True)
        return None
    except _Return as returned:
        return returned.value
