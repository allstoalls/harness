# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zod._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zod import _values as _storage
_linked_fn____npm_cache_packages_e149b34141797f1bdf_d62fc4125b = False
def fn____npm_cache_packages_e149b34141797f1bdf_d62fc4125b(state, local_t2p_l171_a234491217_0, local_t2p_l172_329f1406cf_1, local_t2p_l173_06567c6827_2, local_t2p_l174_40543aba3e_3, local_t2p_l175_9a4619eb6b_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_d62fc4125b"
    if not _by_value:
        local_t2p_l171_a234491217_0 = local_t2p_l171_a234491217_0._value if not local_t2p_l171_a234491217_0._state else local_t2p_l171_a234491217_0.get()
        local_t2p_l172_329f1406cf_1 = local_t2p_l172_329f1406cf_1._value if not local_t2p_l172_329f1406cf_1._state else local_t2p_l172_329f1406cf_1.get()
        local_t2p_l173_06567c6827_2 = local_t2p_l173_06567c6827_2._value if not local_t2p_l173_06567c6827_2._state else local_t2p_l173_06567c6827_2.get()
        local_t2p_l175_9a4619eb6b_4 = local_t2p_l175_9a4619eb6b_4._value if not local_t2p_l175_9a4619eb6b_4._state else local_t2p_l175_9a4619eb6b_4.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_d62fc4125b, unit_7455f6605e30
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_d62fc4125b:
        from pcc_npm_zod.units.v4.core.memoizer_1af7200af7.functions import part_a as unit_7455f6605e30
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_d62fc4125b = True
    try:
        value_6 = local_t2p_l171_a234491217_0
        value_7 = local_t2p_l173_06567c6827_2
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l172_329f1406cf_1
        value_10 = local_t2p_l175_9a4619eb6b_4
        value_11 = unit_7455f6605e30.fn____npm_cache_packages_e149b34141797f1bdf_6d94ddd4a0(state, value_6, value_8, value_9, value_10, True)
        return value_11
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_df8ba44224 = False
def fn____npm_cache_packages_e149b34141797f1bdf_df8ba44224(state, local_t2p_l344_14dfc5db96_0, local_t2p_l345_3f7dd99a61_1, local_t2p_l346_6915abd1f2_2, local_t2p_l347_8684e3be51_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_df8ba44224"
    if not _by_value:
        local_t2p_l344_14dfc5db96_0 = local_t2p_l344_14dfc5db96_0._value if not local_t2p_l344_14dfc5db96_0._state else local_t2p_l344_14dfc5db96_0.get()
        local_t2p_l345_3f7dd99a61_1 = local_t2p_l345_3f7dd99a61_1._value if not local_t2p_l345_3f7dd99a61_1._state else local_t2p_l345_3f7dd99a61_1.get()
        local_t2p_l347_8684e3be51_3 = local_t2p_l347_8684e3be51_3._value if not local_t2p_l347_8684e3be51_3._state else local_t2p_l347_8684e3be51_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_df8ba44224, unit_51fda80c043a, unit_9be7310ff9d5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_df8ba44224:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.memoizer_1af7200af7.functions import part_c as unit_9be7310ff9d5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_df8ba44224 = True
    try:
        value_5 = local_t2p_l345_3f7dd99a61_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l347_8684e3be51_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l344_14dfc5db96_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l347_8684e3be51_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l347_8684e3be51_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = unit_9be7310ff9d5.fn____npm_cache_packages_e149b34141797f1bdf_bf5b37beb8(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_a20208ca16 = False
def fn____npm_cache_packages_e149b34141797f1bdf_a20208ca16(state, local_t2p_l352_a99d0414e6_0, local_t2p_l353_e7ab0aad91_1, local_t2p_l354_3cc7795cc5_2, local_t2p_l355_f589554cb5_3, local_t2p_l356_bd67c8ae33_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_a20208ca16"
    if not _by_value:
        local_t2p_l352_a99d0414e6_0 = local_t2p_l352_a99d0414e6_0._value if not local_t2p_l352_a99d0414e6_0._state else local_t2p_l352_a99d0414e6_0.get()
        local_t2p_l356_bd67c8ae33_4 = local_t2p_l356_bd67c8ae33_4._value if not local_t2p_l356_bd67c8ae33_4._state else local_t2p_l356_bd67c8ae33_4.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_a20208ca16, unit_4d89f1d7a209, unit_5ab74dba4ee6, unit_73e301235121, unit_8b34cb6ffd73, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_a20208ca16:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_npm_zod.units.v4.core.memoizer_1af7200af7.functions import part_1 as unit_5ab74dba4ee6
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_npm_zod.units.v4.core import memoizer_1af7200af7 as unit_8b34cb6ffd73
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_a20208ca16 = True
    try:
        value_6 = local_t2p_l352_a99d0414e6_0
        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_6, True)
        value_8 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_7, True)
        if value_8:
            value_9 = local_t2p_l352_a99d0414e6_0
            value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_9, True)
            local_t2p_l357_942e417ea2_10 = value_10
            value_12 = "issues"
            value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_12,))
            local_t2p_l358_0a0b7adb78_13 = value_13
            value_15 = local_t2p_l356_bd67c8ae33_4
            value_16 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_15, "issues", True)
            value_17 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_16, "length", True)
            value_18 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_17, True)
            if value_18:
                def value_20():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_5ab74dba4ee6.fn____npm_cache_packages_e149b34141797f1bdf_5720b69d24(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_20()
                    return _Function(unit_5ab74dba4ee6.fn____npm_cache_packages_e149b34141797f1bdf_5720b69d24, invoke, clone, state._function_code(unit_5ab74dba4ee6.fn____npm_cache_packages_e149b34141797f1bdf_5720b69d24), (state, ))
                value_21 = value_20()
                value_22 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_memoizer_js:574", "cloneIssues", 1.0, "function cloneIssues(issues) {\n    return issues.map((iss) => (iss.path ? { ...iss, path: iss.path.slice() } : { ...iss }));\n}", True, True, value_21, True)
                value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                value_24 = local_t2p_l356_bd67c8ae33_4
                value_25 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_24, "issues", True)
                value_26 = _Cell(value_25)
                value_27 = _Vector([value_26], 1)
                local_t2p_l359_4d42653e51_27 = _Cell(value_27)
                value_29 = local_t2p_l359_4d42653e51_27
                value_30 = value_29
                value_31 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_22, value_23, value_30, "cloneIssues", True, True)
                value_19 = value_31
            else:
                value_32 = state.global____npm_cache_packages_e149b34141797f1bdf_8bfef3d2e9
                value_32 = value_32._value if not value_32._state else value_32.get()
                value_33 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_32, "NO_ISSUES", True)
                value_19 = value_33
            local_t2p_l360_0fb3d2e78f_33 = value_19
            value_35 = local_t2p_l357_942e417ea2_10
            value_36 = local_t2p_l358_0a0b7adb78_13
            value_37 = local_t2p_l360_0fb3d2e78f_33
            value_38 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_35, value_36, value_37, True, True)
            value_39 = local_t2p_l360_0fb3d2e78f_33
            value_40 = value_39
            value_41 = value_40
        else:
            pass
        value_42 = local_t2p_l356_bd67c8ae33_4
        return value_42
        value_43 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_43
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_bc34ad3ff6 = False
def fn____npm_cache_packages_e149b34141797f1bdf_bc34ad3ff6(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_bc34ad3ff6"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_bc34ad3ff6, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_bc34ad3ff6:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_bc34ad3ff6 = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "NO_ISSUES", False, True)
        return value_1
        return None
    except _Return as returned:
        return returned.value
