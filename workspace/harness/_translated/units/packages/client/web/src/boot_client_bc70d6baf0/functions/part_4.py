# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_packages_client_web_src_boot_client_ts_t_37dce35df4 = False
def fn_packages_client_web_src_boot_client_ts_t_37dce35df4(state, local_t2p_l24_80c640f929_0, _by_value=False) -> None:
    "Generated function: fn_packages_client_web_src_boot_client_ts_t_37dce35df4"
    if not _by_value:
        local_t2p_l24_80c640f929_0 = local_t2p_l24_80c640f929_0._value if not local_t2p_l24_80c640f929_0._state else local_t2p_l24_80c640f929_0.get()
    global _linked_fn_packages_client_web_src_boot_client_ts_t_37dce35df4, unit_232313f05355, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_e1a6172a35cc, unit_e5795a3a2abf
    if not _linked_fn_packages_client_web_src_boot_client_ts_t_37dce35df4:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from harness._translated.units.packages.client.web.src.boot_client_bc70d6baf0.functions import part_7 as unit_e1a6172a35cc
        from harness._translated.units.packages.client.web.src.boot_client_bc70d6baf0.functions import part_0 as unit_e5795a3a2abf
        _linked_fn_packages_client_web_src_boot_client_ts_t_37dce35df4 = True
    try:
        value_2 = local_t2p_l24_80c640f929_0
        def value_3():
            def invoke(argument0, argument1):
                return unit_e5795a3a2abf.fn_packages_client_web_src_boot_client_ts_a_d734f4853a(state, _Cell(argument0), _Cell(argument1))
            def clone():
                return value_3()
            return _Function(unit_e5795a3a2abf.fn_packages_client_web_src_boot_client_ts_a_d734f4853a, invoke, clone, state._function_code(unit_e5795a3a2abf.fn_packages_client_web_src_boot_client_ts_a_d734f4853a), (state, ))
        value_4 = value_3()
        value_5 = unit_232313f05355.fn_t2p_rt_core_ts_jsModuleAsyncFunction_723_586993a5d2(state, "packages_client_web_src_boot_client_ts:4291", "assertEntriesActive", 2.0, value_4, True)
        value_6 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_7 = local_t2p_l24_80c640f929_0
        value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_7, "ctx_2488", True)
        value_9 = _Cell(value_8)
        value_10 = local_t2p_l24_80c640f929_0
        value_11 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_10, "options_2433", True)
        value_12 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_11, "modules", True)
        value_13 = _Cell(value_12)
        value_14 = _Vector([value_9, value_13], 2)
        local_t2p_l25_e68f9c066f_14 = _Cell(value_14)
        value_16 = local_t2p_l25_e68f9c066f_14
        value_17 = value_16
        value_18 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_5, value_6, value_17, "assertEntriesActive", True, True)
        value_19 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_2, value_18, True)
        value_20 = local_t2p_l24_80c640f929_0
        def value_21():
            def invoke(argument0):
                return unit_e1a6172a35cc.fn_packages_client_web_src_boot_client_ts_t_0300fc8ff8(state, _Cell(argument0))
            def clone():
                return value_21()
            return _Function(unit_e1a6172a35cc.fn_packages_client_web_src_boot_client_ts_t_0300fc8ff8, invoke, clone, state._function_code(unit_e1a6172a35cc.fn_packages_client_web_src_boot_client_ts_t_0300fc8ff8), (state, ))
        value_22 = value_21()
        value_23 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_20, value_22, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_boot_client_ts_t_aaab782eeb = False
def fn_packages_client_web_src_boot_client_ts_t_aaab782eeb(state, local_t2p_l121_e79894b9e9_0, _by_value=False) -> None:
    "Generated function: fn_packages_client_web_src_boot_client_ts_t_aaab782eeb"
    if not _by_value:
        local_t2p_l121_e79894b9e9_0 = local_t2p_l121_e79894b9e9_0._value if not local_t2p_l121_e79894b9e9_0._state else local_t2p_l121_e79894b9e9_0.get()
    global _linked_fn_packages_client_web_src_boot_client_ts_t_aaab782eeb, unit_a28d0c353178, unit_e1a6172a35cc
    if not _linked_fn_packages_client_web_src_boot_client_ts_t_aaab782eeb:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.packages.client.web.src.boot_client_bc70d6baf0.functions import part_7 as unit_e1a6172a35cc
        _linked_fn_packages_client_web_src_boot_client_ts_t_aaab782eeb = True
    try:
        value_2 = local_t2p_l121_e79894b9e9_0
        value_3 = local_t2p_l121_e79894b9e9_0
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_3, "options_2433", True)
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_2, value_4, True)
        value_6 = local_t2p_l121_e79894b9e9_0
        def value_7():
            def invoke(argument0):
                return unit_e1a6172a35cc.fn_packages_client_web_src_boot_client_ts_t_9bad13de9f(state, _Cell(argument0))
            def clone():
                return value_7()
            return _Function(unit_e1a6172a35cc.fn_packages_client_web_src_boot_client_ts_t_9bad13de9f, invoke, clone, state._function_code(unit_e1a6172a35cc.fn_packages_client_web_src_boot_client_ts_t_9bad13de9f), (state, ))
        value_8 = value_7()
        value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_6, value_8, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_boot_client_ts_t_381c23c06d = False
def fn_packages_client_web_src_boot_client_ts_t_381c23c06d(state, local_t2p_l125_dfc203f750_0, _by_value=False) -> None:
    "Generated function: fn_packages_client_web_src_boot_client_ts_t_381c23c06d"
    if not _by_value:
        local_t2p_l125_dfc203f750_0 = local_t2p_l125_dfc203f750_0._value if not local_t2p_l125_dfc203f750_0._state else local_t2p_l125_dfc203f750_0.get()
    global _linked_fn_packages_client_web_src_boot_client_ts_t_381c23c06d, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_packages_client_web_src_boot_client_ts_t_381c23c06d:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_packages_client_web_src_boot_client_ts_t_381c23c06d = True
    try:
        value_2 = local_t2p_l125_dfc203f750_0
        value_3 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReturn_13797____5118ba0995(state, value_2, value_3, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_boot_client_ts_t_52e4130fcf = False
def fn_packages_client_web_src_boot_client_ts_t_52e4130fcf(state, local_t2p_l184_b59a86a168_0, _by_value=False) -> None:
    "Generated function: fn_packages_client_web_src_boot_client_ts_t_52e4130fcf"
    if not _by_value:
        local_t2p_l184_b59a86a168_0 = local_t2p_l184_b59a86a168_0._value if not local_t2p_l184_b59a86a168_0._state else local_t2p_l184_b59a86a168_0.get()
    global _linked_fn_packages_client_web_src_boot_client_ts_t_52e4130fcf, unit_a28d0c353178, unit_e1a6172a35cc
    if not _linked_fn_packages_client_web_src_boot_client_ts_t_52e4130fcf:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.packages.client.web.src.boot_client_bc70d6baf0.functions import part_7 as unit_e1a6172a35cc
        _linked_fn_packages_client_web_src_boot_client_ts_t_52e4130fcf = True
    try:
        value_2 = local_t2p_l184_b59a86a168_0
        value_3 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_2, "lines_5697", "lines", False, True)
        value_4 = local_t2p_l184_b59a86a168_0
        def value_5():
            def invoke(argument0):
                return unit_e1a6172a35cc.fn_packages_client_web_src_boot_client_ts_t_8c73a13d7e(state, _Cell(argument0))
            def clone():
                return value_5()
            return _Function(unit_e1a6172a35cc.fn_packages_client_web_src_boot_client_ts_t_8c73a13d7e, invoke, clone, state._function_code(unit_e1a6172a35cc.fn_packages_client_web_src_boot_client_ts_t_8c73a13d7e), (state, ))
        value_6 = value_5()
        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_4, value_6, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_boot_client_ts_t_58bddf9ca3 = False
def fn_packages_client_web_src_boot_client_ts_t_58bddf9ca3(state, local_t2p_l288_8122bdc4d3_0, _by_value=False) -> None:
    "Generated function: fn_packages_client_web_src_boot_client_ts_t_58bddf9ca3"
    if not _by_value:
        local_t2p_l288_8122bdc4d3_0 = local_t2p_l288_8122bdc4d3_0._value if not local_t2p_l288_8122bdc4d3_0._state else local_t2p_l288_8122bdc4d3_0.get()
    global _linked_fn_packages_client_web_src_boot_client_ts_t_58bddf9ca3, unit_93e4950c2289, unit_a28d0c353178, unit_a3f5c78ce292, unit_ea5f73aae547
    if not _linked_fn_packages_client_web_src_boot_client_ts_t_58bddf9ca3:
        from harness._translated.units.packages.client.web.src.boot_client_bc70d6baf0.functions import part_a as unit_93e4950c2289
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from harness._translated.units.packages.client.web.src.boot_client_bc70d6baf0.functions import part_3 as unit_ea5f73aae547
        _linked_fn_packages_client_web_src_boot_client_ts_t_58bddf9ca3 = True
    try:
        value_2 = local_t2p_l288_8122bdc4d3_0
        value_3 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_2, True)
        value_4 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_3, True)
        if value_4:
            value_5 = local_t2p_l288_8122bdc4d3_0
            def value_6():
                def invoke(argument0):
                    return unit_93e4950c2289.fn_packages_client_web_src_boot_client_ts_t_46a8ca2b69(state, _Cell(argument0))
                def clone():
                    return value_6()
                return _Function(unit_93e4950c2289.fn_packages_client_web_src_boot_client_ts_t_46a8ca2b69, invoke, clone, state._function_code(unit_93e4950c2289.fn_packages_client_web_src_boot_client_ts_t_46a8ca2b69), (state, ))
            value_7 = value_6()
            value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_5, value_7, True)
        else:
            value_9 = local_t2p_l288_8122bdc4d3_0
            def value_10():
                def invoke(argument0):
                    return unit_ea5f73aae547.fn_packages_client_web_src_boot_client_ts_t_b93a80192c(state, _Cell(argument0))
                def clone():
                    return value_10()
                return _Function(unit_ea5f73aae547.fn_packages_client_web_src_boot_client_ts_t_b93a80192c, invoke, clone, state._function_code(unit_ea5f73aae547.fn_packages_client_web_src_boot_client_ts_t_b93a80192c), (state, ))
            value_11 = value_10()
            value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_9, value_11, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_boot_client_ts_t_01e70fa310 = False
def fn_packages_client_web_src_boot_client_ts_t_01e70fa310(state, local_t2p_l290_3751000242_0, _by_value=False) -> None:
    "Generated function: fn_packages_client_web_src_boot_client_ts_t_01e70fa310"
    if not _by_value:
        local_t2p_l290_3751000242_0 = local_t2p_l290_3751000242_0._value if not local_t2p_l290_3751000242_0._state else local_t2p_l290_3751000242_0.get()
    global _linked_fn_packages_client_web_src_boot_client_ts_t_01e70fa310, unit_a28d0c353178, unit_cfff9b7372dd
    if not _linked_fn_packages_client_web_src_boot_client_ts_t_01e70fa310:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.packages.client.web.src.boot_client_bc70d6baf0.functions import part_f as unit_cfff9b7372dd
        _linked_fn_packages_client_web_src_boot_client_ts_t_01e70fa310 = True
    try:
        value_2 = local_t2p_l290_3751000242_0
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

_linked_fn_packages_client_web_src_boot_client_ts_t_afb3874fa9 = False
def fn_packages_client_web_src_boot_client_ts_t_afb3874fa9(state, local_t2p_l358_0a0b7adb78_0, _by_value=False) -> None:
    "Generated function: fn_packages_client_web_src_boot_client_ts_t_afb3874fa9"
    if not _by_value:
        local_t2p_l358_0a0b7adb78_0 = local_t2p_l358_0a0b7adb78_0._value if not local_t2p_l358_0a0b7adb78_0._state else local_t2p_l358_0a0b7adb78_0.get()
    global _linked_fn_packages_client_web_src_boot_client_ts_t_afb3874fa9, unit_71f191ac0b89, unit_a28d0c353178
    if not _linked_fn_packages_client_web_src_boot_client_ts_t_afb3874fa9:
        from harness._translated.units.packages.client.web.src.boot_client_bc70d6baf0.functions import part_1 as unit_71f191ac0b89
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_packages_client_web_src_boot_client_ts_t_afb3874fa9 = True
    try:
        value_2 = local_t2p_l358_0a0b7adb78_0
        value_3 = local_t2p_l358_0a0b7adb78_0
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_3, True)
        def value_5():
            def invoke(argument0):
                return unit_71f191ac0b89.fn_packages_client_web_src_boot_client_ts_t_0d7d665f16(state, _Cell(argument0))
            def clone():
                return value_5()
            return _Function(unit_71f191ac0b89.fn_packages_client_web_src_boot_client_ts_t_0d7d665f16, invoke, clone, state._function_code(unit_71f191ac0b89.fn_packages_client_web_src_boot_client_ts_t_0d7d665f16), (state, ))
        value_6 = value_5()
        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncAwait_22052____83b990f849(state, value_2, value_4, value_6, True)
        return None
    except _Return as returned:
        return returned.value
