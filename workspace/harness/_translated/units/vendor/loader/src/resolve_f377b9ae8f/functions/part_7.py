# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_loader_src_resolve_ts_t2p_module__55278d54d9 = False
def fn_vendor_loader_src_resolve_ts_t2p_module__55278d54d9(state):
    "Generated function: fn_vendor_loader_src_resolve_ts_t2p_module__55278d54d9"
    global _linked_fn_vendor_loader_src_resolve_ts_t2p_module__55278d54d9, unit_fed040b8f04d
    if not _linked_fn_vendor_loader_src_resolve_ts_t2p_module__55278d54d9:
        from harness._translated.units.compiler import vite_external_9aeb8d59b4d483ca6298e9a450fbf37dfd2b4c63990135ab1d040d76314087ec_c585472cee as unit_fed040b8f04d
        _linked_fn_vendor_loader_src_resolve_ts_t2p_module__55278d54d9 = True
    try:
        value_1 = state.global____vite_external_9aeb8d59b4d483ca6298e9a_a38878e1ee
        value_1 = value_1._value if not value_1._state else value_1.get()
        value_2 = _Cell(value_1)
        value_3 = state.global____vite_external_9aeb8d59b4d483ca6298e9a_a38878e1ee
        value_3 = value_3._value if not value_3._state else value_3.get()
        value_4 = _Cell(value_3)
        value_5 = state.global____vite_external_9aeb8d59b4d483ca6298e9a_a38878e1ee
        value_5 = value_5._value if not value_5._state else value_5.get()
        value_6 = _Cell(value_5)
        value_7 = state.global____vite_external_9aeb8d59b4d483ca6298e9a_a38878e1ee
        value_7 = value_7._value if not value_7._state else value_7.get()
        value_8 = _Cell(value_7)
        value_9 = state.global____vite_external_9aeb8d59b4d483ca6298e9a_a38878e1ee
        value_9 = value_9._value if not value_9._state else value_9.get()
        value_10 = _Cell(value_9)
        value_11 = _Vector([value_2, value_4, value_6, value_8, value_10], 5)
        local_t2p_l60_9f8a8b22eb_11 = _Cell(value_11)
        value_13 = local_t2p_l60_9f8a8b22eb_11
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_resolve_ts_t2p_module__cd2dd1c726 = False
def fn_vendor_loader_src_resolve_ts_t2p_module__cd2dd1c726(state):
    "Generated function: fn_vendor_loader_src_resolve_ts_t2p_module__cd2dd1c726"
    global _linked_fn_vendor_loader_src_resolve_ts_t2p_module__cd2dd1c726, unit_50f65670d49d, unit_5f1acd6a945c
    if not _linked_fn_vendor_loader_src_resolve_ts_t2p_module__cd2dd1c726:
        from harness._translated.units.vendor.loader.src.resolve_f377b9ae8f.functions import part_3 as unit_50f65670d49d
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        _linked_fn_vendor_loader_src_resolve_ts_t2p_module__cd2dd1c726 = True
    try:
        def value_1():
            def invoke():
                return unit_50f65670d49d.fn_vendor_loader_src_resolve_ts_t2p_module__2af57775d0(state)
            def clone():
                return value_1()
            return _Function(unit_50f65670d49d.fn_vendor_loader_src_resolve_ts_t2p_module__2af57775d0, invoke, clone, state._function_code(unit_50f65670d49d.fn_vendor_loader_src_resolve_ts_t2p_module__2af57775d0), (state, ))
        value_2 = value_1()
        value_3 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, "default", "node:fs", value_2, True)
        value_4 = _Cell(value_3)
        def value_5():
            def invoke():
                return unit_50f65670d49d.fn_vendor_loader_src_resolve_ts_t2p_module__2af57775d0(state)
            def clone():
                return value_5()
            return _Function(unit_50f65670d49d.fn_vendor_loader_src_resolve_ts_t2p_module__2af57775d0, invoke, clone, state._function_code(unit_50f65670d49d.fn_vendor_loader_src_resolve_ts_t2p_module__2af57775d0), (state, ))
        value_6 = value_5()
        value_7 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, "default", "node:fs/promises", value_6, True)
        value_8 = _Cell(value_7)
        def value_9():
            def invoke():
                return unit_50f65670d49d.fn_vendor_loader_src_resolve_ts_t2p_module__2af57775d0(state)
            def clone():
                return value_9()
            return _Function(unit_50f65670d49d.fn_vendor_loader_src_resolve_ts_t2p_module__2af57775d0, invoke, clone, state._function_code(unit_50f65670d49d.fn_vendor_loader_src_resolve_ts_t2p_module__2af57775d0), (state, ))
        value_10 = value_9()
        value_11 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, "default", "node:path", value_10, True)
        value_12 = _Cell(value_11)
        def value_13():
            def invoke():
                return unit_50f65670d49d.fn_vendor_loader_src_resolve_ts_t2p_module__2af57775d0(state)
            def clone():
                return value_13()
            return _Function(unit_50f65670d49d.fn_vendor_loader_src_resolve_ts_t2p_module__2af57775d0, invoke, clone, state._function_code(unit_50f65670d49d.fn_vendor_loader_src_resolve_ts_t2p_module__2af57775d0), (state, ))
        value_14 = value_13()
        value_15 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, "default", "node:timers/promises", value_14, True)
        value_16 = _Cell(value_15)
        def value_17():
            def invoke():
                return unit_50f65670d49d.fn_vendor_loader_src_resolve_ts_t2p_module__2af57775d0(state)
            def clone():
                return value_17()
            return _Function(unit_50f65670d49d.fn_vendor_loader_src_resolve_ts_t2p_module__2af57775d0, invoke, clone, state._function_code(unit_50f65670d49d.fn_vendor_loader_src_resolve_ts_t2p_module__2af57775d0), (state, ))
        value_18 = value_17()
        value_19 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, "default", "node:url", value_18, True)
        value_20 = _Cell(value_19)
        value_21 = _Vector([value_4, value_8, value_12, value_16, value_20], 5)
        local_t2p_l62_b3013a9588_21 = _Cell(value_21)
        value_23 = local_t2p_l62_b3013a9588_21
        return value_23
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_resolve_ts_t2p_async_1_f6cd31442d = False
def fn_vendor_loader_src_resolve_ts_t2p_async_1_f6cd31442d(state, local_t2p_l79_e582939d8a_0, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_resolve_ts_t2p_async_1_f6cd31442d"
    if not _by_value:
        local_t2p_l79_e582939d8a_0 = local_t2p_l79_e582939d8a_0._value if not local_t2p_l79_e582939d8a_0._state else local_t2p_l79_e582939d8a_0.get()
    global _linked_fn_vendor_loader_src_resolve_ts_t2p_async_1_f6cd31442d, unit_7dcb9486d749, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_resolve_ts_t2p_async_1_f6cd31442d:
        from harness._translated.units.vendor.loader.src.resolve_f377b9ae8f.functions import part_0 as unit_7dcb9486d749
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_resolve_ts_t2p_async_1_f6cd31442d = True
    try:
        value_2 = local_t2p_l79_e582939d8a_0
        def value_3():
            def invoke(argument0):
                return unit_7dcb9486d749.fn_vendor_loader_src_resolve_ts_t2p_async_1_628a2ad700(state, _Cell(argument0))
            def clone():
                return value_3()
            return _Function(unit_7dcb9486d749.fn_vendor_loader_src_resolve_ts_t2p_async_1_628a2ad700, invoke, clone, state._function_code(unit_7dcb9486d749.fn_vendor_loader_src_resolve_ts_t2p_async_1_628a2ad700), (state, ))
        value_4 = value_3()
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncLeave_14039____2c311d4235(state, value_2, value_4, 0.0, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_resolve_ts_t2p_async_1_e5b6e124ee = False
def fn_vendor_loader_src_resolve_ts_t2p_async_1_e5b6e124ee(state, local_t2p_l81_ac80d6242e_0, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_resolve_ts_t2p_async_1_e5b6e124ee"
    if not _by_value:
        local_t2p_l81_ac80d6242e_0 = local_t2p_l81_ac80d6242e_0._value if not local_t2p_l81_ac80d6242e_0._state else local_t2p_l81_ac80d6242e_0.get()
    global _linked_fn_vendor_loader_src_resolve_ts_t2p_async_1_e5b6e124ee, unit_7dcb9486d749, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_resolve_ts_t2p_async_1_e5b6e124ee:
        from harness._translated.units.vendor.loader.src.resolve_f377b9ae8f.functions import part_0 as unit_7dcb9486d749
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_resolve_ts_t2p_async_1_e5b6e124ee = True
    try:
        value_2 = local_t2p_l81_ac80d6242e_0
        value_3 = local_t2p_l81_ac80d6242e_0
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_3, "error_2459", True)
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_2, value_4, True)
        value_6 = local_t2p_l81_ac80d6242e_0
        def value_7():
            def invoke(argument0):
                return unit_7dcb9486d749.fn_vendor_loader_src_resolve_ts_t2p_async_1_86886a67e0(state, _Cell(argument0))
            def clone():
                return value_7()
            return _Function(unit_7dcb9486d749.fn_vendor_loader_src_resolve_ts_t2p_async_1_86886a67e0, invoke, clone, state._function_code(unit_7dcb9486d749.fn_vendor_loader_src_resolve_ts_t2p_async_1_86886a67e0), (state, ))
        value_8 = value_7()
        value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_6, value_8, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_resolve_ts_t2p_async_2_405b2f281e = False
def fn_vendor_loader_src_resolve_ts_t2p_async_2_405b2f281e(state, local_t2p_l169_cfb1510321_0, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_resolve_ts_t2p_async_2_405b2f281e"
    if not _by_value:
        local_t2p_l169_cfb1510321_0 = local_t2p_l169_cfb1510321_0._value if not local_t2p_l169_cfb1510321_0._state else local_t2p_l169_cfb1510321_0.get()
    global _linked_fn_vendor_loader_src_resolve_ts_t2p_async_2_405b2f281e, unit_46acd96066bc, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_resolve_ts_t2p_async_2_405b2f281e:
        from harness._translated.units.vendor.loader.src.resolve_f377b9ae8f.functions import part_9 as unit_46acd96066bc
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_resolve_ts_t2p_async_2_405b2f281e = True
    try:
        value_2 = local_t2p_l169_cfb1510321_0
        value_3 = local_t2p_l169_cfb1510321_0
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_3, True)
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncTemp_7517____62f75387a0(state, value_2, "@t2:async:3211:3255:head", value_4, True)
        value_6 = local_t2p_l169_cfb1510321_0
        def value_7():
            def invoke(argument0):
                return unit_46acd96066bc.fn_vendor_loader_src_resolve_ts_t2p_async_2_089c756d60(state, _Cell(argument0))
            def clone():
                return value_7()
            return _Function(unit_46acd96066bc.fn_vendor_loader_src_resolve_ts_t2p_async_2_089c756d60, invoke, clone, state._function_code(unit_46acd96066bc.fn_vendor_loader_src_resolve_ts_t2p_async_2_089c756d60), (state, ))
        value_8 = value_7()
        value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_6, value_8, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_resolve_ts_t2p_async_2_a120b63c74 = False
def fn_vendor_loader_src_resolve_ts_t2p_async_2_a120b63c74(state, local_t2p_l187_a8ac76b31e_0, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_resolve_ts_t2p_async_2_a120b63c74"
    if not _by_value:
        local_t2p_l187_a8ac76b31e_0 = local_t2p_l187_a8ac76b31e_0._value if not local_t2p_l187_a8ac76b31e_0._state else local_t2p_l187_a8ac76b31e_0.get()
    global _linked_fn_vendor_loader_src_resolve_ts_t2p_async_2_a120b63c74, unit_8bf36bae8f24, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_resolve_ts_t2p_async_2_a120b63c74:
        from harness._translated.units.vendor.loader.src.resolve_f377b9ae8f.functions import part_b as unit_8bf36bae8f24
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_resolve_ts_t2p_async_2_a120b63c74 = True
    try:
        value_2 = local_t2p_l187_a8ac76b31e_0
        value_3 = local_t2p_l187_a8ac76b31e_0
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_3, True)
        def value_5():
            def invoke(argument0):
                return unit_8bf36bae8f24.fn_vendor_loader_src_resolve_ts_t2p_async_2_4a67a53972(state, _Cell(argument0))
            def clone():
                return value_5()
            return _Function(unit_8bf36bae8f24.fn_vendor_loader_src_resolve_ts_t2p_async_2_4a67a53972, invoke, clone, state._function_code(unit_8bf36bae8f24.fn_vendor_loader_src_resolve_ts_t2p_async_2_4a67a53972), (state, ))
        value_6 = value_5()
        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncAwait_22052____83b990f849(state, value_2, value_4, value_6, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_resolve_ts_t2p_async_2_b7618f8fee = False
def fn_vendor_loader_src_resolve_ts_t2p_async_2_b7618f8fee(state, local_t2p_l196_c7afb23433_0, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_resolve_ts_t2p_async_2_b7618f8fee"
    if not _by_value:
        local_t2p_l196_c7afb23433_0 = local_t2p_l196_c7afb23433_0._value if not local_t2p_l196_c7afb23433_0._state else local_t2p_l196_c7afb23433_0.get()
    global _linked_fn_vendor_loader_src_resolve_ts_t2p_async_2_b7618f8fee, unit_5301c8d9a58b, unit_a28d0c353178, unit_f27a6b9cd6f7
    if not _linked_fn_vendor_loader_src_resolve_ts_t2p_async_2_b7618f8fee:
        from harness._translated.units.vendor.loader.src.resolve_f377b9ae8f.functions import part_c as unit_5301c8d9a58b
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_vendor_loader_src_resolve_ts_t2p_async_2_b7618f8fee = True
    try:
        value_2 = local_t2p_l196_c7afb23433_0
        value_3 = local_t2p_l196_c7afb23433_0
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_3, "@t2:async:2904:2919:arrayPattern", True)
        value_5 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsDestructureGet_401980___579aabc087(state, value_4, 1.0, True)
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_2, value_5, True)
        value_7 = local_t2p_l196_c7afb23433_0
        def value_8():
            def invoke(argument0):
                return unit_5301c8d9a58b.fn_vendor_loader_src_resolve_ts_t2p_async_2_85b4da5218(state, _Cell(argument0))
            def clone():
                return value_8()
            return _Function(unit_5301c8d9a58b.fn_vendor_loader_src_resolve_ts_t2p_async_2_85b4da5218, invoke, clone, state._function_code(unit_5301c8d9a58b.fn_vendor_loader_src_resolve_ts_t2p_async_2_85b4da5218), (state, ))
        value_9 = value_8()
        value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_7, value_9, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_resolve_ts_t2p_async_3_0c39ec20c5 = False
def fn_vendor_loader_src_resolve_ts_t2p_async_3_0c39ec20c5(state, local_t2p_l235_26c22d455c_0, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_resolve_ts_t2p_async_3_0c39ec20c5"
    if not _by_value:
        local_t2p_l235_26c22d455c_0 = local_t2p_l235_26c22d455c_0._value if not local_t2p_l235_26c22d455c_0._state else local_t2p_l235_26c22d455c_0.get()
    global _linked_fn_vendor_loader_src_resolve_ts_t2p_async_3_0c39ec20c5, unit_a28d0c353178, unit_bc0d81d1db26
    if not _linked_fn_vendor_loader_src_resolve_ts_t2p_async_3_0c39ec20c5:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.vendor.loader.src.resolve_f377b9ae8f.functions import part_4 as unit_bc0d81d1db26
        _linked_fn_vendor_loader_src_resolve_ts_t2p_async_3_0c39ec20c5 = True
    try:
        value_2 = local_t2p_l235_26c22d455c_0
        value_3 = local_t2p_l235_26c22d455c_0
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_3, True)
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_2, "resolve_3702", value_4, True)
        value_6 = local_t2p_l235_26c22d455c_0
        def value_7():
            def invoke(argument0):
                return unit_bc0d81d1db26.fn_vendor_loader_src_resolve_ts_t2p_async_3_514dc39ec4(state, _Cell(argument0))
            def clone():
                return value_7()
            return _Function(unit_bc0d81d1db26.fn_vendor_loader_src_resolve_ts_t2p_async_3_514dc39ec4, invoke, clone, state._function_code(unit_bc0d81d1db26.fn_vendor_loader_src_resolve_ts_t2p_async_3_514dc39ec4), (state, ))
        value_8 = value_7()
        value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_6, value_8, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_resolve_ts_HELPER_FILE_048a785a0d = False
def fn_vendor_loader_src_resolve_ts_HELPER_FILE_048a785a0d(state):
    "Generated function: fn_vendor_loader_src_resolve_ts_HELPER_FILE_048a785a0d"
    global _linked_fn_vendor_loader_src_resolve_ts_HELPER_FILE_048a785a0d, unit_fa6768f26563
    if not _linked_fn_vendor_loader_src_resolve_ts_HELPER_FILE_048a785a0d:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_loader_src_resolve_ts_HELPER_FILE_048a785a0d = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "HELPER_FILES", False, True)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_resolve_ts__initializa_75d1c641da = False
def fn_vendor_loader_src_resolve_ts__initializa_75d1c641da(state) -> None:
    "Generated function: fn_vendor_loader_src_resolve_ts__initializa_75d1c641da"
    global _linked_fn_vendor_loader_src_resolve_ts__initializa_75d1c641da, unit_6054ff1ac67d
    if not _linked_fn_vendor_loader_src_resolve_ts__initializa_75d1c641da:
        from harness._translated.units.vendor.loader.src.resolve_f377b9ae8f.functions import part_1 as unit_6054ff1ac67d
        _linked_fn_vendor_loader_src_resolve_ts__initializa_75d1c641da = True
    try:
        value_1 = unit_6054ff1ac67d.fn_vendor_loader_src_resolve_ts__initializa_3e147b1417(state)
        return value_1
        return None
    except _Return as returned:
        return returned.value
