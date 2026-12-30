# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_packages_client_web_src_boot_ts_t2p_asyn_7faa351037 = False
def fn_packages_client_web_src_boot_ts_t2p_asyn_7faa351037(state, local_t2p_l10_bfb1783f2d_0, local_t2p_l11_3de17e38ad_1, _by_value=False) -> None:
    "Generated function: fn_packages_client_web_src_boot_ts_t2p_asyn_7faa351037"
    if not _by_value:
        local_t2p_l10_bfb1783f2d_0 = local_t2p_l10_bfb1783f2d_0._value if not local_t2p_l10_bfb1783f2d_0._state else local_t2p_l10_bfb1783f2d_0.get()
        local_t2p_l11_3de17e38ad_1 = local_t2p_l11_3de17e38ad_1._value if not local_t2p_l11_3de17e38ad_1._state else local_t2p_l11_3de17e38ad_1.get()
    global _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_7faa351037, unit_a28d0c353178, unit_fd3dd3c1d566
    if not _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_7faa351037:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.packages.client.web.src.boot_14a7c3d731.functions import part_c as unit_fd3dd3c1d566
        _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_7faa351037 = True
    try:
        value_3 = local_t2p_l11_3de17e38ad_1
        value_4 = local_t2p_l10_bfb1783f2d_0
        value_5 = _Cell(value_4)
        def value_6(capture0):
            def invoke(argument1):
                return unit_fd3dd3c1d566.fn_packages_client_web_src_boot_ts_t2p_asyn_541f89e958(state, capture0, _Cell(argument1))
            def clone():
                value_7 = capture0._value if not capture0._state else capture0.get()
                value_8 = _Cell(value_7)
                return value_6(value_8)
            return _Function(unit_fd3dd3c1d566.fn_packages_client_web_src_boot_ts_t2p_asyn_541f89e958, invoke, clone, state._function_code(unit_fd3dd3c1d566.fn_packages_client_web_src_boot_ts_t2p_asyn_541f89e958), (state, capture0,))
        value_9 = value_6(value_5)
        value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncLeave_14039____2c311d4235(state, value_3, value_9, 0.0, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_boot_ts_t2p_asyn_f131f4dc12 = False
def fn_packages_client_web_src_boot_ts_t2p_asyn_f131f4dc12(state, local_t2p_l24_80c640f929_0, local_t2p_l25_e68f9c066f_1, _by_value=False) -> None:
    "Generated function: fn_packages_client_web_src_boot_ts_t2p_asyn_f131f4dc12"
    if not _by_value:
        local_t2p_l24_80c640f929_0 = local_t2p_l24_80c640f929_0._value if not local_t2p_l24_80c640f929_0._state else local_t2p_l24_80c640f929_0.get()
        local_t2p_l25_e68f9c066f_1 = local_t2p_l25_e68f9c066f_1._value if not local_t2p_l25_e68f9c066f_1._state else local_t2p_l25_e68f9c066f_1.get()
    global _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_f131f4dc12, unit_9cf40e83cb9a, unit_a28d0c353178, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_f5c43983ab44
    if not _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_f131f4dc12:
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from harness._translated.units.packages.client.web.src.boot_14a7c3d731.functions import part_d as unit_f5c43983ab44
        _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_f131f4dc12 = True
    try:
        value_3 = local_t2p_l25_e68f9c066f_1
        value_4 = local_t2p_l25_e68f9c066f_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_4, "onFailure_2099", True)
        value_6 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "undefined", True, True)
        value_7 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_5, value_6, True)
        value_8 = not (value_7)
        value_9 = value_8
        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_9,))
        value_11 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_3, value_10, True)
        value_12 = local_t2p_l25_e68f9c066f_1
        value_13 = local_t2p_l24_80c640f929_0
        value_14 = _Cell(value_13)
        def value_15(capture0):
            def invoke(argument1):
                return unit_f5c43983ab44.fn_packages_client_web_src_boot_ts_t2p_asyn_d22d8721c9(state, capture0, _Cell(argument1))
            def clone():
                value_16 = capture0._value if not capture0._state else capture0.get()
                value_17 = _Cell(value_16)
                return value_15(value_17)
            return _Function(unit_f5c43983ab44.fn_packages_client_web_src_boot_ts_t2p_asyn_d22d8721c9, invoke, clone, state._function_code(unit_f5c43983ab44.fn_packages_client_web_src_boot_ts_t2p_asyn_d22d8721c9), (state, capture0,))
        value_18 = value_15(value_14)
        value_19 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_12, value_18, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_boot_ts_t2p_asyn_4e046048f7 = False
def fn_packages_client_web_src_boot_ts_t2p_asyn_4e046048f7(state, local_t2p_l26_3953cfda15_0, local_t2p_l27_bbe1d21ecf_1, _by_value=False) -> None:
    "Generated function: fn_packages_client_web_src_boot_ts_t2p_asyn_4e046048f7"
    if not _by_value:
        local_t2p_l26_3953cfda15_0 = local_t2p_l26_3953cfda15_0._value if not local_t2p_l26_3953cfda15_0._state else local_t2p_l26_3953cfda15_0.get()
        local_t2p_l27_bbe1d21ecf_1 = local_t2p_l27_bbe1d21ecf_1._value if not local_t2p_l27_bbe1d21ecf_1._state else local_t2p_l27_bbe1d21ecf_1.get()
    global _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_4e046048f7, unit_51fda80c043a, unit_7b3fe7ddb961, unit_9cf40e83cb9a, unit_a28d0c353178, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_4e046048f7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_4e046048f7 = True
    try:
        value_3 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "console", True, True)
        local_t2p_l28_fa5f01525c_3 = value_3
        value_5 = local_t2p_l28_fa5f01525c_3
        value_6 = "error"
        value_7 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_6,))
        value_8 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_5, value_7, True)
        local_t2p_l29_4c5d1997b2_8 = value_8
        value_10 = local_t2p_l28_fa5f01525c_3
        value_11 = local_t2p_l29_4c5d1997b2_8
        value_12 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_10, value_11, True)
        local_t2p_l30_f4b3324412_12 = value_12
        value_14 = local_t2p_l30_f4b3324412_12
        value_15 = local_t2p_l28_fa5f01525c_3
        value_16 = local_t2p_l29_4c5d1997b2_8
        value_17 = local_t2p_l27_bbe1d21ecf_1
        value_18 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_17, "reason_4884", True)
        value_19 = _Cell(value_18)
        value_20 = _Vector([value_19], 1)
        local_t2p_l31_c45a39a612_20 = _Cell(value_20)
        value_22 = local_t2p_l31_c45a39a612_20
        value_23 = value_22
        value_24 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_14, value_15, value_16, value_23, True)
        value_25 = value_24
        value_26 = local_t2p_l27_bbe1d21ecf_1
        value_27 = local_t2p_l26_3953cfda15_0
        value_28 = _Cell(value_27)
        def value_29(capture0):
            def invoke(argument1):
                return fn_packages_client_web_src_boot_ts_t2p_asyn_f131f4dc12(state, capture0, _Cell(argument1))
            def clone():
                value_30 = capture0._value if not capture0._state else capture0.get()
                value_31 = _Cell(value_30)
                return value_29(value_31)
            return _Function(fn_packages_client_web_src_boot_ts_t2p_asyn_f131f4dc12, invoke, clone, state._function_code(fn_packages_client_web_src_boot_ts_t2p_asyn_f131f4dc12), (state, capture0,))
        value_32 = value_29(value_28)
        value_33 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_26, value_32, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_boot_ts_t2p_asyn_667d9919f3 = False
def fn_packages_client_web_src_boot_ts_t2p_asyn_667d9919f3(state, local_t2p_l43_afdf41e8b9_0, local_t2p_l44_98e87f3811_1, _by_value=False) -> None:
    "Generated function: fn_packages_client_web_src_boot_ts_t2p_asyn_667d9919f3"
    if not _by_value:
        local_t2p_l43_afdf41e8b9_0 = local_t2p_l43_afdf41e8b9_0._value if not local_t2p_l43_afdf41e8b9_0._state else local_t2p_l43_afdf41e8b9_0.get()
        local_t2p_l44_98e87f3811_1 = local_t2p_l44_98e87f3811_1._value if not local_t2p_l44_98e87f3811_1._state else local_t2p_l44_98e87f3811_1.get()
    global _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_667d9919f3, unit_232313f05355, unit_4d89f1d7a209, unit_5f1acd6a945c, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_cddec741b7ca, unit_d79bc5f7d0bd, unit_f7c13dabac4e
    if not _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_667d9919f3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from harness._translated.units.packages.client.web.src.boot_14a7c3d731.functions import part_e as unit_cddec741b7ca
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from harness._translated.units.packages.client.web.src.window_drag import recall_cc8d3fc9ae as unit_f7c13dabac4e
        _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_667d9919f3 = True
    try:
        value_3 = local_t2p_l44_98e87f3811_1
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_3, True)
        local_t2p_l45_43479e4ff3_4 = value_4
        value_6 = "stopDragRecall"
        value_7 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_6,))
        local_t2p_l46_1d7e83e9bb_7 = value_7
        value_9 = state.global_packages_client_web_src_window_drag_reca_e7ab97e7f0
        value_9 = value_9._value if not value_9._state else value_9.get()
        value_10 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_9, "installWindowDragRecall", "installWindowDragRecall", True)
        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_12 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l47_e24738c294_12 = value_12
        value_14 = local_t2p_l47_e24738c294_12
        value_15 = local_t2p_l44_98e87f3811_1
        value_16 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_15, True)
        value_17 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_16, "container", True)
        value_18 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_17, "ownerDocument", True)
        value_19 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_14, "document", value_18, True)
        value_20 = local_t2p_l47_e24738c294_12
        value_21 = value_20
        value_22 = _Cell(value_21)
        value_23 = _Vector([value_22], 1)
        local_t2p_l48_6e13c3f6c3_23 = _Cell(value_23)
        value_25 = local_t2p_l48_6e13c3f6c3_23
        value_26 = value_25
        value_27 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_10, value_11, value_26, "installWindowDragRecall", True, True)
        local_t2p_l49_dfa465f779_27 = value_27
        value_29 = local_t2p_l45_43479e4ff3_4
        value_30 = local_t2p_l46_1d7e83e9bb_7
        value_31 = local_t2p_l49_dfa465f779_27
        value_32 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_29, value_30, value_31, True, True)
        value_33 = local_t2p_l49_dfa465f779_27
        value_34 = value_33
        value_35 = value_34
        value_36 = local_t2p_l44_98e87f3811_1
        value_37 = local_t2p_l43_afdf41e8b9_0
        value_38 = _Cell(value_37)
        def value_39(capture0):
            def invoke(argument1):
                return unit_cddec741b7ca.fn_packages_client_web_src_boot_ts_t2p_asyn_f0d2318a24(state, capture0, _Cell(argument1))
            def clone():
                value_40 = capture0._value if not capture0._state else capture0.get()
                value_41 = _Cell(value_40)
                return value_39(value_41)
            return _Function(unit_cddec741b7ca.fn_packages_client_web_src_boot_ts_t2p_asyn_f0d2318a24, invoke, clone, state._function_code(unit_cddec741b7ca.fn_packages_client_web_src_boot_ts_t2p_asyn_f0d2318a24), (state, capture0,))
        value_42 = value_39(value_38)
        value_43 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_36, value_42, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_boot_ts_t2p_asyn_7651854974 = False
def fn_packages_client_web_src_boot_ts_t2p_asyn_7651854974(state, local_t2p_l73_0c46b7f83c_0, local_t2p_l74_dfd2936577_1, _by_value=False) -> None:
    "Generated function: fn_packages_client_web_src_boot_ts_t2p_asyn_7651854974"
    if not _by_value:
        local_t2p_l73_0c46b7f83c_0 = local_t2p_l73_0c46b7f83c_0._value if not local_t2p_l73_0c46b7f83c_0._state else local_t2p_l73_0c46b7f83c_0.get()
        local_t2p_l74_dfd2936577_1 = local_t2p_l74_dfd2936577_1._value if not local_t2p_l74_dfd2936577_1._state else local_t2p_l74_dfd2936577_1.get()
    global _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_7651854974, unit_a28d0c353178, unit_b90ca878708d
    if not _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_7651854974:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.packages.client.web.src.boot_14a7c3d731.functions import part_f as unit_b90ca878708d
        _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_7651854974 = True
    try:
        value_3 = local_t2p_l74_dfd2936577_1
        value_4 = local_t2p_l74_dfd2936577_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_4, True)
        value_6 = local_t2p_l73_0c46b7f83c_0
        value_7 = _Cell(value_6)
        def value_8(capture0):
            def invoke(argument1):
                return unit_b90ca878708d.fn_packages_client_web_src_boot_ts_t2p_asyn_217a3cf3c5(state, capture0, _Cell(argument1))
            def clone():
                value_9 = capture0._value if not capture0._state else capture0.get()
                value_10 = _Cell(value_9)
                return value_8(value_10)
            return _Function(unit_b90ca878708d.fn_packages_client_web_src_boot_ts_t2p_asyn_217a3cf3c5, invoke, clone, state._function_code(unit_b90ca878708d.fn_packages_client_web_src_boot_ts_t2p_asyn_217a3cf3c5), (state, capture0,))
        value_11 = value_8(value_7)
        value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncAwait_22052____83b990f849(state, value_3, value_5, value_11, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_boot_ts_t2p_asyn_6c6eb08d07 = False
def fn_packages_client_web_src_boot_ts_t2p_asyn_6c6eb08d07(state, local_t2p_l226_6c9e9c148d_0, local_t2p_l227_2d4d13c241_1, _by_value=False) -> None:
    "Generated function: fn_packages_client_web_src_boot_ts_t2p_asyn_6c6eb08d07"
    if not _by_value:
        local_t2p_l226_6c9e9c148d_0 = local_t2p_l226_6c9e9c148d_0._value if not local_t2p_l226_6c9e9c148d_0._state else local_t2p_l226_6c9e9c148d_0.get()
        local_t2p_l227_2d4d13c241_1 = local_t2p_l227_2d4d13c241_1._value if not local_t2p_l227_2d4d13c241_1._state else local_t2p_l227_2d4d13c241_1.get()
    global _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_6c6eb08d07, unit_a28d0c353178, unit_a3f5c78ce292, unit_ff604e797b52
    if not _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_6c6eb08d07:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from harness._translated.units.packages.client.web.src.boot_14a7c3d731.functions import part_7 as unit_ff604e797b52
        _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_6c6eb08d07 = True
    try:
        value_3 = local_t2p_l227_2d4d13c241_1
        value_4 = local_t2p_l227_2d4d13c241_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_4, True)
        value_6 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_5, "ctx", True)
        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_3, value_6, True)
        value_8 = local_t2p_l227_2d4d13c241_1
        value_9 = local_t2p_l226_6c9e9c148d_0
        value_10 = _Cell(value_9)
        def value_11(capture0):
            def invoke(argument1):
                return unit_ff604e797b52.fn_packages_client_web_src_boot_ts_t2p_asyn_f75d71690e(state, capture0, _Cell(argument1))
            def clone():
                value_12 = capture0._value if not capture0._state else capture0.get()
                value_13 = _Cell(value_12)
                return value_11(value_13)
            return _Function(unit_ff604e797b52.fn_packages_client_web_src_boot_ts_t2p_asyn_f75d71690e, invoke, clone, state._function_code(unit_ff604e797b52.fn_packages_client_web_src_boot_ts_t2p_asyn_f75d71690e), (state, capture0,))
        value_14 = value_11(value_10)
        value_15 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_8, value_14, True)
        return None
    except _Return as returned:
        return returned.value
