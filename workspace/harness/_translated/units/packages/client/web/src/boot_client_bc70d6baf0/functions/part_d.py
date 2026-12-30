# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_packages_client_web_src_boot_client_ts_t_890c84ecf8 = False
def fn_packages_client_web_src_boot_client_ts_t_890c84ecf8(state, local_t2p_l37_91a9f6584d_0, _by_value=False) -> None:
    "Generated function: fn_packages_client_web_src_boot_client_ts_t_890c84ecf8"
    if not _by_value:
        local_t2p_l37_91a9f6584d_0 = local_t2p_l37_91a9f6584d_0._value if not local_t2p_l37_91a9f6584d_0._state else local_t2p_l37_91a9f6584d_0.get()
    global _linked_fn_packages_client_web_src_boot_client_ts_t_890c84ecf8, unit_38893bb4b46f, unit_a28d0c353178
    if not _linked_fn_packages_client_web_src_boot_client_ts_t_890c84ecf8:
        from harness._translated.units.packages.client.web.src.boot_client_bc70d6baf0.functions import part_c as unit_38893bb4b46f
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_packages_client_web_src_boot_client_ts_t_890c84ecf8 = True
    try:
        value_2 = local_t2p_l37_91a9f6584d_0
        def value_3():
            def invoke(argument0):
                return unit_38893bb4b46f.fn_packages_client_web_src_boot_client_ts_t_6388358fe3(state, _Cell(argument0))
            def clone():
                return value_3()
            return _Function(unit_38893bb4b46f.fn_packages_client_web_src_boot_client_ts_t_6388358fe3, invoke, clone, state._function_code(unit_38893bb4b46f.fn_packages_client_web_src_boot_client_ts_t_6388358fe3), (state, ))
        value_4 = value_3()
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_2, value_4, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_boot_client_ts_t_af3e21ad2d = False
def fn_packages_client_web_src_boot_client_ts_t_af3e21ad2d(state, local_t2p_l63_db453540ac_0, _by_value=False) -> None:
    "Generated function: fn_packages_client_web_src_boot_client_ts_t_af3e21ad2d"
    if not _by_value:
        local_t2p_l63_db453540ac_0 = local_t2p_l63_db453540ac_0._value if not local_t2p_l63_db453540ac_0._state else local_t2p_l63_db453540ac_0.get()
    global _linked_fn_packages_client_web_src_boot_client_ts_t_af3e21ad2d, unit_a28d0c353178, unit_e1a6172a35cc
    if not _linked_fn_packages_client_web_src_boot_client_ts_t_af3e21ad2d:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.packages.client.web.src.boot_client_bc70d6baf0.functions import part_7 as unit_e1a6172a35cc
        _linked_fn_packages_client_web_src_boot_client_ts_t_af3e21ad2d = True
    try:
        value_2 = local_t2p_l63_db453540ac_0
        value_3 = local_t2p_l63_db453540ac_0
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_3, True)
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_2, "rows_2848", value_4, True)
        value_6 = local_t2p_l63_db453540ac_0
        def value_7():
            def invoke(argument0):
                return unit_e1a6172a35cc.fn_packages_client_web_src_boot_client_ts_t_875522ec5f(state, _Cell(argument0))
            def clone():
                return value_7()
            return _Function(unit_e1a6172a35cc.fn_packages_client_web_src_boot_client_ts_t_875522ec5f, invoke, clone, state._function_code(unit_e1a6172a35cc.fn_packages_client_web_src_boot_client_ts_t_875522ec5f), (state, ))
        value_8 = value_7()
        value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_6, value_8, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_boot_client_ts_t_f98a009c03 = False
def fn_packages_client_web_src_boot_client_ts_t_f98a009c03(state, local_t2p_l186_9ff616a9ae_0, _by_value=False) -> None:
    "Generated function: fn_packages_client_web_src_boot_client_ts_t_f98a009c03"
    if not _by_value:
        local_t2p_l186_9ff616a9ae_0 = local_t2p_l186_9ff616a9ae_0._value if not local_t2p_l186_9ff616a9ae_0._state else local_t2p_l186_9ff616a9ae_0.get()
    global _linked_fn_packages_client_web_src_boot_client_ts_t_f98a009c03, unit_8bbb157562b1, unit_a28d0c353178, unit_d79bc5f7d0bd, unit_e1a6172a35cc
    if not _linked_fn_packages_client_web_src_boot_client_ts_t_f98a009c03:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from harness._translated.units.packages.client.web.src.boot_client_bc70d6baf0.functions import part_7 as unit_e1a6172a35cc
        _linked_fn_packages_client_web_src_boot_client_ts_t_f98a009c03 = True
    try:
        value_2 = local_t2p_l186_9ff616a9ae_0
        value_3 = local_t2p_l186_9ff616a9ae_0
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_3, "required_5599", True)
        value_5 = 0.0
        value_6 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_5,))
        value_7 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsRelational_371362____bcab9ade95(state, value_4, value_6, "Gt", True)
        value_8 = value_7
        value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_8,))
        value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_2, value_9, True)
        value_11 = local_t2p_l186_9ff616a9ae_0
        def value_12():
            def invoke(argument0):
                return unit_e1a6172a35cc.fn_packages_client_web_src_boot_client_ts_t_a8b852a04d(state, _Cell(argument0))
            def clone():
                return value_12()
            return _Function(unit_e1a6172a35cc.fn_packages_client_web_src_boot_client_ts_t_a8b852a04d, invoke, clone, state._function_code(unit_e1a6172a35cc.fn_packages_client_web_src_boot_client_ts_t_a8b852a04d), (state, ))
        value_13 = value_12()
        value_14 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_11, value_13, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_boot_client_ts_t_de63edb8fd = False
def fn_packages_client_web_src_boot_client_ts_t_de63edb8fd(state, local_t2p_l249_fdaedc4341_0, _by_value=False) -> None:
    "Generated function: fn_packages_client_web_src_boot_client_ts_t_de63edb8fd"
    if not _by_value:
        local_t2p_l249_fdaedc4341_0 = local_t2p_l249_fdaedc4341_0._value if not local_t2p_l249_fdaedc4341_0._state else local_t2p_l249_fdaedc4341_0.get()
    global _linked_fn_packages_client_web_src_boot_client_ts_t_de63edb8fd, unit_51fda80c043a, unit_7b3fe7ddb961, unit_888e6706d892, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_cd5b24ca1017, unit_d79bc5f7d0bd
    if not _linked_fn_packages_client_web_src_boot_client_ts_t_de63edb8fd:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from harness._translated.units.packages.client.web.src.boot_client_bc70d6baf0.functions import part_b as unit_888e6706d892
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from harness._translated.units.packages.client.web.src.boot_client_bc70d6baf0.functions import part_9 as unit_cd5b24ca1017
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_packages_client_web_src_boot_client_ts_t_de63edb8fd = True
    try:
        value_2 = local_t2p_l249_fdaedc4341_0
        value_3 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Object", True, True)
        local_t2p_l250_56655f14ae_3 = value_3
        value_5 = local_t2p_l250_56655f14ae_3
        value_6 = "keys"
        value_7 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_6,))
        value_8 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_5, value_7, True)
        local_t2p_l251_ee109d0e5e_8 = value_8
        value_10 = local_t2p_l250_56655f14ae_3
        value_11 = local_t2p_l251_ee109d0e5e_8
        value_12 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_10, value_11, True)
        local_t2p_l252_8ef0626be3_12 = value_12
        value_14 = local_t2p_l252_8ef0626be3_12
        value_15 = local_t2p_l250_56655f14ae_3
        value_16 = local_t2p_l251_ee109d0e5e_8
        value_17 = local_t2p_l249_fdaedc4341_0
        value_18 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_17, "entry_4546", True)
        value_19 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_18, "fiber", True)
        value_20 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_19, "inject", True)
        value_21 = _Cell(value_20)
        value_22 = _Vector([value_21], 1)
        local_t2p_l253_976a7ba71d_22 = _Cell(value_22)
        value_24 = local_t2p_l253_976a7ba71d_22
        value_25 = value_24
        value_26 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_14, value_15, value_16, value_25, True)
        value_27 = value_26
        local_t2p_l254_9eb1c5a67d_27 = value_27
        value_29 = local_t2p_l254_9eb1c5a67d_27
        value_30 = "filter"
        value_31 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_30,))
        value_32 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_29, value_31, True)
        local_t2p_l255_f3b5395029_32 = value_32
        value_34 = local_t2p_l254_9eb1c5a67d_27
        value_35 = local_t2p_l255_f3b5395029_32
        value_36 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_34, value_35, True)
        local_t2p_l256_f6bd75e590_36 = value_36
        value_38 = local_t2p_l256_f6bd75e590_36
        value_39 = local_t2p_l254_9eb1c5a67d_27
        value_40 = local_t2p_l255_f3b5395029_32
        value_41 = local_t2p_l249_fdaedc4341_0
        value_42 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncCell_4869____fdabf40607(state, value_41, "ctx_4314", True)
        value_43 = _Cell(value_42)
        def value_44(capture0):
            def invoke(argument1, argument2, argument3, argument4):
                return unit_cd5b24ca1017.fn_packages_client_web_src_boot_client_ts_t_83b04c08b4(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
            def clone():
                value_45 = capture0._value if not capture0._state else capture0.get()
                value_46 = _Cell(value_45)
                return value_44(value_46)
            return _Function(unit_cd5b24ca1017.fn_packages_client_web_src_boot_client_ts_t_83b04c08b4, invoke, clone, state._function_code(unit_cd5b24ca1017.fn_packages_client_web_src_boot_client_ts_t_83b04c08b4), (state, capture0,))
        value_47 = value_44(value_43)
        value_48 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 1.0, "", False, True, value_47, True)
        value_49 = _Cell(value_48)
        value_50 = _Vector([value_49], 1)
        local_t2p_l257_5f50f1db47_50 = _Cell(value_50)
        value_52 = local_t2p_l257_5f50f1db47_50
        value_53 = value_52
        value_54 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_38, value_39, value_40, value_53, True)
        value_55 = value_54
        value_56 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_2, value_55, True)
        value_57 = local_t2p_l249_fdaedc4341_0
        def value_58():
            def invoke(argument0):
                return unit_888e6706d892.fn_packages_client_web_src_boot_client_ts_t_909de7efbc(state, _Cell(argument0))
            def clone():
                return value_58()
            return _Function(unit_888e6706d892.fn_packages_client_web_src_boot_client_ts_t_909de7efbc, invoke, clone, state._function_code(unit_888e6706d892.fn_packages_client_web_src_boot_client_ts_t_909de7efbc), (state, ))
        value_59 = value_58()
        value_60 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_57, value_59, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_boot_client_ts_t_56704351d3 = False
def fn_packages_client_web_src_boot_client_ts_t_56704351d3(state, local_t2p_l260_14554628c3_0, _by_value=False) -> None:
    "Generated function: fn_packages_client_web_src_boot_client_ts_t_56704351d3"
    if not _by_value:
        local_t2p_l260_14554628c3_0 = local_t2p_l260_14554628c3_0._value if not local_t2p_l260_14554628c3_0._state else local_t2p_l260_14554628c3_0.get()
    global _linked_fn_packages_client_web_src_boot_client_ts_t_56704351d3, unit_51fda80c043a, unit_a28d0c353178, unit_e1a6172a35cc
    if not _linked_fn_packages_client_web_src_boot_client_ts_t_56704351d3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.packages.client.web.src.boot_client_bc70d6baf0.functions import part_7 as unit_e1a6172a35cc
        _linked_fn_packages_client_web_src_boot_client_ts_t_56704351d3 = True
    try:
        value_2 = local_t2p_l260_14554628c3_0
        value_3 = local_t2p_l260_14554628c3_0
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_3, "@t2:async:5342:5347:result", True)
        value_5 = local_t2p_l260_14554628c3_0
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_5, "@t2:async:5334:5342:head", True)
        value_7 = local_t2p_l260_14554628c3_0
        value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_7, "@t2:async:5342:5347:property", True)
        value_9 = local_t2p_l260_14554628c3_0
        value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncArguments_7973____2cfd68f65b(state, value_9, "@t2:async:5347:5403:arguments", True)
        value_11 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_4, value_6, value_8, value_10, True)
        value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncTemp_7517____62f75387a0(state, value_2, "@t2:async:5347:5403:result", value_11, True)
        value_13 = local_t2p_l260_14554628c3_0
        def value_14():
            def invoke(argument0):
                return unit_e1a6172a35cc.fn_packages_client_web_src_boot_client_ts_t_e4db393d31(state, _Cell(argument0))
            def clone():
                return value_14()
            return _Function(unit_e1a6172a35cc.fn_packages_client_web_src_boot_client_ts_t_e4db393d31, invoke, clone, state._function_code(unit_e1a6172a35cc.fn_packages_client_web_src_boot_client_ts_t_e4db393d31), (state, ))
        value_15 = value_14()
        value_16 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_13, value_15, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_boot_client_ts_t_55db8211d1 = False
def fn_packages_client_web_src_boot_client_ts_t_55db8211d1(state, local_t2p_l277_0aa4415d08_0, _by_value=False) -> None:
    "Generated function: fn_packages_client_web_src_boot_client_ts_t_55db8211d1"
    if not _by_value:
        local_t2p_l277_0aa4415d08_0 = local_t2p_l277_0aa4415d08_0._value if not local_t2p_l277_0aa4415d08_0._state else local_t2p_l277_0aa4415d08_0.get()
    global _linked_fn_packages_client_web_src_boot_client_ts_t_55db8211d1, unit_a28d0c353178, unit_e1a6172a35cc
    if not _linked_fn_packages_client_web_src_boot_client_ts_t_55db8211d1:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.packages.client.web.src.boot_client_bc70d6baf0.functions import part_7 as unit_e1a6172a35cc
        _linked_fn_packages_client_web_src_boot_client_ts_t_55db8211d1 = True
    try:
        value_2 = local_t2p_l277_0aa4415d08_0
        value_3 = local_t2p_l277_0aa4415d08_0
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_3, "failures_4483", True)
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncTemp_7517____62f75387a0(state, value_2, "@t2:async:5334:5342:head", value_4, True)
        value_6 = local_t2p_l277_0aa4415d08_0
        def value_7():
            def invoke(argument0):
                return unit_e1a6172a35cc.fn_packages_client_web_src_boot_client_ts_t_a7e8c92581(state, _Cell(argument0))
            def clone():
                return value_7()
            return _Function(unit_e1a6172a35cc.fn_packages_client_web_src_boot_client_ts_t_a7e8c92581, invoke, clone, state._function_code(unit_e1a6172a35cc.fn_packages_client_web_src_boot_client_ts_t_a7e8c92581), (state, ))
        value_8 = value_7()
        value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_6, value_8, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_boot_client_ts_t_af03f11305 = False
def fn_packages_client_web_src_boot_client_ts_t_af03f11305(state, local_t2p_l303_3e82642130_0, _by_value=False) -> None:
    "Generated function: fn_packages_client_web_src_boot_client_ts_t_af03f11305"
    if not _by_value:
        local_t2p_l303_3e82642130_0 = local_t2p_l303_3e82642130_0._value if not local_t2p_l303_3e82642130_0._state else local_t2p_l303_3e82642130_0.get()
    global _linked_fn_packages_client_web_src_boot_client_ts_t_af03f11305, unit_51fda80c043a, unit_7b3fe7ddb961, unit_a28d0c353178, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_e1a6172a35cc
    if not _linked_fn_packages_client_web_src_boot_client_ts_t_af03f11305:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from harness._translated.units.packages.client.web.src.boot_client_bc70d6baf0.functions import part_7 as unit_e1a6172a35cc
        _linked_fn_packages_client_web_src_boot_client_ts_t_af03f11305 = True
    try:
        value_2 = local_t2p_l303_3e82642130_0
        value_3 = local_t2p_l303_3e82642130_0
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_3, "modules_4330", True)
        local_t2p_l304_f7bf752b09_4 = value_4
        value_6 = local_t2p_l304_f7bf752b09_4
        value_7 = "importError"
        value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_7,))
        value_9 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_6, value_8, True)
        local_t2p_l305_b60955803d_9 = value_9
        value_11 = local_t2p_l304_f7bf752b09_4
        value_12 = local_t2p_l305_b60955803d_9
        value_13 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_11, value_12, True)
        local_t2p_l306_e215249c92_13 = value_13
        value_15 = local_t2p_l306_e215249c92_13
        value_16 = local_t2p_l304_f7bf752b09_4
        value_17 = local_t2p_l305_b60955803d_9
        value_18 = local_t2p_l303_3e82642130_0
        value_19 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_18, "name_4589", True)
        value_20 = _Cell(value_19)
        value_21 = _Vector([value_20], 1)
        local_t2p_l307_165bfd6498_21 = _Cell(value_21)
        value_23 = local_t2p_l307_165bfd6498_21
        value_24 = value_23
        value_25 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_15, value_16, value_17, value_24, True)
        value_26 = value_25
        value_27 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_2, value_26, True)
        value_28 = local_t2p_l303_3e82642130_0
        def value_29():
            def invoke(argument0):
                return unit_e1a6172a35cc.fn_packages_client_web_src_boot_client_ts_t_beb1eeb3d4(state, _Cell(argument0))
            def clone():
                return value_29()
            return _Function(unit_e1a6172a35cc.fn_packages_client_web_src_boot_client_ts_t_beb1eeb3d4, invoke, clone, state._function_code(unit_e1a6172a35cc.fn_packages_client_web_src_boot_client_ts_t_beb1eeb3d4), (state, ))
        value_30 = value_29()
        value_31 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_28, value_30, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_boot_client_ts_t_8dc1f223f0 = False
def fn_packages_client_web_src_boot_client_ts_t_8dc1f223f0(state, local_t2p_l315_124c45f2b1_0, _by_value=False) -> None:
    "Generated function: fn_packages_client_web_src_boot_client_ts_t_8dc1f223f0"
    if not _by_value:
        local_t2p_l315_124c45f2b1_0 = local_t2p_l315_124c45f2b1_0._value if not local_t2p_l315_124c45f2b1_0._state else local_t2p_l315_124c45f2b1_0.get()
    global _linked_fn_packages_client_web_src_boot_client_ts_t_8dc1f223f0, unit_a28d0c353178, unit_f14490d39ac4
    if not _linked_fn_packages_client_web_src_boot_client_ts_t_8dc1f223f0:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.packages.client.web.src.boot_client_bc70d6baf0.functions import part_8 as unit_f14490d39ac4
        _linked_fn_packages_client_web_src_boot_client_ts_t_8dc1f223f0 = True
    try:
        value_2 = local_t2p_l315_124c45f2b1_0
        value_3 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_2, "entry_4546", "entry", False, True)
        value_4 = local_t2p_l315_124c45f2b1_0
        def value_5():
            def invoke(argument0):
                return unit_f14490d39ac4.fn_packages_client_web_src_boot_client_ts_t_9b8562d205(state, _Cell(argument0))
            def clone():
                return value_5()
            return _Function(unit_f14490d39ac4.fn_packages_client_web_src_boot_client_ts_t_9b8562d205, invoke, clone, state._function_code(unit_f14490d39ac4.fn_packages_client_web_src_boot_client_ts_t_9b8562d205), (state, ))
        value_6 = value_5()
        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_4, value_6, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_boot_client_ts_t_ac32463031 = False
def fn_packages_client_web_src_boot_client_ts_t_ac32463031(state, local_t2p_l329_66e44cccec_0, local_t2p_l330_a7a556d2e6_1, local_t2p_l331_04a0b96ad3_2, local_t2p_l332_2e8e5cea2c_3, _by_value=False):
    "Generated function: fn_packages_client_web_src_boot_client_ts_t_ac32463031"
    if not _by_value:
        local_t2p_l332_2e8e5cea2c_3 = local_t2p_l332_2e8e5cea2c_3._value if not local_t2p_l332_2e8e5cea2c_3._state else local_t2p_l332_2e8e5cea2c_3.get()
    global _linked_fn_packages_client_web_src_boot_client_ts_t_ac32463031, unit_51fda80c043a, unit_7b3fe7ddb961, unit_9cf40e83cb9a, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_packages_client_web_src_boot_client_ts_t_ac32463031:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_packages_client_web_src_boot_client_ts_t_ac32463031 = True
    try:
        value_5 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "console", True, True)
        local_t2p_l333_c4a0bbdee7_5 = value_5
        value_7 = local_t2p_l333_c4a0bbdee7_5
        value_8 = "warn"
        value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_8,))
        value_10 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_7, value_9, True)
        local_t2p_l334_b526001ead_10 = value_10
        value_12 = local_t2p_l333_c4a0bbdee7_5
        value_13 = local_t2p_l334_b526001ead_10
        value_14 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_12, value_13, True)
        local_t2p_l335_a902c26e78_14 = value_14
        value_16 = local_t2p_l335_a902c26e78_14
        value_17 = local_t2p_l333_c4a0bbdee7_5
        value_18 = local_t2p_l334_b526001ead_10
        value_19 = local_t2p_l332_2e8e5cea2c_3
        value_20 = _Cell(value_19)
        value_21 = _Vector([value_20], 1)
        local_t2p_l336_38fbb941ca_21 = _Cell(value_21)
        value_23 = local_t2p_l336_38fbb941ca_21
        value_24 = value_23
        value_25 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_16, value_17, value_18, value_24, True)
        value_26 = value_25
        value_27 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_27
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_boot_client_ts_t_a271a4d553 = False
def fn_packages_client_web_src_boot_client_ts_t_a271a4d553(state, local_t2p_l347_8684e3be51_0, _by_value=False) -> None:
    "Generated function: fn_packages_client_web_src_boot_client_ts_t_a271a4d553"
    if not _by_value:
        local_t2p_l347_8684e3be51_0 = local_t2p_l347_8684e3be51_0._value if not local_t2p_l347_8684e3be51_0._state else local_t2p_l347_8684e3be51_0.get()
    global _linked_fn_packages_client_web_src_boot_client_ts_t_a271a4d553, unit_5235196eaa86, unit_a28d0c353178
    if not _linked_fn_packages_client_web_src_boot_client_ts_t_a271a4d553:
        from harness._translated.units.packages.client.web.src.boot_client_bc70d6baf0.functions import part_e as unit_5235196eaa86
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_packages_client_web_src_boot_client_ts_t_a271a4d553 = True
    try:
        value_2 = local_t2p_l347_8684e3be51_0
        value_3 = local_t2p_l347_8684e3be51_0
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_3, "@t2:async:4314:4326:parameterInput", True)
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_2, value_4, True)
        value_6 = local_t2p_l347_8684e3be51_0
        def value_7():
            def invoke(argument0):
                return unit_5235196eaa86.fn_packages_client_web_src_boot_client_ts_t_c66bf81334(state, _Cell(argument0))
            def clone():
                return value_7()
            return _Function(unit_5235196eaa86.fn_packages_client_web_src_boot_client_ts_t_c66bf81334, invoke, clone, state._function_code(unit_5235196eaa86.fn_packages_client_web_src_boot_client_ts_t_c66bf81334), (state, ))
        value_8 = value_7()
        value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_6, value_8, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_boot_client_ts_t_5ac72dc59f = False
def fn_packages_client_web_src_boot_client_ts_t_5ac72dc59f(state, local_t2p_l365_dc11485d25_0, _by_value=False) -> None:
    "Generated function: fn_packages_client_web_src_boot_client_ts_t_5ac72dc59f"
    if not _by_value:
        local_t2p_l365_dc11485d25_0 = local_t2p_l365_dc11485d25_0._value if not local_t2p_l365_dc11485d25_0._state else local_t2p_l365_dc11485d25_0.get()
    global _linked_fn_packages_client_web_src_boot_client_ts_t_5ac72dc59f, unit_38893bb4b46f, unit_888e6706d892, unit_a28d0c353178
    if not _linked_fn_packages_client_web_src_boot_client_ts_t_5ac72dc59f:
        from harness._translated.units.packages.client.web.src.boot_client_bc70d6baf0.functions import part_c as unit_38893bb4b46f
        from harness._translated.units.packages.client.web.src.boot_client_bc70d6baf0.functions import part_b as unit_888e6706d892
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_packages_client_web_src_boot_client_ts_t_5ac72dc59f = True
    try:
        value_2 = local_t2p_l365_dc11485d25_0
        def value_3():
            def invoke(argument0):
                return unit_888e6706d892.fn_packages_client_web_src_boot_client_ts_t_374d1dfc07(state, _Cell(argument0))
            def clone():
                return value_3()
            return _Function(unit_888e6706d892.fn_packages_client_web_src_boot_client_ts_t_374d1dfc07, invoke, clone, state._function_code(unit_888e6706d892.fn_packages_client_web_src_boot_client_ts_t_374d1dfc07), (state, ))
        value_4 = value_3()
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncPushCatch_20221___53d7919f0e(state, value_2, value_4, True)
        value_6 = local_t2p_l365_dc11485d25_0
        def value_7():
            def invoke(argument0):
                return unit_38893bb4b46f.fn_packages_client_web_src_boot_client_ts_t_6a7f39ae39(state, _Cell(argument0))
            def clone():
                return value_7()
            return _Function(unit_38893bb4b46f.fn_packages_client_web_src_boot_client_ts_t_6a7f39ae39, invoke, clone, state._function_code(unit_38893bb4b46f.fn_packages_client_web_src_boot_client_ts_t_6a7f39ae39), (state, ))
        value_8 = value_7()
        value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_6, value_8, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_boot_client_ts_t_413b96212d = False
def fn_packages_client_web_src_boot_client_ts_t_413b96212d(state):
    "Generated function: fn_packages_client_web_src_boot_client_ts_t_413b96212d"
    global _linked_fn_packages_client_web_src_boot_client_ts_t_413b96212d, unit_232313f05355, unit_6c5cccf173a0
    if not _linked_fn_packages_client_web_src_boot_client_ts_t_413b96212d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from harness._translated.units.packages.client.web.src.boot_client_bc70d6baf0.functions import part_2 as unit_6c5cccf173a0
        _linked_fn_packages_client_web_src_boot_client_ts_t_413b96212d = True
    try:
        def value_1():
            def invoke(argument0, argument1):
                return unit_6c5cccf173a0.fn_packages_client_web_src_boot_client_ts_b_8b453c0934(state, _Cell(argument0), _Cell(argument1))
            def clone():
                return value_1()
            return _Function(unit_6c5cccf173a0.fn_packages_client_web_src_boot_client_ts_b_8b453c0934, invoke, clone, state._function_code(unit_6c5cccf173a0.fn_packages_client_web_src_boot_client_ts_b_8b453c0934), (state, ))
        value_2 = value_1()
        value_3 = unit_232313f05355.fn_t2p_rt_core_ts_jsModuleAsyncFunction_723_586993a5d2(state, "packages_client_web_src_boot_client_ts:2422", "bootClient", 1.0, value_2, True)
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_boot_client_ts_r_8286db7981 = False
def fn_packages_client_web_src_boot_client_ts_r_8286db7981(state):
    "Generated function: fn_packages_client_web_src_boot_client_ts_r_8286db7981"
    global _linked_fn_packages_client_web_src_boot_client_ts_r_8286db7981, unit_fa6768f26563
    if not _linked_fn_packages_client_web_src_boot_client_ts_r_8286db7981:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_web_src_boot_client_ts_r_8286db7981 = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "requiredClientEntryNames", False, True)
        return value_1
        return None
    except _Return as returned:
        return returned.value
