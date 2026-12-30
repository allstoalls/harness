# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_packages_client_web_src_boot_client_ts_t_f5fcadcd41 = False
def fn_packages_client_web_src_boot_client_ts_t_f5fcadcd41(state, local_t2p_l61_2f58a2b6a6_0, _by_value=False) -> None:
    "Generated function: fn_packages_client_web_src_boot_client_ts_t_f5fcadcd41"
    if not _by_value:
        local_t2p_l61_2f58a2b6a6_0 = local_t2p_l61_2f58a2b6a6_0._value if not local_t2p_l61_2f58a2b6a6_0._state else local_t2p_l61_2f58a2b6a6_0.get()
    global _linked_fn_packages_client_web_src_boot_client_ts_t_f5fcadcd41, unit_a28d0c353178, unit_cfff9b7372dd
    if not _linked_fn_packages_client_web_src_boot_client_ts_t_f5fcadcd41:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.packages.client.web.src.boot_client_bc70d6baf0.functions import part_f as unit_cfff9b7372dd
        _linked_fn_packages_client_web_src_boot_client_ts_t_f5fcadcd41 = True
    try:
        value_2 = local_t2p_l61_2f58a2b6a6_0
        value_3 = local_t2p_l61_2f58a2b6a6_0
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_3, "rows_2848", True)
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_2, value_4, True)
        value_6 = local_t2p_l61_2f58a2b6a6_0
        def value_7():
            def invoke(argument0):
                return unit_cfff9b7372dd.fn_packages_client_web_src_boot_client_ts_t_250babc1f5(state, _Cell(argument0))
            def clone():
                return value_7()
            return _Function(unit_cfff9b7372dd.fn_packages_client_web_src_boot_client_ts_t_250babc1f5, invoke, clone, state._function_code(unit_cfff9b7372dd.fn_packages_client_web_src_boot_client_ts_t_250babc1f5), (state, ))
        value_8 = value_7()
        value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_6, value_8, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_boot_client_ts_t_8f20f24913 = False
def fn_packages_client_web_src_boot_client_ts_t_8f20f24913(state, local_t2p_l72_8a8b358134_0, _by_value=False) -> None:
    "Generated function: fn_packages_client_web_src_boot_client_ts_t_8f20f24913"
    if not _by_value:
        local_t2p_l72_8a8b358134_0 = local_t2p_l72_8a8b358134_0._value if not local_t2p_l72_8a8b358134_0._state else local_t2p_l72_8a8b358134_0.get()
    global _linked_fn_packages_client_web_src_boot_client_ts_t_8f20f24913, unit_51fda80c043a, unit_7b3fe7ddb961, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_e5795a3a2abf, unit_f31d911e58cc
    if not _linked_fn_packages_client_web_src_boot_client_ts_t_8f20f24913:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from harness._translated.units.packages.client.web.src.boot_client_bc70d6baf0.functions import part_0 as unit_e5795a3a2abf
        from harness._translated.units.packages.client.web.src.boot_client_bc70d6baf0.functions import part_d as unit_f31d911e58cc
        _linked_fn_packages_client_web_src_boot_client_ts_t_8f20f24913 = True
    try:
        value_2 = local_t2p_l72_8a8b358134_0
        value_3 = local_t2p_l72_8a8b358134_0
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_3, "manifest_2493", True)
        value_5 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_4, "plugins", True)
        local_t2p_l73_0c46b7f83c_5 = value_5
        value_7 = local_t2p_l73_0c46b7f83c_5
        value_8 = "map"
        value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_8,))
        value_10 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_7, value_9, True)
        local_t2p_l74_dfd2936577_10 = value_10
        value_12 = local_t2p_l73_0c46b7f83c_5
        value_13 = local_t2p_l74_dfd2936577_10
        value_14 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_12, value_13, True)
        local_t2p_l75_8904cfc5f1_14 = value_14
        value_16 = local_t2p_l75_8904cfc5f1_14
        value_17 = local_t2p_l73_0c46b7f83c_5
        value_18 = local_t2p_l74_dfd2936577_10
        def value_19():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_e5795a3a2abf.fn_packages_client_web_src_boot_client_ts_t_fcc48fd13d(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_19()
            return _Function(unit_e5795a3a2abf.fn_packages_client_web_src_boot_client_ts_t_fcc48fd13d, invoke, clone, state._function_code(unit_e5795a3a2abf.fn_packages_client_web_src_boot_client_ts_t_fcc48fd13d), (state, ))
        value_20 = value_19()
        value_21 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 1.0, "", False, True, value_20, True)
        value_22 = _Cell(value_21)
        value_23 = _Vector([value_22], 1)
        local_t2p_l76_7abea40ec6_23 = _Cell(value_23)
        value_25 = local_t2p_l76_7abea40ec6_23
        value_26 = value_25
        value_27 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_16, value_17, value_18, value_26, True)
        value_28 = value_27
        value_29 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_2, value_28, True)
        value_30 = local_t2p_l72_8a8b358134_0
        def value_31():
            def invoke(argument0):
                return unit_f31d911e58cc.fn_packages_client_web_src_boot_client_ts_t_af3e21ad2d(state, _Cell(argument0))
            def clone():
                return value_31()
            return _Function(unit_f31d911e58cc.fn_packages_client_web_src_boot_client_ts_t_af3e21ad2d, invoke, clone, state._function_code(unit_f31d911e58cc.fn_packages_client_web_src_boot_client_ts_t_af3e21ad2d), (state, ))
        value_32 = value_31()
        value_33 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_30, value_32, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_boot_client_ts_t_8eb47fc8bd = False
def fn_packages_client_web_src_boot_client_ts_t_8eb47fc8bd(state, local_t2p_l113_2af19f2002_0, _by_value=False) -> None:
    "Generated function: fn_packages_client_web_src_boot_client_ts_t_8eb47fc8bd"
    if not _by_value:
        local_t2p_l113_2af19f2002_0 = local_t2p_l113_2af19f2002_0._value if not local_t2p_l113_2af19f2002_0._state else local_t2p_l113_2af19f2002_0.get()
    global _linked_fn_packages_client_web_src_boot_client_ts_t_8eb47fc8bd, unit_7b3fe7ddb961, unit_a28d0c353178, unit_ac2a4879f67a, unit_ea5f73aae547
    if not _linked_fn_packages_client_web_src_boot_client_ts_t_8eb47fc8bd:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from harness._translated.units.packages.client.web.src.boot_client_bc70d6baf0.functions import part_3 as unit_ea5f73aae547
        _linked_fn_packages_client_web_src_boot_client_ts_t_8eb47fc8bd = True
    try:
        value_2 = local_t2p_l113_2af19f2002_0
        value_3 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_2, True)
        value_4 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsToOwnKey_126605____a31bdbe7e5(state, value_3, True)
        local_t2p_l114_c1b047f1d0_4 = value_4
        value_6 = local_t2p_l113_2af19f2002_0
        value_7 = local_t2p_l114_c1b047f1d0_4
        value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncArgument_8269____5a30abf791(state, value_6, "@t2:async:2486:2517:excludedKeys", value_7, True)
        value_9 = local_t2p_l113_2af19f2002_0
        value_10 = local_t2p_l113_2af19f2002_0
        value_11 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_10, "@t2:async:2486:2517:objectPattern", True)
        value_12 = local_t2p_l114_c1b047f1d0_4
        value_13 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_11, value_12, True)
        value_14 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_9, value_13, True)
        value_15 = local_t2p_l113_2af19f2002_0
        def value_16():
            def invoke(argument0):
                return unit_ea5f73aae547.fn_packages_client_web_src_boot_client_ts_t_f801ebd32b(state, _Cell(argument0))
            def clone():
                return value_16()
            return _Function(unit_ea5f73aae547.fn_packages_client_web_src_boot_client_ts_t_f801ebd32b, invoke, clone, state._function_code(unit_ea5f73aae547.fn_packages_client_web_src_boot_client_ts_t_f801ebd32b), (state, ))
        value_17 = value_16()
        value_18 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_15, value_17, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_boot_client_ts_t_219dc02c4a = False
def fn_packages_client_web_src_boot_client_ts_t_219dc02c4a(state, local_t2p_l150_e87f8ce08f_0, _by_value=False) -> None:
    "Generated function: fn_packages_client_web_src_boot_client_ts_t_219dc02c4a"
    if not _by_value:
        local_t2p_l150_e87f8ce08f_0 = local_t2p_l150_e87f8ce08f_0._value if not local_t2p_l150_e87f8ce08f_0._state else local_t2p_l150_e87f8ce08f_0.get()
    global _linked_fn_packages_client_web_src_boot_client_ts_t_219dc02c4a, unit_51fda80c043a, unit_7b3fe7ddb961, unit_a28d0c353178, unit_ac2a4879f67a, unit_cfff9b7372dd, unit_d79bc5f7d0bd, unit_e5795a3a2abf
    if not _linked_fn_packages_client_web_src_boot_client_ts_t_219dc02c4a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from harness._translated.units.packages.client.web.src.boot_client_bc70d6baf0.functions import part_f as unit_cfff9b7372dd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from harness._translated.units.packages.client.web.src.boot_client_bc70d6baf0.functions import part_0 as unit_e5795a3a2abf
        _linked_fn_packages_client_web_src_boot_client_ts_t_219dc02c4a = True
    try:
        value_2 = local_t2p_l150_e87f8ce08f_0
        value_3 = local_t2p_l150_e87f8ce08f_0
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_3, "failures_4483", True)
        local_t2p_l151_9fc4f6207a_4 = value_4
        value_6 = local_t2p_l151_9fc4f6207a_4
        value_7 = "map"
        value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_7,))
        value_9 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_6, value_8, True)
        local_t2p_l152_3241db987f_9 = value_9
        value_11 = local_t2p_l151_9fc4f6207a_4
        value_12 = local_t2p_l152_3241db987f_9
        value_13 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_11, value_12, True)
        local_t2p_l153_32630c5be0_13 = value_13
        value_15 = local_t2p_l153_32630c5be0_13
        value_16 = local_t2p_l151_9fc4f6207a_4
        value_17 = local_t2p_l152_3241db987f_9
        def value_18():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_cfff9b7372dd.fn_packages_client_web_src_boot_client_ts_t_0849b87eff(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_18()
            return _Function(unit_cfff9b7372dd.fn_packages_client_web_src_boot_client_ts_t_0849b87eff, invoke, clone, state._function_code(unit_cfff9b7372dd.fn_packages_client_web_src_boot_client_ts_t_0849b87eff), (state, ))
        value_19 = value_18()
        value_20 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 1.0, "", False, True, value_19, True)
        value_21 = _Cell(value_20)
        value_22 = _Vector([value_21], 1)
        local_t2p_l154_d6377fcd0c_22 = _Cell(value_22)
        value_24 = local_t2p_l154_d6377fcd0c_22
        value_25 = value_24
        value_26 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_15, value_16, value_17, value_25, True)
        value_27 = value_26
        value_28 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_2, value_27, True)
        value_29 = local_t2p_l150_e87f8ce08f_0
        def value_30():
            def invoke(argument0):
                return unit_e5795a3a2abf.fn_packages_client_web_src_boot_client_ts_t_8b25d505ad(state, _Cell(argument0))
            def clone():
                return value_30()
            return _Function(unit_e5795a3a2abf.fn_packages_client_web_src_boot_client_ts_t_8b25d505ad, invoke, clone, state._function_code(unit_e5795a3a2abf.fn_packages_client_web_src_boot_client_ts_t_8b25d505ad), (state, ))
        value_31 = value_30()
        value_32 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_29, value_31, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_boot_client_ts_t_485e6be4b8 = False
def fn_packages_client_web_src_boot_client_ts_t_485e6be4b8(state, local_t2p_l296_e9b6d1fa5b_0, _by_value=False) -> None:
    "Generated function: fn_packages_client_web_src_boot_client_ts_t_485e6be4b8"
    if not _by_value:
        local_t2p_l296_e9b6d1fa5b_0 = local_t2p_l296_e9b6d1fa5b_0._value if not local_t2p_l296_e9b6d1fa5b_0._state else local_t2p_l296_e9b6d1fa5b_0.get()
    global _linked_fn_packages_client_web_src_boot_client_ts_t_485e6be4b8, unit_232313f05355, unit_51fda80c043a, unit_71f191ac0b89, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn_packages_client_web_src_boot_client_ts_t_485e6be4b8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.packages.client.web.src.boot_client_bc70d6baf0.functions import part_1 as unit_71f191ac0b89
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_packages_client_web_src_boot_client_ts_t_485e6be4b8 = True
    try:
        value_2 = local_t2p_l296_e9b6d1fa5b_0
        value_3 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_2, "failures_4483", True)
        local_t2p_l297_2848b409cc_3 = value_3
        value_5 = local_t2p_l297_2848b409cc_3
        value_6 = "push"
        value_7 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_6,))
        value_8 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_5, value_7, True)
        local_t2p_l298_485020c907_8 = value_8
        value_10 = local_t2p_l297_2848b409cc_3
        value_11 = local_t2p_l298_485020c907_8
        value_12 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_10, value_11, True)
        local_t2p_l299_75376850f1_12 = value_12
        value_14 = local_t2p_l299_75376850f1_12
        value_15 = local_t2p_l297_2848b409cc_3
        value_16 = local_t2p_l298_485020c907_8
        value_17 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l300_5837fcac6d_17 = value_17
        value_19 = local_t2p_l300_5837fcac6d_17
        value_20 = local_t2p_l296_e9b6d1fa5b_0
        value_21 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_20, "name_4589", True)
        value_22 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_19, "name", value_21, True)
        value_23 = local_t2p_l300_5837fcac6d_17
        value_24 = local_t2p_l296_e9b6d1fa5b_0
        value_25 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_24, "importError_4664", True)
        value_26 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "undefined", True, True)
        value_27 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_25, value_26, True)
        value_28 = value_27
        value_29 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_28,))
        value_30 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_29, True)
        if value_30:
            value_32 = "import failed (see console for the import error)"
            value_33 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_32,))
            value_31 = value_33
        else:
            value_34 = "import failed: "
            value_35 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_34,))
            value_36 = local_t2p_l296_e9b6d1fa5b_0
            value_37 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_36, "importError_4664", True)
            value_38 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_37, "message", True)
            value_39 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_38, True)
            value_40 = ""
            value_41 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_40,))
            value_42 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_39, value_41, True)
            value_43 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_35, value_42, True)
            value_31 = value_43
        value_44 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_23, "reason", value_31, True)
        value_45 = local_t2p_l300_5837fcac6d_17
        value_46 = value_45
        value_47 = _Cell(value_46)
        value_48 = _Vector([value_47], 1)
        local_t2p_l301_ffbfeb1fe0_48 = _Cell(value_48)
        value_50 = local_t2p_l301_ffbfeb1fe0_48
        value_51 = value_50
        value_52 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_14, value_15, value_16, value_51, True)
        value_53 = value_52
        value_54 = local_t2p_l296_e9b6d1fa5b_0
        def value_55():
            def invoke(argument0):
                return unit_71f191ac0b89.fn_packages_client_web_src_boot_client_ts_t_95de4347fc(state, _Cell(argument0))
            def clone():
                return value_55()
            return _Function(unit_71f191ac0b89.fn_packages_client_web_src_boot_client_ts_t_95de4347fc, invoke, clone, state._function_code(unit_71f191ac0b89.fn_packages_client_web_src_boot_client_ts_t_95de4347fc), (state, ))
        value_56 = value_55()
        value_57 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_54, value_56, True)
        return None
    except _Return as returned:
        return returned.value
