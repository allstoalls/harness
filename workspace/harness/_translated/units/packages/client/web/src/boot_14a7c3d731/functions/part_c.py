# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_packages_client_web_src_boot_ts_t2p_modu_784578a68c = False
def fn_packages_client_web_src_boot_ts_t2p_modu_784578a68c(state):
    "Generated function: fn_packages_client_web_src_boot_ts_t2p_modu_784578a68c"
    global _linked_fn_packages_client_web_src_boot_ts_t2p_modu_784578a68c, unit_b302c8ce0eaa
    if not _linked_fn_packages_client_web_src_boot_ts_t2p_modu_784578a68c:
        from harness._translated.units.packages.client.web.src import boot_client_bc70d6baf0 as unit_b302c8ce0eaa
        _linked_fn_packages_client_web_src_boot_ts_t2p_modu_784578a68c = True
    _leaf_result = None
    value_1 = state.global_packages_client_web_src_boot_client_ts_t_32a2918cad
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn_packages_client_web_src_boot_ts_t2p_asyn_541f89e958 = False
def fn_packages_client_web_src_boot_ts_t2p_asyn_541f89e958(state, local_t2p_l8_73d7c64049_0, local_t2p_l9_48b1474cb7_1, _by_value=False) -> None:
    "Generated function: fn_packages_client_web_src_boot_ts_t2p_asyn_541f89e958"
    if not _by_value:
        local_t2p_l9_48b1474cb7_1 = local_t2p_l9_48b1474cb7_1._value if not local_t2p_l9_48b1474cb7_1._state else local_t2p_l9_48b1474cb7_1.get()
    global _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_541f89e958, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_541f89e958:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_541f89e958 = True
    try:
        value_3 = local_t2p_l9_48b1474cb7_1
        value_4 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReturn_13797____5118ba0995(state, value_3, value_4, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_boot_ts_t2p_asyn_b8d7d70265 = False
def fn_packages_client_web_src_boot_ts_t2p_asyn_b8d7d70265(state, local_t2p_l136_ae846fa7aa_0, local_t2p_l137_81d478ef98_1, _by_value=False) -> None:
    "Generated function: fn_packages_client_web_src_boot_ts_t2p_asyn_b8d7d70265"
    if not _by_value:
        local_t2p_l136_ae846fa7aa_0 = local_t2p_l136_ae846fa7aa_0._value if not local_t2p_l136_ae846fa7aa_0._state else local_t2p_l136_ae846fa7aa_0.get()
        local_t2p_l137_81d478ef98_1 = local_t2p_l137_81d478ef98_1._value if not local_t2p_l137_81d478ef98_1._state else local_t2p_l137_81d478ef98_1.get()
    global _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_b8d7d70265, unit_4dbcdaf8949f, unit_a28d0c353178
    if not _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_b8d7d70265:
        from harness._translated.units.packages.client.web.src.boot_14a7c3d731.functions import part_a as unit_4dbcdaf8949f
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_b8d7d70265 = True
    try:
        value_3 = local_t2p_l137_81d478ef98_1
        value_4 = local_t2p_l136_ae846fa7aa_0
        value_5 = _Cell(value_4)
        def value_6(capture0):
            def invoke(argument1):
                return unit_4dbcdaf8949f.fn_packages_client_web_src_boot_ts_t2p_asyn_43d55e42e3(state, capture0, _Cell(argument1))
            def clone():
                value_7 = capture0._value if not capture0._state else capture0.get()
                value_8 = _Cell(value_7)
                return value_6(value_8)
            return _Function(unit_4dbcdaf8949f.fn_packages_client_web_src_boot_ts_t2p_asyn_43d55e42e3, invoke, clone, state._function_code(unit_4dbcdaf8949f.fn_packages_client_web_src_boot_ts_t2p_asyn_43d55e42e3), (state, capture0,))
        value_9 = value_6(value_5)
        value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_3, value_9, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_boot_ts_t2p_asyn_0efef1d3a1 = False
def fn_packages_client_web_src_boot_ts_t2p_asyn_0efef1d3a1(state, local_t2p_l142_7614050236_0, local_t2p_l143_6d81c35155_1, _by_value=False) -> None:
    "Generated function: fn_packages_client_web_src_boot_ts_t2p_asyn_0efef1d3a1"
    if not _by_value:
        local_t2p_l142_7614050236_0 = local_t2p_l142_7614050236_0._value if not local_t2p_l142_7614050236_0._state else local_t2p_l142_7614050236_0.get()
        local_t2p_l143_6d81c35155_1 = local_t2p_l143_6d81c35155_1._value if not local_t2p_l143_6d81c35155_1._state else local_t2p_l143_6d81c35155_1.get()
    global _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_0efef1d3a1, unit_a28d0c353178, unit_b90ca878708d
    if not _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_0efef1d3a1:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.packages.client.web.src.boot_14a7c3d731.functions import part_f as unit_b90ca878708d
        _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_0efef1d3a1 = True
    try:
        value_3 = local_t2p_l143_6d81c35155_1
        value_4 = local_t2p_l143_6d81c35155_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_4, True)
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_3, "moduleLoader_2797", value_5, True)
        value_7 = local_t2p_l143_6d81c35155_1
        value_8 = local_t2p_l142_7614050236_0
        value_9 = _Cell(value_8)
        def value_10(capture0):
            def invoke(argument1):
                return unit_b90ca878708d.fn_packages_client_web_src_boot_ts_t2p_asyn_4a4c7325b5(state, capture0, _Cell(argument1))
            def clone():
                value_11 = capture0._value if not capture0._state else capture0.get()
                value_12 = _Cell(value_11)
                return value_10(value_12)
            return _Function(unit_b90ca878708d.fn_packages_client_web_src_boot_ts_t2p_asyn_4a4c7325b5, invoke, clone, state._function_code(unit_b90ca878708d.fn_packages_client_web_src_boot_ts_t2p_asyn_4a4c7325b5), (state, capture0,))
        value_13 = value_10(value_9)
        value_14 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_7, value_13, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_boot_ts_t2p_asyn_a0952196c4 = False
def fn_packages_client_web_src_boot_ts_t2p_asyn_a0952196c4(state, local_t2p_l146_e0c98ecf34_0, local_t2p_l147_f90dc91665_1, _by_value=False) -> None:
    "Generated function: fn_packages_client_web_src_boot_ts_t2p_asyn_a0952196c4"
    if not _by_value:
        local_t2p_l146_e0c98ecf34_0 = local_t2p_l146_e0c98ecf34_0._value if not local_t2p_l146_e0c98ecf34_0._state else local_t2p_l146_e0c98ecf34_0.get()
        local_t2p_l147_f90dc91665_1 = local_t2p_l147_f90dc91665_1._value if not local_t2p_l147_f90dc91665_1._state else local_t2p_l147_f90dc91665_1.get()
    global _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_a0952196c4, unit_a28d0c353178, unit_b90ca878708d
    if not _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_a0952196c4:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.packages.client.web.src.boot_14a7c3d731.functions import part_f as unit_b90ca878708d
        _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_a0952196c4 = True
    try:
        value_3 = local_t2p_l147_f90dc91665_1
        value_4 = local_t2p_l147_f90dc91665_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_4, True)
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_3, "win_2755", value_5, True)
        value_7 = local_t2p_l147_f90dc91665_1
        value_8 = local_t2p_l146_e0c98ecf34_0
        value_9 = _Cell(value_8)
        def value_10(capture0):
            def invoke(argument1):
                return unit_b90ca878708d.fn_packages_client_web_src_boot_ts_t2p_asyn_27d8fbfb7a(state, capture0, _Cell(argument1))
            def clone():
                value_11 = capture0._value if not capture0._state else capture0.get()
                value_12 = _Cell(value_11)
                return value_10(value_12)
            return _Function(unit_b90ca878708d.fn_packages_client_web_src_boot_ts_t2p_asyn_27d8fbfb7a, invoke, clone, state._function_code(unit_b90ca878708d.fn_packages_client_web_src_boot_ts_t2p_asyn_27d8fbfb7a), (state, capture0,))
        value_13 = value_10(value_9)
        value_14 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_7, value_13, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_boot_ts_t2p_asyn_5c3a7f884c = False
def fn_packages_client_web_src_boot_ts_t2p_asyn_5c3a7f884c(state, local_t2p_l290_3751000242_0, local_t2p_l291_5809a249c8_1, _by_value=False) -> None:
    "Generated function: fn_packages_client_web_src_boot_ts_t2p_asyn_5c3a7f884c"
    if not _by_value:
        local_t2p_l290_3751000242_0 = local_t2p_l290_3751000242_0._value if not local_t2p_l290_3751000242_0._state else local_t2p_l290_3751000242_0.get()
        local_t2p_l291_5809a249c8_1 = local_t2p_l291_5809a249c8_1._value if not local_t2p_l291_5809a249c8_1._state else local_t2p_l291_5809a249c8_1.get()
    global _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_5c3a7f884c, unit_4312bb1193ed, unit_51fda80c043a, unit_7b3fe7ddb961, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_f5c43983ab44, unit_ff604e797b52
    if not _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_5c3a7f884c:
        from harness._translated.units.packages.client.web.src.boot_14a7c3d731.functions import part_9 as unit_4312bb1193ed
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from harness._translated.units.packages.client.web.src.boot_14a7c3d731.functions import part_d as unit_f5c43983ab44
        from harness._translated.units.packages.client.web.src.boot_14a7c3d731.functions import part_7 as unit_ff604e797b52
        _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_5c3a7f884c = True
    try:
        value_3 = local_t2p_l291_5809a249c8_1
        value_4 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Promise", True, True)
        local_t2p_l292_88a9b18506_4 = value_4
        value_6 = local_t2p_l292_88a9b18506_4
        value_7 = "all"
        value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_7,))
        value_9 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_6, value_8, True)
        local_t2p_l293_f687b2b006_9 = value_9
        value_11 = local_t2p_l292_88a9b18506_4
        value_12 = local_t2p_l293_f687b2b006_9
        value_13 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_11, value_12, True)
        local_t2p_l294_45012bf809_13 = value_13
        value_15 = local_t2p_l294_45012bf809_13
        value_16 = local_t2p_l292_88a9b18506_4
        value_17 = local_t2p_l293_f687b2b006_9
        value_18 = local_t2p_l291_5809a249c8_1
        value_19 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_18, True)
        value_20 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_19, "manifest", True)
        value_21 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_20, "plugins", True)
        local_t2p_l295_2000fa4f39_21 = value_21
        value_23 = local_t2p_l295_2000fa4f39_21
        value_24 = "filter"
        value_25 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_24,))
        value_26 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_23, value_25, True)
        local_t2p_l296_e9b6d1fa5b_26 = value_26
        value_28 = local_t2p_l295_2000fa4f39_21
        value_29 = local_t2p_l296_e9b6d1fa5b_26
        value_30 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_28, value_29, True)
        local_t2p_l297_2848b409cc_30 = value_30
        value_32 = local_t2p_l297_2848b409cc_30
        value_33 = local_t2p_l295_2000fa4f39_21
        value_34 = local_t2p_l296_e9b6d1fa5b_26
        value_35 = local_t2p_l290_3751000242_0
        value_36 = _Cell(value_35)
        def value_37(capture0):
            def invoke(argument1, argument2, argument3, argument4):
                return unit_4312bb1193ed.fn_packages_client_web_src_boot_ts_t2p_call_9680df8c91(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
            def clone():
                value_38 = capture0._value if not capture0._state else capture0.get()
                value_39 = _Cell(value_38)
                return value_37(value_39)
            return _Function(unit_4312bb1193ed.fn_packages_client_web_src_boot_ts_t2p_call_9680df8c91, invoke, clone, state._function_code(unit_4312bb1193ed.fn_packages_client_web_src_boot_ts_t2p_call_9680df8c91), (state, capture0,))
        value_40 = value_37(value_36)
        value_41 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 1.0, "", False, True, value_40, True)
        value_42 = _Cell(value_41)
        value_43 = _Vector([value_42], 1)
        local_t2p_l298_485020c907_43 = _Cell(value_43)
        value_45 = local_t2p_l298_485020c907_43
        value_46 = value_45
        value_47 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_32, value_33, value_34, value_46, True)
        value_48 = value_47
        local_t2p_l299_75376850f1_48 = value_48
        value_50 = local_t2p_l299_75376850f1_48
        value_51 = "map"
        value_52 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_51,))
        value_53 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_50, value_52, True)
        local_t2p_l300_5837fcac6d_53 = value_53
        value_55 = local_t2p_l299_75376850f1_48
        value_56 = local_t2p_l300_5837fcac6d_53
        value_57 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_55, value_56, True)
        local_t2p_l301_ffbfeb1fe0_57 = value_57
        value_59 = local_t2p_l301_ffbfeb1fe0_57
        value_60 = local_t2p_l299_75376850f1_48
        value_61 = local_t2p_l300_5837fcac6d_53
        value_62 = local_t2p_l290_3751000242_0
        value_63 = _Cell(value_62)
        value_64 = local_t2p_l291_5809a249c8_1
        value_65 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncCell_4869____fdabf40607(state, value_64, "modules_5632", True)
        value_66 = _Cell(value_65)
        def value_67(capture0, capture1):
            def invoke(argument2, argument3, argument4, argument5):
                return unit_ff604e797b52.fn_packages_client_web_src_boot_ts_t2p_call_447b331ed1(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
            def clone():
                value_68 = capture0._value if not capture0._state else capture0.get()
                value_69 = _Cell(value_68)
                value_70 = capture1._value if not capture1._state else capture1.get()
                value_71 = _Cell(value_70)
                return value_67(value_69, value_71)
            return _Function(unit_ff604e797b52.fn_packages_client_web_src_boot_ts_t2p_call_447b331ed1, invoke, clone, state._function_code(unit_ff604e797b52.fn_packages_client_web_src_boot_ts_t2p_call_447b331ed1), (state, capture0, capture1,))
        value_72 = value_67(value_63, value_66)
        value_73 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 1.0, "", False, True, value_72, True)
        value_74 = _Cell(value_73)
        value_75 = _Vector([value_74], 1)
        local_t2p_l302_10e8864d93_75 = _Cell(value_75)
        value_77 = local_t2p_l302_10e8864d93_75
        value_78 = value_77
        value_79 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_59, value_60, value_61, value_78, True)
        value_80 = value_79
        value_81 = _Cell(value_80)
        value_82 = _Vector([value_81], 1)
        local_t2p_l303_3e82642130_82 = _Cell(value_82)
        value_84 = local_t2p_l303_3e82642130_82
        value_85 = value_84
        value_86 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_15, value_16, value_17, value_85, True)
        value_87 = value_86
        value_88 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_3, value_87, True)
        value_89 = local_t2p_l291_5809a249c8_1
        value_90 = local_t2p_l290_3751000242_0
        value_91 = _Cell(value_90)
        def value_92(capture0):
            def invoke(argument1):
                return unit_f5c43983ab44.fn_packages_client_web_src_boot_ts_t2p_asyn_6ea06b70ac(state, capture0, _Cell(argument1))
            def clone():
                value_93 = capture0._value if not capture0._state else capture0.get()
                value_94 = _Cell(value_93)
                return value_92(value_94)
            return _Function(unit_f5c43983ab44.fn_packages_client_web_src_boot_ts_t2p_asyn_6ea06b70ac, invoke, clone, state._function_code(unit_f5c43983ab44.fn_packages_client_web_src_boot_ts_t2p_asyn_6ea06b70ac), (state, capture0,))
        value_95 = value_92(value_91)
        value_96 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_89, value_95, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_boot_ts_t2p_expo_1672d4f6b4 = False
def fn_packages_client_web_src_boot_ts_t2p_expo_1672d4f6b4(state):
    "Generated function: fn_packages_client_web_src_boot_ts_t2p_expo_1672d4f6b4"
    global _linked_fn_packages_client_web_src_boot_ts_t2p_expo_1672d4f6b4, unit_d92e9b45c96d
    if not _linked_fn_packages_client_web_src_boot_ts_t2p_expo_1672d4f6b4:
        from harness._translated.units.packages.client.web.src import boot_14a7c3d731 as unit_d92e9b45c96d
        _linked_fn_packages_client_web_src_boot_ts_t2p_expo_1672d4f6b4 = True
    _leaf_result = None
    value_1 = state.global_packages_client_web_src_boot_ts_AppWebEn_b559bfdf3b
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result
