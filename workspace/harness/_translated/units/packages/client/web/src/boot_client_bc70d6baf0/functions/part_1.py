# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_packages_client_web_src_boot_client_ts_t_3fbb36c620 = False
def fn_packages_client_web_src_boot_client_ts_t_3fbb36c620(state, local_t2p_l27_bbe1d21ecf_0, _by_value=False) -> None:
    "Generated function: fn_packages_client_web_src_boot_client_ts_t_3fbb36c620"
    if not _by_value:
        local_t2p_l27_bbe1d21ecf_0 = local_t2p_l27_bbe1d21ecf_0._value if not local_t2p_l27_bbe1d21ecf_0._state else local_t2p_l27_bbe1d21ecf_0.get()
    global _linked_fn_packages_client_web_src_boot_client_ts_t_3fbb36c620, unit_4bfcc7e927f9, unit_51fda80c043a, unit_7b3fe7ddb961, unit_a28d0c353178, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_packages_client_web_src_boot_client_ts_t_3fbb36c620:
        from harness._translated.units.packages.client.web.src.boot_client_bc70d6baf0.functions import part_5 as unit_4bfcc7e927f9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_packages_client_web_src_boot_client_ts_t_3fbb36c620 = True
    try:
        value_2 = local_t2p_l27_bbe1d21ecf_0
        value_3 = local_t2p_l27_bbe1d21ecf_0
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_3, "loader_2560", True)
        local_t2p_l28_fa5f01525c_4 = value_4
        value_6 = local_t2p_l28_fa5f01525c_4
        value_7 = "await"
        value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_7,))
        value_9 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_6, value_8, True)
        local_t2p_l29_4c5d1997b2_9 = value_9
        value_11 = local_t2p_l28_fa5f01525c_4
        value_12 = local_t2p_l29_4c5d1997b2_9
        value_13 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_11, value_12, True)
        local_t2p_l30_f4b3324412_13 = value_13
        value_15 = local_t2p_l30_f4b3324412_13
        value_16 = local_t2p_l28_fa5f01525c_4
        value_17 = local_t2p_l29_4c5d1997b2_9
        value_18 = _Vector([], 0)
        local_t2p_l31_c45a39a612_18 = _Cell(value_18)
        value_20 = local_t2p_l31_c45a39a612_18
        value_21 = value_20
        value_22 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_15, value_16, value_17, value_21, True)
        value_23 = value_22
        value_24 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_2, value_23, True)
        value_25 = local_t2p_l27_bbe1d21ecf_0
        def value_26():
            def invoke(argument0):
                return unit_4bfcc7e927f9.fn_packages_client_web_src_boot_client_ts_t_d32f1494ee(state, _Cell(argument0))
            def clone():
                return value_26()
            return _Function(unit_4bfcc7e927f9.fn_packages_client_web_src_boot_client_ts_t_d32f1494ee, invoke, clone, state._function_code(unit_4bfcc7e927f9.fn_packages_client_web_src_boot_client_ts_t_d32f1494ee), (state, ))
        value_27 = value_26()
        value_28 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_25, value_27, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_boot_client_ts_t_29086e335a = False
def fn_packages_client_web_src_boot_client_ts_t_29086e335a(state, local_t2p_l58_6c79e4146d_0, _by_value=False) -> None:
    "Generated function: fn_packages_client_web_src_boot_client_ts_t_29086e335a"
    if not _by_value:
        local_t2p_l58_6c79e4146d_0 = local_t2p_l58_6c79e4146d_0._value if not local_t2p_l58_6c79e4146d_0._state else local_t2p_l58_6c79e4146d_0.get()
    global _linked_fn_packages_client_web_src_boot_client_ts_t_29086e335a, unit_4bfcc7e927f9, unit_a28d0c353178
    if not _linked_fn_packages_client_web_src_boot_client_ts_t_29086e335a:
        from harness._translated.units.packages.client.web.src.boot_client_bc70d6baf0.functions import part_5 as unit_4bfcc7e927f9
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_packages_client_web_src_boot_client_ts_t_29086e335a = True
    try:
        value_2 = local_t2p_l58_6c79e4146d_0
        value_3 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_2, "name_2904", "name", False, True)
        value_4 = local_t2p_l58_6c79e4146d_0
        def value_5():
            def invoke(argument0):
                return unit_4bfcc7e927f9.fn_packages_client_web_src_boot_client_ts_t_b39232292b(state, _Cell(argument0))
            def clone():
                return value_5()
            return _Function(unit_4bfcc7e927f9.fn_packages_client_web_src_boot_client_ts_t_b39232292b, invoke, clone, state._function_code(unit_4bfcc7e927f9.fn_packages_client_web_src_boot_client_ts_t_b39232292b), (state, ))
        value_6 = value_5()
        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_4, value_6, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_boot_client_ts_t_8a06483d5e = False
def fn_packages_client_web_src_boot_client_ts_t_8a06483d5e(state, local_t2p_l174_40543aba3e_0, local_t2p_l175_9a4619eb6b_1, local_t2p_l176_e12fe5541c_2, local_t2p_l177_6943ff4e80_3, local_t2p_l178_3fae759af4_4, _by_value=False):
    "Generated function: fn_packages_client_web_src_boot_client_ts_t_8a06483d5e"
    if not _by_value:
        local_t2p_l174_40543aba3e_0 = local_t2p_l174_40543aba3e_0._value if not local_t2p_l174_40543aba3e_0._state else local_t2p_l174_40543aba3e_0.get()
        local_t2p_l175_9a4619eb6b_1 = local_t2p_l175_9a4619eb6b_1._value if not local_t2p_l175_9a4619eb6b_1._state else local_t2p_l175_9a4619eb6b_1.get()
        local_t2p_l176_e12fe5541c_2 = local_t2p_l176_e12fe5541c_2._value if not local_t2p_l176_e12fe5541c_2._state else local_t2p_l176_e12fe5541c_2.get()
        local_t2p_l178_3fae759af4_4 = local_t2p_l178_3fae759af4_4._value if not local_t2p_l178_3fae759af4_4._state else local_t2p_l178_3fae759af4_4.get()
    global _linked_fn_packages_client_web_src_boot_client_ts_t_8a06483d5e, unit_51fda80c043a, unit_93e4950c2289
    if not _linked_fn_packages_client_web_src_boot_client_ts_t_8a06483d5e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.packages.client.web.src.boot_client_bc70d6baf0.functions import part_a as unit_93e4950c2289
        _linked_fn_packages_client_web_src_boot_client_ts_t_8a06483d5e = True
    try:
        value_6 = local_t2p_l174_40543aba3e_0
        value_7 = local_t2p_l178_3fae759af4_4
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l175_9a4619eb6b_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l176_e12fe5541c_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l178_3fae759af4_4
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 0.0, True)
        value_15 = unit_93e4950c2289.fn_packages_client_web_src_boot_client_ts_t_5b2d1c49c8(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_boot_client_ts_t_e534f425c0 = False
def fn_packages_client_web_src_boot_client_ts_t_e534f425c0(state, local_t2p_l235_26c22d455c_0, local_t2p_l236_fe30b3e5b5_1, local_t2p_l237_c486ecb3d7_2, local_t2p_l238_82cc8a8f4f_3, local_t2p_l239_4a1fc9c484_4, _by_value=False):
    "Generated function: fn_packages_client_web_src_boot_client_ts_t_e534f425c0"
    if not _by_value:
        local_t2p_l235_26c22d455c_0 = local_t2p_l235_26c22d455c_0._value if not local_t2p_l235_26c22d455c_0._state else local_t2p_l235_26c22d455c_0.get()
        local_t2p_l239_4a1fc9c484_4 = local_t2p_l239_4a1fc9c484_4._value if not local_t2p_l239_4a1fc9c484_4._state else local_t2p_l239_4a1fc9c484_4.get()
    global _linked_fn_packages_client_web_src_boot_client_ts_t_e534f425c0, unit_51fda80c043a, unit_7b3fe7ddb961, unit_9cf40e83cb9a, unit_a28d0c353178, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn_packages_client_web_src_boot_client_ts_t_e534f425c0:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_packages_client_web_src_boot_client_ts_t_e534f425c0 = True
    try:
        value_6 = local_t2p_l235_26c22d455c_0
        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_6, True)
        local_t2p_l240_b2de68daa3_7 = value_7
        value_9 = local_t2p_l240_b2de68daa3_7
        value_10 = "get"
        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_10,))
        value_12 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_9, value_11, True)
        local_t2p_l241_ea025e53d8_12 = value_12
        value_14 = local_t2p_l240_b2de68daa3_7
        value_15 = local_t2p_l241_ea025e53d8_12
        value_16 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_14, value_15, True)
        local_t2p_l242_b6edf2537f_16 = value_16
        value_18 = local_t2p_l242_b6edf2537f_16
        value_19 = local_t2p_l240_b2de68daa3_7
        value_20 = local_t2p_l241_ea025e53d8_12
        value_21 = local_t2p_l239_4a1fc9c484_4
        value_22 = _Cell(value_21)
        value_23 = _Vector([value_22], 1)
        local_t2p_l243_ca8ea9adc4_23 = _Cell(value_23)
        value_25 = local_t2p_l243_ca8ea9adc4_23
        value_26 = value_25
        value_27 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_18, value_19, value_20, value_26, True)
        value_28 = value_27
        value_29 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "undefined", True, True)
        value_30 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_28, value_29, True)
        value_31 = value_30
        value_32 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_31,))
        return value_32
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_boot_client_ts_t_0825aea4d8 = False
def fn_packages_client_web_src_boot_client_ts_t_0825aea4d8(state, local_t2p_l263_8a9df07565_0, _by_value=False) -> None:
    "Generated function: fn_packages_client_web_src_boot_client_ts_t_0825aea4d8"
    if not _by_value:
        local_t2p_l263_8a9df07565_0 = local_t2p_l263_8a9df07565_0._value if not local_t2p_l263_8a9df07565_0._state else local_t2p_l263_8a9df07565_0.get()
    global _linked_fn_packages_client_web_src_boot_client_ts_t_0825aea4d8, unit_7b3fe7ddb961, unit_a28d0c353178, unit_d79bc5f7d0bd, unit_f14490d39ac4
    if not _linked_fn_packages_client_web_src_boot_client_ts_t_0825aea4d8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from harness._translated.units.packages.client.web.src.boot_client_bc70d6baf0.functions import part_8 as unit_f14490d39ac4
        _linked_fn_packages_client_web_src_boot_client_ts_t_0825aea4d8 = True
    try:
        value_2 = local_t2p_l263_8a9df07565_0
        value_3 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_2, "@t2:async:5348:5402:objectLiteral", True)
        local_t2p_l264_f5e4a8caf5_3 = value_3
        value_5 = local_t2p_l264_f5e4a8caf5_3
        value_6 = local_t2p_l263_8a9df07565_0
        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_6, "@t2:async:5364:5400:literalValue", True)
        value_8 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_5, "reason", value_7, True)
        value_9 = local_t2p_l263_8a9df07565_0
        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_11 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncTemp_7517____62f75387a0(state, value_9, "@t2:async:5364:5400:literalValue", value_10, True)
        value_12 = local_t2p_l263_8a9df07565_0
        def value_13():
            def invoke(argument0):
                return unit_f14490d39ac4.fn_packages_client_web_src_boot_client_ts_t_f3cbb6a66a(state, _Cell(argument0))
            def clone():
                return value_13()
            return _Function(unit_f14490d39ac4.fn_packages_client_web_src_boot_client_ts_t_f3cbb6a66a, invoke, clone, state._function_code(unit_f14490d39ac4.fn_packages_client_web_src_boot_client_ts_t_f3cbb6a66a), (state, ))
        value_14 = value_13()
        value_15 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_12, value_14, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_boot_client_ts_t_c1699f28b9 = False
def fn_packages_client_web_src_boot_client_ts_t_c1699f28b9(state, local_t2p_l265_b22032509d_0, _by_value=False) -> None:
    "Generated function: fn_packages_client_web_src_boot_client_ts_t_c1699f28b9"
    if not _by_value:
        local_t2p_l265_b22032509d_0 = local_t2p_l265_b22032509d_0._value if not local_t2p_l265_b22032509d_0._state else local_t2p_l265_b22032509d_0.get()
    global _linked_fn_packages_client_web_src_boot_client_ts_t_c1699f28b9, unit_a28d0c353178
    if not _linked_fn_packages_client_web_src_boot_client_ts_t_c1699f28b9:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_packages_client_web_src_boot_client_ts_t_c1699f28b9 = True
    try:
        value_2 = local_t2p_l265_b22032509d_0
        value_3 = local_t2p_l265_b22032509d_0
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_3, True)
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncTemp_7517____62f75387a0(state, value_2, "@t2:async:5364:5400:literalValue", value_4, True)
        value_6 = local_t2p_l265_b22032509d_0
        def value_7():
            def invoke(argument0):
                return fn_packages_client_web_src_boot_client_ts_t_0825aea4d8(state, _Cell(argument0))
            def clone():
                return value_7()
            return _Function(fn_packages_client_web_src_boot_client_ts_t_0825aea4d8, invoke, clone, state._function_code(fn_packages_client_web_src_boot_client_ts_t_0825aea4d8), (state, ))
        value_8 = value_7()
        value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_6, value_8, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_boot_client_ts_t_4581ff1f0e = False
def fn_packages_client_web_src_boot_client_ts_t_4581ff1f0e(state, local_t2p_l267_652bd99482_0, _by_value=False) -> None:
    "Generated function: fn_packages_client_web_src_boot_client_ts_t_4581ff1f0e"
    if not _by_value:
        local_t2p_l267_652bd99482_0 = local_t2p_l267_652bd99482_0._value if not local_t2p_l267_652bd99482_0._state else local_t2p_l267_652bd99482_0.get()
    global _linked_fn_packages_client_web_src_boot_client_ts_t_4581ff1f0e, unit_232313f05355, unit_93e4950c2289, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_cd5b24ca1017, unit_d79bc5f7d0bd
    if not _linked_fn_packages_client_web_src_boot_client_ts_t_4581ff1f0e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from harness._translated.units.packages.client.web.src.boot_client_bc70d6baf0.functions import part_a as unit_93e4950c2289
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from harness._translated.units.packages.client.web.src.boot_client_bc70d6baf0.functions import part_9 as unit_cd5b24ca1017
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_packages_client_web_src_boot_client_ts_t_4581ff1f0e = True
    try:
        value_2 = local_t2p_l267_652bd99482_0
        def value_3():
            def invoke(argument0, argument1):
                return unit_cd5b24ca1017.fn_packages_client_web_src_boot_client_ts_a_887b5c1197(state, _Cell(argument0), _Cell(argument1))
            def clone():
                return value_3()
            return _Function(unit_cd5b24ca1017.fn_packages_client_web_src_boot_client_ts_a_887b5c1197, invoke, clone, state._function_code(unit_cd5b24ca1017.fn_packages_client_web_src_boot_client_ts_a_887b5c1197), (state, ))
        value_4 = value_3()
        value_5 = unit_232313f05355.fn_t2p_rt_core_ts_jsModuleAsyncFunction_723_586993a5d2(state, "packages_client_web_src_boot_client_ts:6414", "activationFailure", 1.0, value_4, True)
        value_6 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_7 = local_t2p_l267_652bd99482_0
        value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_7, "entry_4546", True)
        value_9 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_8, "fiber", True)
        value_10 = _Cell(value_9)
        value_11 = _Vector([value_10], 1)
        local_t2p_l268_7121389634_11 = _Cell(value_11)
        value_13 = local_t2p_l268_7121389634_11
        value_14 = value_13
        value_15 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_5, value_6, value_14, "activationFailure", True, True)
        value_16 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_2, value_15, True)
        value_17 = local_t2p_l267_652bd99482_0
        def value_18():
            def invoke(argument0):
                return unit_93e4950c2289.fn_packages_client_web_src_boot_client_ts_t_bf36f8d9b5(state, _Cell(argument0))
            def clone():
                return value_18()
            return _Function(unit_93e4950c2289.fn_packages_client_web_src_boot_client_ts_t_bf36f8d9b5, invoke, clone, state._function_code(unit_93e4950c2289.fn_packages_client_web_src_boot_client_ts_t_bf36f8d9b5), (state, ))
        value_19 = value_18()
        value_20 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_17, value_19, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_boot_client_ts_t_95de4347fc = False
def fn_packages_client_web_src_boot_client_ts_t_95de4347fc(state, local_t2p_l295_2000fa4f39_0, _by_value=False) -> None:
    "Generated function: fn_packages_client_web_src_boot_client_ts_t_95de4347fc"
    if not _by_value:
        local_t2p_l295_2000fa4f39_0 = local_t2p_l295_2000fa4f39_0._value if not local_t2p_l295_2000fa4f39_0._state else local_t2p_l295_2000fa4f39_0.get()
    global _linked_fn_packages_client_web_src_boot_client_ts_t_95de4347fc, unit_a28d0c353178, unit_cfff9b7372dd
    if not _linked_fn_packages_client_web_src_boot_client_ts_t_95de4347fc:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.packages.client.web.src.boot_client_bc70d6baf0.functions import part_f as unit_cfff9b7372dd
        _linked_fn_packages_client_web_src_boot_client_ts_t_95de4347fc = True
    try:
        value_2 = local_t2p_l295_2000fa4f39_0
        def value_3():
            def invoke(argument0):
                return unit_cfff9b7372dd.fn_packages_client_web_src_boot_client_ts_t_661857332d(state, _Cell(argument0))
            def clone():
                return value_3()
            return _Function(unit_cfff9b7372dd.fn_packages_client_web_src_boot_client_ts_t_661857332d, invoke, clone, state._function_code(unit_cfff9b7372dd.fn_packages_client_web_src_boot_client_ts_t_661857332d), (state, ))
        value_4 = value_3()
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncLeave_14039____2c311d4235(state, value_2, value_4, 1.0, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_boot_client_ts_t_51a22290e9 = False
def fn_packages_client_web_src_boot_client_ts_t_51a22290e9(state, local_t2p_l344_14dfc5db96_0, _by_value=False) -> None:
    "Generated function: fn_packages_client_web_src_boot_client_ts_t_51a22290e9"
    if not _by_value:
        local_t2p_l344_14dfc5db96_0 = local_t2p_l344_14dfc5db96_0._value if not local_t2p_l344_14dfc5db96_0._state else local_t2p_l344_14dfc5db96_0.get()
    global _linked_fn_packages_client_web_src_boot_client_ts_t_51a22290e9, unit_93e4950c2289, unit_a28d0c353178
    if not _linked_fn_packages_client_web_src_boot_client_ts_t_51a22290e9:
        from harness._translated.units.packages.client.web.src.boot_client_bc70d6baf0.functions import part_a as unit_93e4950c2289
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_packages_client_web_src_boot_client_ts_t_51a22290e9 = True
    try:
        value_2 = local_t2p_l344_14dfc5db96_0
        value_3 = local_t2p_l344_14dfc5db96_0
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_3, True)
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_2, "modules_4330", value_4, True)
        value_6 = local_t2p_l344_14dfc5db96_0
        def value_7():
            def invoke(argument0):
                return unit_93e4950c2289.fn_packages_client_web_src_boot_client_ts_t_5fbd3386e9(state, _Cell(argument0))
            def clone():
                return value_7()
            return _Function(unit_93e4950c2289.fn_packages_client_web_src_boot_client_ts_t_5fbd3386e9, invoke, clone, state._function_code(unit_93e4950c2289.fn_packages_client_web_src_boot_client_ts_t_5fbd3386e9), (state, ))
        value_8 = value_7()
        value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_6, value_8, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_boot_client_ts_t_0d7d665f16 = False
def fn_packages_client_web_src_boot_client_ts_t_0d7d665f16(state, local_t2p_l351_b2d5fd1391_0, _by_value=False) -> None:
    "Generated function: fn_packages_client_web_src_boot_client_ts_t_0d7d665f16"
    if not _by_value:
        local_t2p_l351_b2d5fd1391_0 = local_t2p_l351_b2d5fd1391_0._value if not local_t2p_l351_b2d5fd1391_0._state else local_t2p_l351_b2d5fd1391_0.get()
    global _linked_fn_packages_client_web_src_boot_client_ts_t_0d7d665f16, unit_4bfcc7e927f9, unit_a28d0c353178
    if not _linked_fn_packages_client_web_src_boot_client_ts_t_0d7d665f16:
        from harness._translated.units.packages.client.web.src.boot_client_bc70d6baf0.functions import part_5 as unit_4bfcc7e927f9
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_packages_client_web_src_boot_client_ts_t_0d7d665f16 = True
    try:
        value_2 = local_t2p_l351_b2d5fd1391_0
        def value_3():
            def invoke(argument0):
                return unit_4bfcc7e927f9.fn_packages_client_web_src_boot_client_ts_t_fb2a44a26a(state, _Cell(argument0))
            def clone():
                return value_3()
            return _Function(unit_4bfcc7e927f9.fn_packages_client_web_src_boot_client_ts_t_fb2a44a26a, invoke, clone, state._function_code(unit_4bfcc7e927f9.fn_packages_client_web_src_boot_client_ts_t_fb2a44a26a), (state, ))
        value_4 = value_3()
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncLeave_14039____2c311d4235(state, value_2, value_4, 0.0, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_boot_client_ts_t_f00a4b2750 = False
def fn_packages_client_web_src_boot_client_ts_t_f00a4b2750(state, local_t2p_l352_a99d0414e6_0, _by_value=False) -> None:
    "Generated function: fn_packages_client_web_src_boot_client_ts_t_f00a4b2750"
    if not _by_value:
        local_t2p_l352_a99d0414e6_0 = local_t2p_l352_a99d0414e6_0._value if not local_t2p_l352_a99d0414e6_0._state else local_t2p_l352_a99d0414e6_0.get()
    global _linked_fn_packages_client_web_src_boot_client_ts_t_f00a4b2750, unit_a28d0c353178
    if not _linked_fn_packages_client_web_src_boot_client_ts_t_f00a4b2750:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_packages_client_web_src_boot_client_ts_t_f00a4b2750 = True
    try:
        value_2 = local_t2p_l352_a99d0414e6_0
        value_3 = local_t2p_l352_a99d0414e6_0
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_3, True)
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReturn_13797____5118ba0995(state, value_2, value_4, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_boot_client_ts_t_4142c1cefe = False
def fn_packages_client_web_src_boot_client_ts_t_4142c1cefe(state, local_t2p_l366_a68c10f84e_0, _by_value=False) -> None:
    "Generated function: fn_packages_client_web_src_boot_client_ts_t_4142c1cefe"
    if not _by_value:
        local_t2p_l366_a68c10f84e_0 = local_t2p_l366_a68c10f84e_0._value if not local_t2p_l366_a68c10f84e_0._state else local_t2p_l366_a68c10f84e_0.get()
    global _linked_fn_packages_client_web_src_boot_client_ts_t_4142c1cefe, unit_a28d0c353178, unit_f31d911e58cc
    if not _linked_fn_packages_client_web_src_boot_client_ts_t_4142c1cefe:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.packages.client.web.src.boot_client_bc70d6baf0.functions import part_d as unit_f31d911e58cc
        _linked_fn_packages_client_web_src_boot_client_ts_t_4142c1cefe = True
    try:
        value_2 = local_t2p_l366_a68c10f84e_0
        def value_3():
            def invoke(argument0):
                return unit_f31d911e58cc.fn_packages_client_web_src_boot_client_ts_t_5ac72dc59f(state, _Cell(argument0))
            def clone():
                return value_3()
            return _Function(unit_f31d911e58cc.fn_packages_client_web_src_boot_client_ts_t_5ac72dc59f, invoke, clone, state._function_code(unit_f31d911e58cc.fn_packages_client_web_src_boot_client_ts_t_5ac72dc59f), (state, ))
        value_4 = value_3()
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_2, value_4, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_boot_client_ts___e7b840355e = False
def fn_packages_client_web_src_boot_client_ts___e7b840355e(state) -> None:
    "Generated function: fn_packages_client_web_src_boot_client_ts___e7b840355e"
    global _linked_fn_packages_client_web_src_boot_client_ts___e7b840355e, unit_5235196eaa86, unit_5f1acd6a945c, unit_b302c8ce0eaa, unit_cfff9b7372dd, unit_d8d0bbb06088, unit_e1a6172a35cc, unit_fa6768f26563
    if not _linked_fn_packages_client_web_src_boot_client_ts___e7b840355e:
        from harness._translated.units.packages.client.web.src.boot_client_bc70d6baf0.functions import part_e as unit_5235196eaa86
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from harness._translated.units.packages.client.web.src import boot_client_bc70d6baf0 as unit_b302c8ce0eaa
        from harness._translated.units.packages.client.web.src.boot_client_bc70d6baf0.functions import part_f as unit_cfff9b7372dd
        from pcc_node_runtime.runtime.units.runtime_source import node_module_location_1bca433dce as unit_d8d0bbb06088
        from harness._translated.units.packages.client.web.src.boot_client_bc70d6baf0.functions import part_7 as unit_e1a6172a35cc
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_web_src_boot_client_ts___e7b840355e = True
    try:
        value_1 = state.global_packages_client_web_src_boot_client_ts_t_32a2918cad
        value_1 = value_1._value if not value_1._state else value_1.get()
        def value_2():
            def invoke():
                return unit_e1a6172a35cc.fn_packages_client_web_src_boot_client_ts_t_df98dd95a6(state)
            def clone():
                return value_2()
            return _Function(unit_e1a6172a35cc.fn_packages_client_web_src_boot_client_ts_t_df98dd95a6, invoke, clone, state._function_code(unit_e1a6172a35cc.fn_packages_client_web_src_boot_client_ts_t_df98dd95a6), (state, ))
        value_3 = value_2()
        def value_4():
            def invoke():
                return unit_cfff9b7372dd.fn_packages_client_web_src_boot_client_ts_t_1a37e55282(state)
            def clone():
                return value_4()
            return _Function(unit_cfff9b7372dd.fn_packages_client_web_src_boot_client_ts_t_1a37e55282, invoke, clone, state._function_code(unit_cfff9b7372dd.fn_packages_client_web_src_boot_client_ts_t_1a37e55282), (state, ))
        value_5 = value_4()
        value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleConfigure_4875__aba4a9a57c(state, value_1, value_3, value_5, True)
        value_7 = state.global_packages_client_web_src_boot_client_ts_t_32a2918cad
        value_7 = value_7._value if not value_7._state else value_7.get()
        def value_8():
            def invoke():
                return unit_5235196eaa86.fn_packages_client_web_src_boot_client_ts_t_18126a3981(state)
            def clone():
                return value_8()
            return _Function(unit_5235196eaa86.fn_packages_client_web_src_boot_client_ts_t_18126a3981, invoke, clone, state._function_code(unit_5235196eaa86.fn_packages_client_web_src_boot_client_ts_t_18126a3981), (state, ))
        value_9 = value_8()
        def value_10():
            def invoke():
                return unit_e1a6172a35cc.fn_packages_client_web_src_boot_client_ts_t_7eaa129b39(state)
            def clone():
                return value_10()
            return _Function(unit_e1a6172a35cc.fn_packages_client_web_src_boot_client_ts_t_7eaa129b39, invoke, clone, state._function_code(unit_e1a6172a35cc.fn_packages_client_web_src_boot_client_ts_t_7eaa129b39), (state, ))
        value_11 = value_10()
        value_12 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleExports_e8b085077c(state, value_7, value_9, value_11, True)
        value_13 = state.global_packages_client_web_src_boot_client_ts_t_32a2918cad
        value_13 = value_13._value if not value_13._state else value_13.get()
        value_14 = unit_d8d0bbb06088.fn_t2p_rt_node_module_location_ts_jsNodeReg_73546d8dfd(state, value_13, "packages/client/web/src/boot-client.ts", True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_boot_client_ts_t_196c695b9d = False
def fn_packages_client_web_src_boot_client_ts_t_196c695b9d(state):
    "Generated function: fn_packages_client_web_src_boot_client_ts_t_196c695b9d"
    global _linked_fn_packages_client_web_src_boot_client_ts_t_196c695b9d, unit_fa6768f26563
    if not _linked_fn_packages_client_web_src_boot_client_ts_t_196c695b9d:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_web_src_boot_client_ts_t_196c695b9d = True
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
