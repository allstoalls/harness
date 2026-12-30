# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zod._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zod import _values as _storage
_linked_fn____npm_cache_packages_e149b34141797f1bdf_1ca3a4d8ba = False
def fn____npm_cache_packages_e149b34141797f1bdf_1ca3a4d8ba(state, local_t2p_l505_c54c4e8bce_0, local_t2p_l506_edb8dfdf9f_1, local_t2p_l507_974132fc1e_2, local_t2p_l508_c00033ee7a_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_1ca3a4d8ba"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_1ca3a4d8ba, unit_c1e6fe15c088, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_1ca3a4d8ba:
        from pcc_npm_zod.units.v4.core.json_schema_processors_4f9652e92f.functions import part_1 as unit_c1e6fe15c088
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_1ca3a4d8ba = True
    with state._heap.frame(state, (local_t2p_l505_c54c4e8bce_0, local_t2p_l506_edb8dfdf9f_1, local_t2p_l507_974132fc1e_2, local_t2p_l508_c00033ee7a_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l508_c00033ee7a_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l505_c54c4e8bce_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l506_edb8dfdf9f_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l508_c00033ee7a_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l508_c00033ee7a_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_c1e6fe15c088.fn____npm_cache_packages_e149b34141797f1bdf_8f1d27a328(state, value_6, value_8, value_10, value_15, value_20)
                _stmt_stack[-1].append(value_21)
                _roots.operands[0].append(value_21)
                return value_21
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_970746c636 = False
def fn____npm_cache_packages_e149b34141797f1bdf_970746c636(state, local_t2p_l558_a50ee4c0e6_0, local_t2p_l559_2c535902bc_1, local_t2p_l560_5d6fc149fa_2, local_t2p_l561_b018810c9d_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_970746c636"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_970746c636, unit_c5fed1039dd5, unit_edb8ce5ab22d
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_970746c636:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_npm_zod.units.v4.core.json_schema_processors_4f9652e92f.functions import part_3 as unit_edb8ce5ab22d
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_970746c636 = True
    with state._heap.frame(state, (local_t2p_l558_a50ee4c0e6_0, local_t2p_l559_2c535902bc_1, local_t2p_l560_5d6fc149fa_2, local_t2p_l561_b018810c9d_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l561_b018810c9d_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l558_a50ee4c0e6_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l559_2c535902bc_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l561_b018810c9d_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l561_b018810c9d_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_edb8ce5ab22d.fn____npm_cache_packages_e149b34141797f1bdf_d9f323e2fd(state, value_6, value_8, value_10, value_15, value_20)
                _stmt_stack[-1].append(value_21)
                _roots.operands[0].append(value_21)
                return value_21
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_daac9e073b = False
def fn____npm_cache_packages_e149b34141797f1bdf_daac9e073b(state, local_t2p_l582_9d7e92cd4c_0, local_t2p_l583_86a49d153c_1, local_t2p_l584_57f02854f9_2, local_t2p_l585_ac66cdd81c_3, local_t2p_l586_d888c7611e_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_daac9e073b"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_daac9e073b, unit_0ff292b212bb, unit_232313f05355, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_daac9e073b:
        from pcc_npm_zod.units.v4.core import json_schema_processors_4f9652e92f as unit_0ff292b212bb
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_daac9e073b = True
    with state._heap.frame(state, (local_t2p_l582_9d7e92cd4c_0, local_t2p_l583_86a49d153c_1, local_t2p_l584_57f02854f9_2, local_t2p_l585_ac66cdd81c_3, local_t2p_l586_d888c7611e_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = state.global____npm_cache_packages_e149b34141797f1bdf_cefc3c3dba.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell("narrowBoth")
                _stmt_stack[-1].append(value_8)
                value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_7, value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_13 = local_t2p_l585_ac66cdd81c_3.get()
                        _stmt_stack[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = local_t2p_l586_d888c7611e_4.get()
                        _stmt_stack[-1].append(value_15)
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = _Cell("size")
                        _stmt_stack[-1].append(value_17)
                        value_18 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_16, value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = _roots.keep(_Vector([value_14, value_19], 2))
                        local_t2p_l587_ef53ba7415_20 = _roots.bind(_Cell(value_20))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_22 = _roots.keep(local_t2p_l587_ef53ba7415_20)
                    value_23 = value_22
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell("narrowBoth")
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(True)
                _stmt_stack[-1].append(value_26)
                value_27 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_10, value_12, value_24, value_25, value_26)
                _stmt_stack[-1].append(value_27)
                _roots.operands[0].append(value_27)
                return value_27
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_468de46cc1 = False
def fn____npm_cache_packages_e149b34141797f1bdf_468de46cc1(state, local_t2p_l592_8741627745_0, local_t2p_l593_49880a0aff_1, local_t2p_l594_2eb9e74e20_2, local_t2p_l595_702cd2a90c_3, local_t2p_l596_a29b823e1a_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_468de46cc1"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_468de46cc1, unit_0ff292b212bb, unit_232313f05355, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_468de46cc1:
        from pcc_npm_zod.units.v4.core import json_schema_processors_4f9652e92f as unit_0ff292b212bb
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_468de46cc1 = True
    with state._heap.frame(state, (local_t2p_l592_8741627745_0, local_t2p_l593_49880a0aff_1, local_t2p_l594_2eb9e74e20_2, local_t2p_l595_702cd2a90c_3, local_t2p_l596_a29b823e1a_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = state.global____npm_cache_packages_e149b34141797f1bdf_fa2a2f4bda.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell("setFormat")
                _stmt_stack[-1].append(value_8)
                value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_7, value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_13 = local_t2p_l595_702cd2a90c_3.get()
                        _stmt_stack[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = local_t2p_l596_a29b823e1a_4.get()
                        _stmt_stack[-1].append(value_15)
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = _Cell("format")
                        _stmt_stack[-1].append(value_17)
                        value_18 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_16, value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = _roots.keep(_Vector([value_14, value_19], 2))
                        local_t2p_l597_1c17ea01e4_20 = _roots.bind(_Cell(value_20))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_22 = _roots.keep(local_t2p_l597_1c17ea01e4_20)
                    value_23 = value_22
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell("setFormat")
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(True)
                _stmt_stack[-1].append(value_26)
                value_27 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_10, value_12, value_24, value_25, value_26)
                _stmt_stack[-1].append(value_27)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_28 = local_t2p_l596_a29b823e1a_4.get()
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell("pattern")
                _stmt_stack[-1].append(value_30)
                value_31 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_29, value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_32)
                if value_33:
                    _stmt_stack.append([])
                    try:
                        value_34 = state.global____npm_cache_packages_e149b34141797f1bdf_97dddb85d6.get()
                        _stmt_stack[-1].append(value_34)
                        value_35 = _Cell(value_34)
                        _stmt_stack[-1].append(value_35)
                        value_36 = _Cell("addPattern")
                        _stmt_stack[-1].append(value_36)
                        value_37 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_35, value_36)
                        _stmt_stack[-1].append(value_37)
                        value_38 = _Cell(value_37)
                        _stmt_stack[-1].append(value_38)
                        value_39 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_39)
                        value_40 = _Cell(value_39)
                        _stmt_stack[-1].append(value_40)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_41 = local_t2p_l595_702cd2a90c_3.get()
                                _stmt_stack[-1].append(value_41)
                                value_42 = _Cell(value_41)
                                _stmt_stack[-1].append(value_42)
                                value_43 = local_t2p_l596_a29b823e1a_4.get()
                                _stmt_stack[-1].append(value_43)
                                value_44 = _Cell(value_43)
                                _stmt_stack[-1].append(value_44)
                                value_45 = _Cell("pattern")
                                _stmt_stack[-1].append(value_45)
                                value_46 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_44, value_45)
                                _stmt_stack[-1].append(value_46)
                                value_47 = _Cell(value_46)
                                _stmt_stack[-1].append(value_47)
                                value_48 = _roots.keep(_Vector([value_42, value_47], 2))
                                local_t2p_l598_9c43c683aa_48 = _roots.bind(_Cell(value_48))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_50 = _roots.keep(local_t2p_l598_9c43c683aa_48)
                            value_51 = value_50
                        value_52 = _Cell(value_51)
                        _stmt_stack[-1].append(value_52)
                        value_53 = _Cell("addPattern")
                        _stmt_stack[-1].append(value_53)
                        value_54 = _Cell(True)
                        _stmt_stack[-1].append(value_54)
                        value_55 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_38, value_40, value_52, value_53, value_54)
                        _stmt_stack[-1].append(value_55)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_56 = local_t2p_l596_a29b823e1a_4.get()
                        _stmt_stack[-1].append(value_56)
                        value_57 = _Cell(value_56)
                        _stmt_stack[-1].append(value_57)
                        value_58 = _Cell("format")
                        _stmt_stack[-1].append(value_58)
                        value_59 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_57, value_58)
                        _stmt_stack[-1].append(value_59)
                        value_60 = _Cell(value_59)
                        _stmt_stack[-1].append(value_60)
                        value_61 = "base64"
                        value_62 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_61,))
                        _stmt_stack[-1].append(value_62)
                        value_63 = _Cell(value_62)
                        _stmt_stack[-1].append(value_63)
                        value_64 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_60, value_63)
                        value_65 = value_64
                        value_66 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_65,))
                        _stmt_stack[-1].append(value_66)
                        local_t2p_l599_5709d435a3_66 = value_66
                        _roots.scopes[-1].append(local_t2p_l599_5709d435a3_66)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_68 = local_t2p_l599_5709d435a3_66
                    value_69 = _Cell(value_68)
                    _stmt_stack[-1].append(value_69)
                    value_70 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_69)
                    if value_70:
                        value_72 = local_t2p_l599_5709d435a3_66
                        value_71 = value_72
                    else:
                        value_73 = local_t2p_l596_a29b823e1a_4.get()
                        _stmt_stack[-1].append(value_73)
                        value_74 = _Cell(value_73)
                        _stmt_stack[-1].append(value_74)
                        value_75 = _Cell("format")
                        _stmt_stack[-1].append(value_75)
                        value_76 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_74, value_75)
                        _stmt_stack[-1].append(value_76)
                        value_77 = _Cell(value_76)
                        _stmt_stack[-1].append(value_77)
                        value_78 = "base64url"
                        value_79 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_78,))
                        _stmt_stack[-1].append(value_79)
                        value_80 = _Cell(value_79)
                        _stmt_stack[-1].append(value_80)
                        value_81 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_77, value_80)
                        value_82 = value_81
                        value_83 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_82,))
                        _stmt_stack[-1].append(value_83)
                        value_71 = value_83
                    value_84 = _roots.keep(value_71)
                value_85 = _Cell(value_84)
                _stmt_stack[-1].append(value_85)
                value_86 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_85)
                if value_86:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_87 = local_t2p_l595_702cd2a90c_3.get()
                                local_t2p_l600_fe6a3b0fe8_87 = value_87
                                _roots.scopes[-1].append(local_t2p_l600_fe6a3b0fe8_87)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            try:
                                value_89 = "contentEncoding"
                                value_90 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_89,))
                                local_t2p_l601_17bd24895f_90 = value_90
                                _roots.scopes[-1].append(local_t2p_l601_17bd24895f_90)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_92 = local_t2p_l596_a29b823e1a_4.get()
                                    _stmt_stack[-1].append(value_92)
                                    value_93 = _Cell(value_92)
                                    _stmt_stack[-1].append(value_93)
                                    value_94 = _Cell("format")
                                    _stmt_stack[-1].append(value_94)
                                    value_95 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_93, value_94)
                                    _stmt_stack[-1].append(value_95)
                                    local_t2p_l602_35ad8f350d_95 = value_95
                                    _roots.scopes[-1].append(local_t2p_l602_35ad8f350d_95)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_97 = local_t2p_l600_fe6a3b0fe8_87
                                    value_98 = _Cell(value_97)
                                    _stmt_stack[-1].append(value_98)
                                    value_99 = local_t2p_l601_17bd24895f_90
                                    value_100 = _Cell(value_99)
                                    _stmt_stack[-1].append(value_100)
                                    value_101 = local_t2p_l602_35ad8f350d_95
                                    value_102 = _Cell(value_101)
                                    _stmt_stack[-1].append(value_102)
                                    value_103 = _Cell(True)
                                    _stmt_stack[-1].append(value_103)
                                    value_104 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_98, value_100, value_102, value_103)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_105 = local_t2p_l602_35ad8f350d_95
                                value_106 = value_105
                            value_107 = _roots.keep(value_106)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_108 = local_t2p_l596_a29b823e1a_4.get()
                        _stmt_stack[-1].append(value_108)
                        value_109 = _Cell(value_108)
                        _stmt_stack[-1].append(value_109)
                        value_110 = _Cell("local")
                        _stmt_stack[-1].append(value_110)
                        value_111 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_109, value_110)
                        _stmt_stack[-1].append(value_111)
                        local_t2p_l603_659002e41b_111 = value_111
                        _roots.scopes[-1].append(local_t2p_l603_659002e41b_111)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_113 = local_t2p_l603_659002e41b_111
                    value_114 = _Cell(value_113)
                    _stmt_stack[-1].append(value_114)
                    value_115 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_114)
                    if value_115:
                        value_117 = local_t2p_l603_659002e41b_111
                        value_116 = value_117
                    else:
                        value_118 = local_t2p_l596_a29b823e1a_4.get()
                        _stmt_stack[-1].append(value_118)
                        value_119 = _Cell(value_118)
                        _stmt_stack[-1].append(value_119)
                        value_120 = _Cell("precision")
                        _stmt_stack[-1].append(value_120)
                        value_121 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_119, value_120)
                        _stmt_stack[-1].append(value_121)
                        value_122 = _Cell(value_121)
                        _stmt_stack[-1].append(value_122)
                        value_123 = 1.0
                        value_124 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_123,))
                        _stmt_stack[-1].append(value_124)
                        value_125 = _Cell(value_124)
                        _stmt_stack[-1].append(value_125)
                        value_126 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsNegate_156305____a233fc5b99(state, value_125)
                        _stmt_stack[-1].append(value_126)
                        value_127 = _Cell(value_126)
                        _stmt_stack[-1].append(value_127)
                        value_128 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_122, value_127)
                        value_129 = value_128
                        value_130 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_129,))
                        _stmt_stack[-1].append(value_130)
                        value_116 = value_130
                    value_131 = _roots.keep(value_116)
                value_132 = _Cell(value_131)
                _stmt_stack[-1].append(value_132)
                value_133 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_132)
                if value_133:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_134 = local_t2p_l595_702cd2a90c_3.get()
                                local_t2p_l604_5c73495b6a_134 = value_134
                                _roots.scopes[-1].append(local_t2p_l604_5c73495b6a_134)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            try:
                                value_136 = "laxFormat"
                                value_137 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_136,))
                                local_t2p_l605_f3210bc4db_137 = value_137
                                _roots.scopes[-1].append(local_t2p_l605_f3210bc4db_137)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.scope_context:
                                try:
                                    value_139 = True
                                    value_140 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_139,))
                                    local_t2p_l606_548bfca67e_140 = value_140
                                    _roots.scopes[-1].append(local_t2p_l606_548bfca67e_140)
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_142 = local_t2p_l604_5c73495b6a_134
                                    value_143 = _Cell(value_142)
                                    _stmt_stack[-1].append(value_143)
                                    value_144 = local_t2p_l605_f3210bc4db_137
                                    value_145 = _Cell(value_144)
                                    _stmt_stack[-1].append(value_145)
                                    value_146 = local_t2p_l606_548bfca67e_140
                                    value_147 = _Cell(value_146)
                                    _stmt_stack[-1].append(value_147)
                                    value_148 = _Cell(True)
                                    _stmt_stack[-1].append(value_148)
                                    value_149 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_143, value_145, value_147, value_148)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_150 = local_t2p_l606_548bfca67e_140
                                value_151 = value_150
                            value_152 = _roots.keep(value_151)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_153 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_153)
                return value_153
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_58941a1691 = False
def fn____npm_cache_packages_e149b34141797f1bdf_58941a1691(state, local_t2p_l924_90476d8159_0, local_t2p_l925_62f5dd8f2e_1, local_t2p_l926_b296909323_2, local_t2p_l927_7bd715d3ff_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_58941a1691"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_58941a1691, unit_c5fed1039dd5, unit_d7b99a5941fd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_58941a1691:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_npm_zod.units.v4.core.json_schema_processors_4f9652e92f.functions import part_d as unit_d7b99a5941fd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_58941a1691 = True
    with state._heap.frame(state, (local_t2p_l924_90476d8159_0, local_t2p_l925_62f5dd8f2e_1, local_t2p_l926_b296909323_2, local_t2p_l927_7bd715d3ff_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l927_7bd715d3ff_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l924_90476d8159_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l925_62f5dd8f2e_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l927_7bd715d3ff_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l927_7bd715d3ff_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l927_7bd715d3ff_3.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(2.0)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_22, value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l927_7bd715d3ff_3.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(3.0)
                _stmt_stack[-1].append(value_28)
                value_29 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_27, value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = unit_d7b99a5941fd.fn____npm_cache_packages_e149b34141797f1bdf_37011c14fa(state, value_6, value_8, value_10, value_15, value_20, value_25, value_30)
                _stmt_stack[-1].append(value_31)
                _roots.operands[0].append(value_31)
                return value_31
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_1750de5adc = False
def fn____npm_cache_packages_e149b34141797f1bdf_1750de5adc(state, local_t2p_l1625_475a7b3033_0, local_t2p_l1626_4b7331ba58_1, local_t2p_l1627_840b758a66_2, local_t2p_l1628_92e2eb1007_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_1750de5adc"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_1750de5adc, unit_c5fed1039dd5, unit_e3a01217c215
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_1750de5adc:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_npm_zod.units.v4.core.json_schema_processors_4f9652e92f.functions import part_f as unit_e3a01217c215
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_1750de5adc = True
    with state._heap.frame(state, (local_t2p_l1625_475a7b3033_0, local_t2p_l1626_4b7331ba58_1, local_t2p_l1627_840b758a66_2, local_t2p_l1628_92e2eb1007_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l1628_92e2eb1007_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l1625_475a7b3033_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l1626_4b7331ba58_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l1628_92e2eb1007_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_e3a01217c215.fn____npm_cache_packages_e149b34141797f1bdf_d5bd8a8340(state, value_6, value_8, value_10, value_15)
                _stmt_stack[-1].append(value_16)
                _roots.operands[0].append(value_16)
                return value_16
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_094010beaf = False
def fn____npm_cache_packages_e149b34141797f1bdf_094010beaf(state, local_t2p_l1652_9702237bc9_0, local_t2p_l1653_8a65f493a7_1, local_t2p_l1654_2f434f69d8_2, local_t2p_l1655_2e621b3027_3, local_t2p_l1656_22616d5f26_4, local_t2p_l1657_176301b59b_5, local_t2p_l1658_8720df9d88_6):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_094010beaf"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_094010beaf, unit_0ff292b212bb, unit_1cd8e40752bf, unit_232313f05355, unit_27fa1200fdb8, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_5f1acd6a945c, unit_73e301235121, unit_78b5434cbb1f, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_b4c1e60142c7, unit_d20b8c3527a4, unit_d79bc5f7d0bd, unit_d7b99a5941fd, unit_de618a50001c, unit_eb829ee37b31, unit_f27a6b9cd6f7, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_094010beaf:
        from pcc_npm_zod.units.v4.core import json_schema_processors_4f9652e92f as unit_0ff292b212bb
        from pcc_npm_zod.units.v4.core import to_json_schema_2660ebdc59 as unit_1cd8e40752bf
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_npm_zod.units.v4.core import util_ddfb7f8cc2 as unit_27fa1200fdb8
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_npm_zod.units.v4.core.json_schema_processors_4f9652e92f.functions import part_7 as unit_78b5434cbb1f
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_npm_zod.units.v4.core.json_schema_processors_4f9652e92f.functions import part_b as unit_b4c1e60142c7
        from pcc_npm_zod.units.v4.core.json_schema_processors_4f9652e92f.functions import part_8 as unit_d20b8c3527a4
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_npm_zod.units.v4.core.json_schema_processors_4f9652e92f.functions import part_d as unit_d7b99a5941fd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_094010beaf = True
    with state._heap.frame(state, (local_t2p_l1652_9702237bc9_0, local_t2p_l1653_8a65f493a7_1, local_t2p_l1654_2f434f69d8_2, local_t2p_l1655_2e621b3027_3, local_t2p_l1656_22616d5f26_4, local_t2p_l1657_176301b59b_5, local_t2p_l1658_8720df9d88_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = _Cell("json")
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(False)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_8, value_9)
                _stmt_stack[-1].append(value_10)
                local_t2p_l1659_bbf23fe095_10 = _roots.bind(_Cell(value_10))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_12 = _Cell("def")
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(False)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                local_t2p_l1660_fd26f1426b_14 = _roots.bind(_Cell(value_14))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_16 = _Cell("keyType")
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(False)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_16, value_17)
                _stmt_stack[-1].append(value_18)
                local_t2p_l1661_52dbb4c987_18 = value_18
                _roots.scopes[-1].append(local_t2p_l1661_52dbb4c987_18)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_20 = _Cell("patterns")
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(False)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_20, value_21)
                _stmt_stack[-1].append(value_22)
                local_t2p_l1662_2eeae88397_22 = _roots.bind(_Cell(value_22))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_24 = _Cell("keyValues")
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(False)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_24, value_25)
                _stmt_stack[-1].append(value_26)
                local_t2p_l1663_6fcafa651f_26 = value_26
                _roots.scopes[-1].append(local_t2p_l1663_6fcafa651f_26)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_28 = _Cell("omittableOnInput")
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(False)
                _stmt_stack[-1].append(value_29)
                value_30 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_28, value_29)
                _stmt_stack[-1].append(value_30)
                local_t2p_l1664_c9faccc141_30 = _roots.bind(_Cell(value_30))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_32 = local_t2p_l1659_bbf23fe095_10.get()
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = local_t2p_l1657_176301b59b_5.get()
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_33, value_35)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_37 = local_t2p_l1660_fd26f1426b_14.get()
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = local_t2p_l1655_2e621b3027_3.get()
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = _Cell("_zod")
                _stmt_stack[-1].append(value_41)
                value_42 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_40, value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell("def")
                _stmt_stack[-1].append(value_44)
                value_45 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_43, value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_38, value_46)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_48 = local_t2p_l1659_bbf23fe095_10.get()
                        _stmt_stack[-1].append(value_48)
                        value_49 = _Cell(value_48)
                        _stmt_stack[-1].append(value_49)
                        value_50 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_49)
                        _stmt_stack[-1].append(value_50)
                        local_t2p_l1665_b144d6a97b_50 = value_50
                        _roots.scopes[-1].append(local_t2p_l1665_b144d6a97b_50)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_52 = "type"
                        value_53 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_52,))
                        local_t2p_l1666_30135c028e_53 = value_53
                        _roots.scopes[-1].append(local_t2p_l1666_30135c028e_53)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        try:
                            value_55 = "object"
                            value_56 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_55,))
                            local_t2p_l1667_c06ade3d60_56 = value_56
                            _roots.scopes[-1].append(local_t2p_l1667_c06ade3d60_56)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_58 = local_t2p_l1665_b144d6a97b_50
                            value_59 = _Cell(value_58)
                            _stmt_stack[-1].append(value_59)
                            value_60 = local_t2p_l1666_30135c028e_53
                            value_61 = _Cell(value_60)
                            _stmt_stack[-1].append(value_61)
                            value_62 = local_t2p_l1667_c06ade3d60_56
                            value_63 = _Cell(value_62)
                            _stmt_stack[-1].append(value_63)
                            value_64 = _Cell(True)
                            _stmt_stack[-1].append(value_64)
                            value_65 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_59, value_61, value_63, value_64)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_66 = local_t2p_l1667_c06ade3d60_56
                        value_67 = value_66
                    value_68 = _roots.keep(value_67)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_69 = local_t2p_l1661_52dbb4c987_18
                value_70 = _Cell(value_69)
                _stmt_stack[-1].append(value_70)
                value_71 = local_t2p_l1660_fd26f1426b_14.get()
                _stmt_stack[-1].append(value_71)
                value_72 = _Cell(value_71)
                _stmt_stack[-1].append(value_72)
                value_73 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_72)
                _stmt_stack[-1].append(value_73)
                value_74 = _Cell(value_73)
                _stmt_stack[-1].append(value_74)
                value_75 = _Cell("keyType")
                _stmt_stack[-1].append(value_75)
                value_76 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_74, value_75)
                _stmt_stack[-1].append(value_76)
                value_77 = _Cell(value_76)
                _stmt_stack[-1].append(value_77)
                value_78 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_70, value_77)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_79 = local_t2p_l1662_2eeae88397_22.get()
                _stmt_stack[-1].append(value_79)
                value_80 = _Cell(value_79)
                _stmt_stack[-1].append(value_80)
                value_81 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_json_schema_processors_js:2786")
                _stmt_stack[-1].append(value_81)
                value_82 = _Cell("aggregateChecks")
                _stmt_stack[-1].append(value_82)
                value_83 = _Cell(1.0)
                _stmt_stack[-1].append(value_83)
                value_84 = _Cell("function aggregateChecks(schema) {\n    const agg = {};\n    const def = schema._zod.def;\n    // a format schema is its own first check, same rule as $ZodType init\n    const list = schema._zod.traits.has(\"$ZodCheck\")\n        ? [schema, ...(def.checks ?? [])]\n        : (def.checks ?? []);\n    for (const ch of list)\n        contributors[ch._zod.def.check]?.(agg, ch._zod.def);\n    // reconcile with the bag so third-party onattach contributions still land; first-party residue is never tighter than the fold, so merging it back is idempotent for one and additive for the other\n    const bag = schema._zod.bag;\n    if (bag.minimum !== undefined)\n        narrowMin(agg, \"minimum\", bag.minimum);\n    if (bag.exclusiveMinimum !== undefined)\n        narrowMin(agg, \"exclusiveMinimum\", bag.exclusiveMinimum);\n    if (bag.maximum !== undefined)\n        narrowMax(agg, \"maximum\", bag.maximum);\n    if (bag.exclusiveMaximum !== undefined)\n        narrowMax(agg, \"exclusiveMaximum\", bag.exclusiveMaximum);\n    if (bag.multipleOf !== undefined)\n        addDivisor(agg, bag.multipleOf);\n    if (bag.format !== undefined) {\n        agg.format ?? (agg.format = bag.format);\n        if (bag.format.includes(\"int\"))\n            agg.isInt = true;\n    }\n    if (bag.mime)\n        intersectMime(agg, bag.mime);\n    for (const pattern of bag.patterns ?? [])\n        addPattern(agg, pattern);\n    return agg;\n}")
                _stmt_stack[-1].append(value_84)
                value_85 = _Cell(True)
                _stmt_stack[-1].append(value_85)
                value_86 = _Cell(True)
                _stmt_stack[-1].append(value_86)
                def value_87():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_78b5434cbb1f.fn____npm_cache_packages_e149b34141797f1bdf_31ef8f9a40(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_87()
                    return _Function(unit_78b5434cbb1f.fn____npm_cache_packages_e149b34141797f1bdf_31ef8f9a40, invoke, clone, state._function_code(unit_78b5434cbb1f.fn____npm_cache_packages_e149b34141797f1bdf_31ef8f9a40), (state, ))
                value_88 = _roots.keep(value_87())
                value_89 = _Cell(value_88)
                _stmt_stack[-1].append(value_89)
                value_90 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_81, value_82, value_83, value_84, value_85, value_86, value_89)
                _stmt_stack[-1].append(value_90)
                value_91 = _Cell(value_90)
                _stmt_stack[-1].append(value_91)
                value_92 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_92)
                value_93 = _Cell(value_92)
                _stmt_stack[-1].append(value_93)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_94 = local_t2p_l1661_52dbb4c987_18
                        value_95 = _Cell(value_94)
                        _stmt_stack[-1].append(value_95)
                        value_96 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_95)
                        _stmt_stack[-1].append(value_96)
                        value_97 = _Cell(value_96)
                        _stmt_stack[-1].append(value_97)
                        value_98 = _roots.keep(_Vector([value_97], 1))
                        local_t2p_l1668_37c393edcf_98 = _roots.bind(_Cell(value_98))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_100 = _roots.keep(local_t2p_l1668_37c393edcf_98)
                    value_101 = value_100
                value_102 = _Cell(value_101)
                _stmt_stack[-1].append(value_102)
                value_103 = _Cell("aggregateChecks")
                _stmt_stack[-1].append(value_103)
                value_104 = _Cell(True)
                _stmt_stack[-1].append(value_104)
                value_105 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_91, value_93, value_102, value_103, value_104)
                _stmt_stack[-1].append(value_105)
                value_106 = _Cell(value_105)
                _stmt_stack[-1].append(value_106)
                value_107 = _Cell("patterns")
                _stmt_stack[-1].append(value_107)
                value_108 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_106, value_107)
                _stmt_stack[-1].append(value_108)
                value_109 = _Cell(value_108)
                _stmt_stack[-1].append(value_109)
                value_110 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_80, value_109)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_111 = local_t2p_l1660_fd26f1426b_14.get()
                        _stmt_stack[-1].append(value_111)
                        value_112 = _Cell(value_111)
                        _stmt_stack[-1].append(value_112)
                        value_113 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_112)
                        _stmt_stack[-1].append(value_113)
                        value_114 = _Cell(value_113)
                        _stmt_stack[-1].append(value_114)
                        value_115 = _Cell("mode")
                        _stmt_stack[-1].append(value_115)
                        value_116 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_114, value_115)
                        _stmt_stack[-1].append(value_116)
                        value_117 = _Cell(value_116)
                        _stmt_stack[-1].append(value_117)
                        value_118 = "loose"
                        value_119 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_118,))
                        _stmt_stack[-1].append(value_119)
                        value_120 = _Cell(value_119)
                        _stmt_stack[-1].append(value_120)
                        value_121 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_117, value_120)
                        value_122 = value_121
                        value_123 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_122,))
                        _stmt_stack[-1].append(value_123)
                        local_t2p_l1669_9d7e7266e5_123 = _roots.bind(_Cell(value_123))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        while True:
                            try:
                                value_125 = True
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            if not value_125:
                                break
                            try:
                                _stmt_stack.append([])
                                try:
                                    value_126 = local_t2p_l1669_9d7e7266e5_123.get()
                                    _stmt_stack[-1].append(value_126)
                                    value_127 = _Cell(value_126)
                                    _stmt_stack[-1].append(value_127)
                                    value_128 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_127)
                                    if value_128:
                                        def value_129():
                                            _stmt_stack.append([])
                                            try:
                                                value_130 = local_t2p_l1662_2eeae88397_22.get()
                                                _stmt_stack[-1].append(value_130)
                                                value_131 = _Cell(value_130)
                                                _stmt_stack[-1].append(value_131)
                                                value_132 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_131)
                                                _stmt_stack[-1].append(value_132)
                                                local_t2p_l1669_9d7e7266e5_123.value = value_132
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_129()
                                    else:
                                        def value_133():
                                            _stmt_stack.append([])
                                            try:
                                                raise _Break()
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_133()
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_134 = local_t2p_l1669_9d7e7266e5_123.get()
                                    _stmt_stack[-1].append(value_134)
                                    value_135 = _Cell(value_134)
                                    _stmt_stack[-1].append(value_135)
                                    value_136 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_135)
                                    if value_136:
                                        def value_137():
                                            _stmt_stack.append([])
                                            try:
                                                value_138 = local_t2p_l1662_2eeae88397_22.get()
                                                _stmt_stack[-1].append(value_138)
                                                value_139 = _Cell(value_138)
                                                _stmt_stack[-1].append(value_139)
                                                value_140 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_139)
                                                _stmt_stack[-1].append(value_140)
                                                value_141 = _Cell(value_140)
                                                _stmt_stack[-1].append(value_141)
                                                value_142 = _Cell("size")
                                                _stmt_stack[-1].append(value_142)
                                                value_143 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_141, value_142)
                                                _stmt_stack[-1].append(value_143)
                                                value_144 = _Cell(value_143)
                                                _stmt_stack[-1].append(value_144)
                                                value_145 = 0.0
                                                value_146 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_145,))
                                                _stmt_stack[-1].append(value_146)
                                                value_147 = _Cell(value_146)
                                                _stmt_stack[-1].append(value_147)
                                                value_148 = _Cell("Gt")
                                                _stmt_stack[-1].append(value_148)
                                                value_149 = unit_232313f05355.fn_t2p_rt_core_ts_jsRelational_367694____976b4adf7a(state, value_144, value_147, value_148)
                                                value_150 = value_149
                                                value_151 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_150,))
                                                _stmt_stack[-1].append(value_151)
                                                local_t2p_l1669_9d7e7266e5_123.value = value_151
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_137()
                                    else:
                                        def value_152():
                                            _stmt_stack.append([])
                                            try:
                                                raise _Break()
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_152()
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    raise _Break()
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                            except _Continue:
                                pass
                            except _Break:
                                break
                            try:
                                pass
                            except _Continue:
                                continue
                            except _Break:
                                break
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_153 = local_t2p_l1669_9d7e7266e5_123.get()
                    _stmt_stack[-1].append(value_153)
                    value_154 = value_153
                value_155 = _Cell(value_154)
                _stmt_stack[-1].append(value_155)
                value_156 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_155)
                if value_156:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_157 = _Cell("valueSchema")
                            _stmt_stack[-1].append(value_157)
                            value_158 = _Cell(False)
                            _stmt_stack[-1].append(value_158)
                            value_159 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_157, value_158)
                            _stmt_stack[-1].append(value_159)
                            local_t2p_l1670_d1f716a6cc_159 = _roots.bind(_Cell(value_159))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        with _roots.heap.statement_context:
                            value_161 = local_t2p_l1670_d1f716a6cc_159.get()
                            _stmt_stack[-1].append(value_161)
                            value_162 = _Cell(value_161)
                            _stmt_stack[-1].append(value_162)
                            value_163 = state.global____npm_cache_packages_e149b34141797f1bdf_9f9ee1bdbc.get()
                            _stmt_stack[-1].append(value_163)
                            value_164 = _Cell(value_163)
                            _stmt_stack[-1].append(value_164)
                            value_165 = _Cell("processSchema")
                            _stmt_stack[-1].append(value_165)
                            value_166 = _Cell("processSchema")
                            _stmt_stack[-1].append(value_166)
                            value_167 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_164, value_165, value_166)
                            _stmt_stack[-1].append(value_167)
                            value_168 = _Cell(value_167)
                            _stmt_stack[-1].append(value_168)
                            value_169 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                            _stmt_stack[-1].append(value_169)
                            value_170 = _Cell(value_169)
                            _stmt_stack[-1].append(value_170)
                            with _roots.heap.scope_context:
                                with _roots.heap.statement_context:
                                    value_171 = local_t2p_l1660_fd26f1426b_14.get()
                                    _stmt_stack[-1].append(value_171)
                                    value_172 = _Cell(value_171)
                                    _stmt_stack[-1].append(value_172)
                                    value_173 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_172)
                                    _stmt_stack[-1].append(value_173)
                                    value_174 = _Cell(value_173)
                                    _stmt_stack[-1].append(value_174)
                                    value_175 = _Cell("valueType")
                                    _stmt_stack[-1].append(value_175)
                                    value_176 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_174, value_175)
                                    _stmt_stack[-1].append(value_176)
                                    value_177 = _Cell(value_176)
                                    _stmt_stack[-1].append(value_177)
                                    value_178 = local_t2p_l1656_22616d5f26_4.get()
                                    _stmt_stack[-1].append(value_178)
                                    value_179 = _Cell(value_178)
                                    _stmt_stack[-1].append(value_179)
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_180 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                            _stmt_stack[-1].append(value_180)
                                            local_t2p_l1671_6371ac42f6_180 = value_180
                                            _roots.scopes[-1].append(local_t2p_l1671_6371ac42f6_180)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        _stmt_stack.append([])
                                        try:
                                            value_182 = local_t2p_l1671_6371ac42f6_180
                                            value_183 = _Cell(value_182)
                                            _stmt_stack[-1].append(value_183)
                                            value_184 = local_t2p_l1658_8720df9d88_6.get()
                                            _stmt_stack[-1].append(value_184)
                                            value_185 = _Cell(value_184)
                                            _stmt_stack[-1].append(value_185)
                                            value_186 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCopyDataProperties_3927_6916c1250d(state, value_183, value_185)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        with _roots.heap.statement_context:
                                            value_187 = local_t2p_l1671_6371ac42f6_180
                                            value_188 = _Cell(value_187)
                                            _stmt_stack[-1].append(value_188)
                                            value_189 = _Cell("path")
                                            _stmt_stack[-1].append(value_189)
                                            def value_190():
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_191 = _Vector([], 0)
                                                        local_t2p_l1672_81284dc594_191 = _roots.bind(_Cell(value_191))
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    with _roots.heap.statement_context:
                                                        value_193 = _roots.keep(local_t2p_l1672_81284dc594_191)
                                                        value_194 = _Cell(value_193)
                                                        _stmt_stack[-1].append(value_194)
                                                        value_195 = local_t2p_l1658_8720df9d88_6.get()
                                                        _stmt_stack[-1].append(value_195)
                                                        value_196 = _Cell(value_195)
                                                        _stmt_stack[-1].append(value_196)
                                                        value_197 = _Cell("path")
                                                        _stmt_stack[-1].append(value_197)
                                                        value_198 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_196, value_197)
                                                        _stmt_stack[-1].append(value_198)
                                                        value_199 = _Cell(value_198)
                                                        _stmt_stack[-1].append(value_199)
                                                        value_200 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSpreadInto_288579____b1ff4e4db0(state, value_194, value_199)
                                                    with _roots.heap.statement_context:
                                                        value_201 = local_t2p_l1672_81284dc594_191.get()
                                                        _stmt_stack[-1].append(value_201)
                                                        value_202 = "patternProperties"
                                                        value_203 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_202,))
                                                        _stmt_stack[-1].append(value_203)
                                                        value_204 = value_201.capacity
                                                        try:
                                                            value_201.cells.append(_Cell(value_203))
                                                            value_205 = len(value_201.cells)
                                                            value_201.capacity = value_204 if value_205 <= value_204 else max(value_205, max(1, value_204 * 2))
                                                            if value_201.capacity != value_204:
                                                                value_201.owner = object()
                                                        except (MemoryError, OverflowError):
                                                            raise PortableFault(1, None)
                                                    with _roots.heap.statement_context:
                                                        value_206 = local_t2p_l1672_81284dc594_191.get()
                                                        _stmt_stack[-1].append(value_206)
                                                        value_207 = "*"
                                                        value_208 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_207,))
                                                        _stmt_stack[-1].append(value_208)
                                                        value_209 = value_206.capacity
                                                        try:
                                                            value_206.cells.append(_Cell(value_208))
                                                            value_210 = len(value_206.cells)
                                                            value_206.capacity = value_209 if value_210 <= value_209 else max(value_210, max(1, value_209 * 2))
                                                            if value_206.capacity != value_209:
                                                                value_206.owner = object()
                                                        except (MemoryError, OverflowError):
                                                            raise PortableFault(1, None)
                                                    value_211 = _roots.keep(local_t2p_l1672_81284dc594_191)
                                                    value_212 = value_211
                                                return value_212
                                            value_213 = _roots.keep(value_190())
                                            value_214 = _Cell(value_213)
                                            _stmt_stack[-1].append(value_214)
                                            value_215 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_214)
                                            _stmt_stack[-1].append(value_215)
                                            value_216 = _Cell(value_215)
                                            _stmt_stack[-1].append(value_216)
                                            value_217 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_188, value_189, value_216)
                                        value_218 = local_t2p_l1671_6371ac42f6_180
                                        value_219 = value_218
                                    value_220 = _Cell(value_219)
                                    _stmt_stack[-1].append(value_220)
                                    value_221 = _roots.keep(_Vector([value_177, value_179, value_220], 3))
                                    local_t2p_l1673_422f307572_221 = _roots.bind(_Cell(value_221))
                                value_223 = _roots.keep(local_t2p_l1673_422f307572_221)
                                value_224 = value_223
                            value_225 = _Cell(value_224)
                            _stmt_stack[-1].append(value_225)
                            value_226 = _Cell("processSchema")
                            _stmt_stack[-1].append(value_226)
                            value_227 = _Cell(True)
                            _stmt_stack[-1].append(value_227)
                            value_228 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_168, value_170, value_225, value_226, value_227)
                            _stmt_stack[-1].append(value_228)
                            value_229 = _Cell(value_228)
                            _stmt_stack[-1].append(value_229)
                            value_230 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_162, value_229)
                        _stmt_stack.append([])
                        try:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_231 = local_t2p_l1659_bbf23fe095_10.get()
                                    _stmt_stack[-1].append(value_231)
                                    value_232 = _Cell(value_231)
                                    _stmt_stack[-1].append(value_232)
                                    value_233 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_232)
                                    _stmt_stack[-1].append(value_233)
                                    local_t2p_l1674_9f13339adc_233 = value_233
                                    _roots.scopes[-1].append(local_t2p_l1674_9f13339adc_233)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                try:
                                    value_235 = "patternProperties"
                                    value_236 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_235,))
                                    local_t2p_l1675_fb8b5f4f14_236 = value_236
                                    _roots.scopes[-1].append(local_t2p_l1675_fb8b5f4f14_236)
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        def value_238():
                                            with _roots.heap.scope_context:
                                                _stmt_stack.append([])
                                                try:
                                                    value_239 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                                    _stmt_stack[-1].append(value_239)
                                                    local_t2p_l1676_cd24b91367_239 = value_239
                                                    _roots.scopes[-1].append(local_t2p_l1676_cd24b91367_239)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_241 = local_t2p_l1676_cd24b91367_239
                                                value_242 = value_241
                                            return value_242
                                        value_243 = _roots.keep(value_238())
                                        local_t2p_l1677_ab66f141b7_243 = value_243
                                        _roots.scopes[-1].append(local_t2p_l1677_ab66f141b7_243)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_245 = local_t2p_l1674_9f13339adc_233
                                        value_246 = _Cell(value_245)
                                        _stmt_stack[-1].append(value_246)
                                        value_247 = local_t2p_l1675_fb8b5f4f14_236
                                        value_248 = _Cell(value_247)
                                        _stmt_stack[-1].append(value_248)
                                        value_249 = local_t2p_l1677_ab66f141b7_243
                                        value_250 = _Cell(value_249)
                                        _stmt_stack[-1].append(value_250)
                                        value_251 = _Cell(True)
                                        _stmt_stack[-1].append(value_251)
                                        value_252 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_246, value_248, value_250, value_251)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_253 = local_t2p_l1677_ab66f141b7_243
                                    value_254 = value_253
                                value_255 = _roots.keep(value_254)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        with _roots.heap.statement_context:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_256 = local_t2p_l1662_2eeae88397_22.get()
                                    _stmt_stack[-1].append(value_256)
                                    value_257 = _Cell(value_256)
                                    _stmt_stack[-1].append(value_257)
                                    value_258 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_257)
                                    _stmt_stack[-1].append(value_258)
                                    value_259 = _Cell(value_258)
                                    _stmt_stack[-1].append(value_259)
                                    value_260 = unit_de618a50001c.fn_t2p_rt_core_ts_jsForOfStart_282654____0e673d8674(state, value_259)
                                    _stmt_stack[-1].append(value_260)
                                    local_t2p_l1678_c6eacc41ab_260 = _roots.bind(_Cell(value_260))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_262 = local_t2p_l1678_c6eacc41ab_260.get()
                                    _stmt_stack[-1].append(value_262)
                                    value_263 = _Cell(value_262)
                                    _stmt_stack[-1].append(value_263)
                                    value_264 = _Cell(0.0)
                                    _stmt_stack[-1].append(value_264)
                                    value_265 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_263, value_264)
                                    local_t2p_l1679_46fe852cfd_265 = value_265
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    value_267 = None
                                    try:
                                        try:
                                            def value_269():
                                                nonlocal local_t2p_l1679_46fe852cfd_265
                                                with _roots.heap.statement_context:
                                                    while True:
                                                        try:
                                                            value_270 = local_t2p_l1679_46fe852cfd_265
                                                            value_271 = value_270 >= 0.0
                                                            value_272 = value_271
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        if not value_272:
                                                            break
                                                        try:
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.statement_context:
                                                                    value_273 = local_t2p_l1678_c6eacc41ab_260.get()
                                                                    _stmt_stack[-1].append(value_273)
                                                                    value_274 = _Cell(value_273)
                                                                    _stmt_stack[-1].append(value_274)
                                                                    value_275 = local_t2p_l1679_46fe852cfd_265
                                                                    value_276 = _Cell(value_275)
                                                                    _stmt_stack[-1].append(value_276)
                                                                    value_277 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForOfAt_287495____d78341d09b(state, value_274, value_276)
                                                                    _stmt_stack[-1].append(value_277)
                                                                    local_t2p_l1680_abe991f14e_277 = value_277
                                                                    _roots.scopes[-1].append(local_t2p_l1680_abe991f14e_277)
                                                                with _roots.heap.statement_context:
                                                                    value_279 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd.get()
                                                                    _stmt_stack[-1].append(value_279)
                                                                    value_280 = _Cell(value_279)
                                                                    _stmt_stack[-1].append(value_280)
                                                                    value_281 = _Cell("assignProp")
                                                                    _stmt_stack[-1].append(value_281)
                                                                    value_282 = _Cell("assignProp")
                                                                    _stmt_stack[-1].append(value_282)
                                                                    value_283 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_280, value_281, value_282)
                                                                    _stmt_stack[-1].append(value_283)
                                                                    value_284 = _Cell(value_283)
                                                                    _stmt_stack[-1].append(value_284)
                                                                    value_285 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                                    _stmt_stack[-1].append(value_285)
                                                                    value_286 = _Cell(value_285)
                                                                    _stmt_stack[-1].append(value_286)
                                                                    with _roots.heap.scope_context:
                                                                        with _roots.heap.statement_context:
                                                                            value_287 = local_t2p_l1659_bbf23fe095_10.get()
                                                                            _stmt_stack[-1].append(value_287)
                                                                            value_288 = _Cell(value_287)
                                                                            _stmt_stack[-1].append(value_288)
                                                                            value_289 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_288)
                                                                            _stmt_stack[-1].append(value_289)
                                                                            value_290 = _Cell(value_289)
                                                                            _stmt_stack[-1].append(value_290)
                                                                            value_291 = _Cell("patternProperties")
                                                                            _stmt_stack[-1].append(value_291)
                                                                            value_292 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_290, value_291)
                                                                            _stmt_stack[-1].append(value_292)
                                                                            value_293 = _Cell(value_292)
                                                                            _stmt_stack[-1].append(value_293)
                                                                            value_294 = state.global____npm_cache_packages_e149b34141797f1bdf_c33c155d30.get()
                                                                            _stmt_stack[-1].append(value_294)
                                                                            value_295 = _Cell(value_294)
                                                                            _stmt_stack[-1].append(value_295)
                                                                            value_296 = _Cell("exactPattern")
                                                                            _stmt_stack[-1].append(value_296)
                                                                            value_297 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_295, value_296)
                                                                            _stmt_stack[-1].append(value_297)
                                                                            value_298 = _Cell(value_297)
                                                                            _stmt_stack[-1].append(value_298)
                                                                            value_299 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                                            _stmt_stack[-1].append(value_299)
                                                                            value_300 = _Cell(value_299)
                                                                            _stmt_stack[-1].append(value_300)
                                                                            with _roots.heap.scope_context:
                                                                                try:
                                                                                    value_301 = local_t2p_l1680_abe991f14e_277
                                                                                    value_302 = _Cell(value_301)
                                                                                    value_303 = _Vector([value_302], 1)
                                                                                    local_t2p_l1681_d4ba3146b3_303 = _roots.bind(_Cell(value_303))
                                                                                finally:
                                                                                    if _stmt_heap.tables:
                                                                                        _stmt_heap.work += 1
                                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                            _stmt_heap.collect()
                                                                                value_305 = _roots.keep(local_t2p_l1681_d4ba3146b3_303)
                                                                                value_306 = value_305
                                                                            value_307 = _Cell(value_306)
                                                                            _stmt_stack[-1].append(value_307)
                                                                            value_308 = _Cell("exactPattern")
                                                                            _stmt_stack[-1].append(value_308)
                                                                            value_309 = _Cell(True)
                                                                            _stmt_stack[-1].append(value_309)
                                                                            value_310 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_298, value_300, value_307, value_308, value_309)
                                                                            _stmt_stack[-1].append(value_310)
                                                                            value_311 = _Cell(value_310)
                                                                            _stmt_stack[-1].append(value_311)
                                                                            value_312 = _Cell("source")
                                                                            _stmt_stack[-1].append(value_312)
                                                                            value_313 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_311, value_312)
                                                                            _stmt_stack[-1].append(value_313)
                                                                            value_314 = _Cell(value_313)
                                                                            _stmt_stack[-1].append(value_314)
                                                                            value_315 = local_t2p_l1670_d1f716a6cc_159.get()
                                                                            _stmt_stack[-1].append(value_315)
                                                                            value_316 = _Cell(value_315)
                                                                            _stmt_stack[-1].append(value_316)
                                                                            value_317 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_316)
                                                                            _stmt_stack[-1].append(value_317)
                                                                            value_318 = _Cell(value_317)
                                                                            _stmt_stack[-1].append(value_318)
                                                                            value_319 = _roots.keep(_Vector([value_293, value_314, value_318], 3))
                                                                            local_t2p_l1682_9317f877b3_319 = _roots.bind(_Cell(value_319))
                                                                        value_321 = _roots.keep(local_t2p_l1682_9317f877b3_319)
                                                                        value_322 = value_321
                                                                    value_323 = _Cell(value_322)
                                                                    _stmt_stack[-1].append(value_323)
                                                                    value_324 = _Cell("assignProp")
                                                                    _stmt_stack[-1].append(value_324)
                                                                    value_325 = _Cell(True)
                                                                    _stmt_stack[-1].append(value_325)
                                                                    value_326 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_284, value_286, value_323, value_324, value_325)
                                                                    _stmt_stack[-1].append(value_326)
                                                        except _Continue:
                                                            pass
                                                        except _Break:
                                                            break
                                                        try:
                                                            with _roots.heap.statement_context:
                                                                value_327 = local_t2p_l1678_c6eacc41ab_260.get()
                                                                _stmt_stack[-1].append(value_327)
                                                                value_328 = _Cell(value_327)
                                                                _stmt_stack[-1].append(value_328)
                                                                value_329 = local_t2p_l1679_46fe852cfd_265
                                                                value_330 = value_329 + 1.0
                                                                value_331 = _Cell(value_330)
                                                                _stmt_stack[-1].append(value_331)
                                                                value_332 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_328, value_331)
                                                                local_t2p_l1679_46fe852cfd_265 = value_332
                                                        except _Continue:
                                                            continue
                                                        except _Break:
                                                            break
                                            value_269()
                                        except _Thrown as value_268:
                                            if value_268.type_key == "_exception_e18b50ad06c684":
                                                with _roots.heap.scope_context:
                                                    local_t2p_l1683_417405a233_332 = _roots.bind(_Cell(value_268.value))
                                                    with _roots.heap.statement_context:
                                                        value_334 = None
                                                        try:
                                                            try:
                                                                def value_336():
                                                                    nonlocal local_t2p_l1679_46fe852cfd_265
                                                                    with _roots.heap.statement_context:
                                                                        value_337 = local_t2p_l1678_c6eacc41ab_260.get()
                                                                        _stmt_stack[-1].append(value_337)
                                                                        value_338 = _Cell(value_337)
                                                                        _stmt_stack[-1].append(value_338)
                                                                        value_339 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForOfClose_285116____88fcd48c70(state, value_338)
                                                                value_336()
                                                            except _Thrown as value_335:
                                                                if value_335.type_key == "_exception_e18b50ad06c684":
                                                                    with _roots.heap.scope_context:
                                                                        local_t2p_l1684_164d789558_339 = _roots.bind(_Cell(value_335.value))
                                                                else:
                                                                    raise
                                                        except BaseException as value_335:
                                                            value_334 = value_335
                                                        if not isinstance(value_334, (_Exit, _Abort)):
                                                            try:
                                                                with _Unwinding(state, value_334):
                                                                    pass
                                                            except BaseException as value_335:
                                                                value_334 = value_335
                                                        if value_334 is not None:
                                                            raise value_334
                                                    with _roots.heap.statement_context:
                                                        value_341 = local_t2p_l1683_417405a233_332.get()
                                                        _stmt_stack[-1].append(value_341)
                                                        raise _Thrown("_exception_e18b50ad06c684", value_341, True)
                                            else:
                                                raise
                                    except BaseException as value_268:
                                        value_267 = value_268
                                    if not isinstance(value_267, (_Exit, _Abort)):
                                        try:
                                            with _Unwinding(state, value_267):
                                                def value_342():
                                                    nonlocal local_t2p_l1679_46fe852cfd_265
                                                    with _roots.heap.statement_context:
                                                        value_343 = local_t2p_l1678_c6eacc41ab_260.get()
                                                        _stmt_stack[-1].append(value_343)
                                                        value_344 = _Cell(value_343)
                                                        _stmt_stack[-1].append(value_344)
                                                        value_345 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForOfClose_285116____88fcd48c70(state, value_344)
                                                value_342()
                                        except BaseException as value_268:
                                            value_267 = value_268
                                    if value_267 is not None:
                                        raise value_267
                else:
                    with _roots.heap.statement_context:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_346 = local_t2p_l1656_22616d5f26_4.get()
                                _stmt_stack[-1].append(value_346)
                                value_347 = _Cell(value_346)
                                _stmt_stack[-1].append(value_347)
                                value_348 = _Cell("target")
                                _stmt_stack[-1].append(value_348)
                                value_349 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_347, value_348)
                                _stmt_stack[-1].append(value_349)
                                value_350 = _Cell(value_349)
                                _stmt_stack[-1].append(value_350)
                                value_351 = "draft-07"
                                value_352 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_351,))
                                _stmt_stack[-1].append(value_352)
                                value_353 = _Cell(value_352)
                                _stmt_stack[-1].append(value_353)
                                value_354 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_350, value_353)
                                value_355 = value_354
                                value_356 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_355,))
                                _stmt_stack[-1].append(value_356)
                                local_t2p_l1685_791d5f4095_356 = value_356
                                _roots.scopes[-1].append(local_t2p_l1685_791d5f4095_356)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_358 = local_t2p_l1685_791d5f4095_356
                            value_359 = _Cell(value_358)
                            _stmt_stack[-1].append(value_359)
                            value_360 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_359)
                            if value_360:
                                value_362 = local_t2p_l1685_791d5f4095_356
                                value_361 = value_362
                            else:
                                value_363 = local_t2p_l1656_22616d5f26_4.get()
                                _stmt_stack[-1].append(value_363)
                                value_364 = _Cell(value_363)
                                _stmt_stack[-1].append(value_364)
                                value_365 = _Cell("target")
                                _stmt_stack[-1].append(value_365)
                                value_366 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_364, value_365)
                                _stmt_stack[-1].append(value_366)
                                value_367 = _Cell(value_366)
                                _stmt_stack[-1].append(value_367)
                                value_368 = "draft-2020-12"
                                value_369 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_368,))
                                _stmt_stack[-1].append(value_369)
                                value_370 = _Cell(value_369)
                                _stmt_stack[-1].append(value_370)
                                value_371 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_367, value_370)
                                value_372 = value_371
                                value_373 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_372,))
                                _stmt_stack[-1].append(value_373)
                                value_361 = value_373
                            value_374 = _roots.keep(value_361)
                        value_375 = _Cell(value_374)
                        _stmt_stack[-1].append(value_375)
                        value_376 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_375)
                        if value_376:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_377 = _Cell("pending")
                                    _stmt_stack[-1].append(value_377)
                                    value_378 = _Cell(True)
                                    _stmt_stack[-1].append(value_378)
                                    value_379 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_377, value_378)
                                    _stmt_stack[-1].append(value_379)
                                    local_t2p_l1686_fc54688f4c_379 = _roots.bind(_Cell(value_379))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_381 = local_t2p_l1659_bbf23fe095_10.get()
                                            _stmt_stack[-1].append(value_381)
                                            value_382 = _Cell(value_381)
                                            _stmt_stack[-1].append(value_382)
                                            value_383 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_382)
                                            _stmt_stack[-1].append(value_383)
                                            local_t2p_l1687_333aa36c35_383 = _roots.bind(_Cell(value_383))
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        try:
                                            value_385 = "propertyNames"
                                            value_386 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_385,))
                                            local_t2p_l1688_0a5879c86c_386 = _roots.bind(_Cell(value_386))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        def value_388():
                                            with _roots.heap.scope_context:
                                                with _roots.heap.statement_context:
                                                    value_389 = state.global____npm_cache_packages_e149b34141797f1bdf_9f9ee1bdbc.get()
                                                    _stmt_stack[-1].append(value_389)
                                                    value_390 = _Cell(value_389)
                                                    _stmt_stack[-1].append(value_390)
                                                    value_391 = _Cell("processSchema")
                                                    _stmt_stack[-1].append(value_391)
                                                    value_392 = _Cell("processSchema")
                                                    _stmt_stack[-1].append(value_392)
                                                    value_393 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_390, value_391, value_392)
                                                    _stmt_stack[-1].append(value_393)
                                                    value_394 = _Cell(value_393)
                                                    _stmt_stack[-1].append(value_394)
                                                    value_395 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                    _stmt_stack[-1].append(value_395)
                                                    value_396 = _Cell(value_395)
                                                    _stmt_stack[-1].append(value_396)
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            value_397 = local_t2p_l1660_fd26f1426b_14.get()
                                                            _stmt_stack[-1].append(value_397)
                                                            value_398 = _Cell(value_397)
                                                            _stmt_stack[-1].append(value_398)
                                                            value_399 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_398)
                                                            _stmt_stack[-1].append(value_399)
                                                            value_400 = _Cell(value_399)
                                                            _stmt_stack[-1].append(value_400)
                                                            value_401 = _Cell("keyType")
                                                            _stmt_stack[-1].append(value_401)
                                                            value_402 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_400, value_401)
                                                            _stmt_stack[-1].append(value_402)
                                                            value_403 = _Cell(value_402)
                                                            _stmt_stack[-1].append(value_403)
                                                            value_404 = local_t2p_l1656_22616d5f26_4.get()
                                                            _stmt_stack[-1].append(value_404)
                                                            value_405 = _Cell(value_404)
                                                            _stmt_stack[-1].append(value_405)
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.statement_context:
                                                                    value_406 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                                                    _stmt_stack[-1].append(value_406)
                                                                    local_t2p_l1689_c3f853fbdd_406 = value_406
                                                                    _roots.scopes[-1].append(local_t2p_l1689_c3f853fbdd_406)
                                                                with _roots.heap.statement_context:
                                                                    value_408 = local_t2p_l1689_c3f853fbdd_406
                                                                    value_409 = _Cell(value_408)
                                                                    _stmt_stack[-1].append(value_409)
                                                                    value_410 = local_t2p_l1658_8720df9d88_6.get()
                                                                    _stmt_stack[-1].append(value_410)
                                                                    value_411 = _Cell(value_410)
                                                                    _stmt_stack[-1].append(value_411)
                                                                    value_412 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCopyDataProperties_3927_6916c1250d(state, value_409, value_411)
                                                                with _roots.heap.statement_context:
                                                                    value_413 = local_t2p_l1689_c3f853fbdd_406
                                                                    value_414 = _Cell(value_413)
                                                                    _stmt_stack[-1].append(value_414)
                                                                    value_415 = _Cell("path")
                                                                    _stmt_stack[-1].append(value_415)
                                                                    with _roots.heap.scope_context:
                                                                        try:
                                                                            value_416 = _Vector([], 0)
                                                                            local_t2p_l1690_235914cbbd_416 = _roots.bind(_Cell(value_416))
                                                                        finally:
                                                                            if _stmt_heap.tables:
                                                                                _stmt_heap.work += 1
                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                    _stmt_heap.collect()
                                                                        with _roots.heap.statement_context:
                                                                            value_418 = _roots.keep(local_t2p_l1690_235914cbbd_416)
                                                                            value_419 = _Cell(value_418)
                                                                            _stmt_stack[-1].append(value_419)
                                                                            value_420 = local_t2p_l1658_8720df9d88_6.get()
                                                                            _stmt_stack[-1].append(value_420)
                                                                            value_421 = _Cell(value_420)
                                                                            _stmt_stack[-1].append(value_421)
                                                                            value_422 = _Cell("path")
                                                                            _stmt_stack[-1].append(value_422)
                                                                            value_423 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_421, value_422)
                                                                            _stmt_stack[-1].append(value_423)
                                                                            value_424 = _Cell(value_423)
                                                                            _stmt_stack[-1].append(value_424)
                                                                            value_425 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSpreadInto_288579____b1ff4e4db0(state, value_419, value_424)
                                                                        with _roots.heap.statement_context:
                                                                            value_426 = local_t2p_l1690_235914cbbd_416.get()
                                                                            _stmt_stack[-1].append(value_426)
                                                                            value_427 = "propertyNames"
                                                                            value_428 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_427,))
                                                                            _stmt_stack[-1].append(value_428)
                                                                            value_429 = value_426.capacity
                                                                            try:
                                                                                value_426.cells.append(_Cell(value_428))
                                                                                value_430 = len(value_426.cells)
                                                                                value_426.capacity = value_429 if value_430 <= value_429 else max(value_430, max(1, value_429 * 2))
                                                                                if value_426.capacity != value_429:
                                                                                    value_426.owner = object()
                                                                            except (MemoryError, OverflowError):
                                                                                raise PortableFault(1, None)
                                                                        value_431 = _roots.keep(local_t2p_l1690_235914cbbd_416)
                                                                        value_432 = value_431
                                                                    value_433 = _Cell(value_432)
                                                                    _stmt_stack[-1].append(value_433)
                                                                    value_434 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_433)
                                                                    _stmt_stack[-1].append(value_434)
                                                                    value_435 = _Cell(value_434)
                                                                    _stmt_stack[-1].append(value_435)
                                                                    value_436 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_414, value_415, value_435)
                                                                value_437 = local_t2p_l1689_c3f853fbdd_406
                                                                value_438 = value_437
                                                            value_439 = _Cell(value_438)
                                                            _stmt_stack[-1].append(value_439)
                                                            value_440 = _roots.keep(_Vector([value_403, value_405, value_439], 3))
                                                            local_t2p_l1691_5103abea50_440 = _roots.bind(_Cell(value_440))
                                                        value_442 = _roots.keep(local_t2p_l1691_5103abea50_440)
                                                        value_443 = value_442
                                                    value_444 = _Cell(value_443)
                                                    _stmt_stack[-1].append(value_444)
                                                    value_445 = _Cell("processSchema")
                                                    _stmt_stack[-1].append(value_445)
                                                    value_446 = _Cell(True)
                                                    _stmt_stack[-1].append(value_446)
                                                    value_447 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_394, value_396, value_444, value_445, value_446)
                                                    _stmt_stack[-1].append(value_447)
                                                    local_t2p_l1692_eda90cdc6e_447 = value_447
                                                    _roots.scopes[-1].append(local_t2p_l1692_eda90cdc6e_447)
                                                _stmt_stack.append([])
                                                try:
                                                    value_449 = local_t2p_l1687_333aa36c35_383.get()
                                                    _stmt_stack[-1].append(value_449)
                                                    value_450 = _Cell(value_449)
                                                    _stmt_stack[-1].append(value_450)
                                                    value_451 = local_t2p_l1688_0a5879c86c_386.get()
                                                    _stmt_stack[-1].append(value_451)
                                                    value_452 = _Cell(value_451)
                                                    _stmt_stack[-1].append(value_452)
                                                    value_453 = local_t2p_l1692_eda90cdc6e_447
                                                    value_454 = _Cell(value_453)
                                                    _stmt_stack[-1].append(value_454)
                                                    value_455 = _Cell(True)
                                                    _stmt_stack[-1].append(value_455)
                                                    value_456 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_450, value_452, value_454, value_455)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_457 = local_t2p_l1692_eda90cdc6e_447
                                                value_458 = value_457
                                            return value_458
                                        value_459 = _roots.keep(value_388())
                                        value_460 = value_459
                                _stmt_stack.append([])
                                try:
                                    value_461 = local_t2p_l1686_fc54688f4c_379.get()
                                    _stmt_stack[-1].append(value_461)
                                    value_462 = _Cell(value_461)
                                    _stmt_stack[-1].append(value_462)
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_463 = state.global____npm_cache_packages_e149b34141797f1bdf_4625f17c54.get()
                                            _stmt_stack[-1].append(value_463)
                                            value_464 = _Cell(value_463)
                                            _stmt_stack[-1].append(value_464)
                                            value_465 = _Cell("pendingRecords")
                                            _stmt_stack[-1].append(value_465)
                                            value_466 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_464, value_465)
                                            _stmt_stack[-1].append(value_466)
                                            local_t2p_l1693_155f42afa1_466 = value_466
                                            _roots.scopes[-1].append(local_t2p_l1693_155f42afa1_466)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        _stmt_stack.append([])
                                        try:
                                            value_468 = local_t2p_l1693_155f42afa1_466
                                            value_469 = _Cell(value_468)
                                            _stmt_stack[-1].append(value_469)
                                            value_470 = "get"
                                            value_471 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_470,))
                                            _stmt_stack[-1].append(value_471)
                                            value_472 = _Cell(value_471)
                                            _stmt_stack[-1].append(value_472)
                                            value_473 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_469, value_472)
                                            _stmt_stack[-1].append(value_473)
                                            local_t2p_l1694_652d4f0a7a_473 = value_473
                                            _roots.scopes[-1].append(local_t2p_l1694_652d4f0a7a_473)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        _stmt_stack.append([])
                                        try:
                                            value_475 = local_t2p_l1693_155f42afa1_466
                                            value_476 = _Cell(value_475)
                                            _stmt_stack[-1].append(value_476)
                                            value_477 = local_t2p_l1694_652d4f0a7a_473
                                            value_478 = _Cell(value_477)
                                            _stmt_stack[-1].append(value_478)
                                            value_479 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_476, value_478)
                                            _stmt_stack[-1].append(value_479)
                                            local_t2p_l1695_0aae7a2891_479 = value_479
                                            _roots.scopes[-1].append(local_t2p_l1695_0aae7a2891_479)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_481 = local_t2p_l1695_0aae7a2891_479
                                        value_482 = _Cell(value_481)
                                        _stmt_stack[-1].append(value_482)
                                        value_483 = local_t2p_l1693_155f42afa1_466
                                        value_484 = _Cell(value_483)
                                        _stmt_stack[-1].append(value_484)
                                        value_485 = local_t2p_l1694_652d4f0a7a_473
                                        value_486 = _Cell(value_485)
                                        _stmt_stack[-1].append(value_486)
                                        def value_487():
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_488 = local_t2p_l1656_22616d5f26_4.get()
                                                    value_489 = _Cell(value_488)
                                                    value_490 = _Vector([value_489], 1)
                                                    local_t2p_l1696_7c082f9cd6_490 = _roots.bind(_Cell(value_490))
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_492 = _roots.keep(local_t2p_l1696_7c082f9cd6_490)
                                                value_493 = value_492
                                            return value_493
                                        value_494 = _roots.keep(value_487())
                                        value_495 = _Cell(value_494)
                                        _stmt_stack[-1].append(value_495)
                                        value_496 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_482, value_484, value_486, value_495)
                                        _stmt_stack[-1].append(value_496)
                                        value_497 = value_496
                                    value_498 = _Cell(value_497)
                                    _stmt_stack[-1].append(value_498)
                                    value_499 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_462, value_498)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    value_500 = local_t2p_l1686_fc54688f4c_379.get()
                                    _stmt_stack[-1].append(value_500)
                                    value_501 = _Cell(value_500)
                                    _stmt_stack[-1].append(value_501)
                                    value_502 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_501)
                                    _stmt_stack[-1].append(value_502)
                                    value_503 = _Cell(value_502)
                                    _stmt_stack[-1].append(value_503)
                                    value_504 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_503)
                                    value_505 = not (value_504)
                                    value_506 = value_505
                                    value_507 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_506,))
                                    _stmt_stack[-1].append(value_507)
                                    value_508 = _Cell(value_507)
                                    _stmt_stack[-1].append(value_508)
                                    value_509 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_508)
                                    if value_509:
                                        def value_510():
                                            with _roots.heap.statement_context:
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            with _roots.heap.scope_context:
                                                                try:
                                                                    value_511 = _Vector([], 0)
                                                                    local_t2p_l1697_c311290fba_511 = _roots.bind(_Cell(value_511))
                                                                finally:
                                                                    if _stmt_heap.tables:
                                                                        _stmt_heap.work += 1
                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                            _stmt_heap.collect()
                                                                value_513 = _roots.keep(local_t2p_l1697_c311290fba_511)
                                                                value_514 = value_513
                                                            value_515 = _Cell(value_514)
                                                            _stmt_stack[-1].append(value_515)
                                                            value_516 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_515)
                                                            _stmt_stack[-1].append(value_516)
                                                            local_t2p_l1698_874b103f2b_516 = value_516
                                                            _roots.scopes[-1].append(local_t2p_l1698_874b103f2b_516)
                                                        with _roots.heap.statement_context:
                                                            value_518 = local_t2p_l1686_fc54688f4c_379.get()
                                                            _stmt_stack[-1].append(value_518)
                                                            value_519 = _Cell(value_518)
                                                            _stmt_stack[-1].append(value_519)
                                                            value_520 = local_t2p_l1698_874b103f2b_516
                                                            value_521 = _Cell(value_520)
                                                            _stmt_stack[-1].append(value_521)
                                                            value_522 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_519, value_521)
                                                        value_523 = local_t2p_l1698_874b103f2b_516
                                                        value_524 = value_523
                                                    value_525 = _roots.keep(value_524)
                                            with _roots.heap.statement_context:
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_526 = state.global____npm_cache_packages_e149b34141797f1bdf_4625f17c54.get()
                                                        _stmt_stack[-1].append(value_526)
                                                        value_527 = _Cell(value_526)
                                                        _stmt_stack[-1].append(value_527)
                                                        value_528 = _Cell("pendingRecords")
                                                        _stmt_stack[-1].append(value_528)
                                                        value_529 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_527, value_528)
                                                        _stmt_stack[-1].append(value_529)
                                                        local_t2p_l1699_9ba02651eb_529 = value_529
                                                        _roots.scopes[-1].append(local_t2p_l1699_9ba02651eb_529)
                                                    with _roots.heap.statement_context:
                                                        value_531 = local_t2p_l1699_9ba02651eb_529
                                                        value_532 = _Cell(value_531)
                                                        _stmt_stack[-1].append(value_532)
                                                        value_533 = "set"
                                                        value_534 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_533,))
                                                        _stmt_stack[-1].append(value_534)
                                                        value_535 = _Cell(value_534)
                                                        _stmt_stack[-1].append(value_535)
                                                        value_536 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_532, value_535)
                                                        _stmt_stack[-1].append(value_536)
                                                        local_t2p_l1700_2c73da1af7_536 = value_536
                                                        _roots.scopes[-1].append(local_t2p_l1700_2c73da1af7_536)
                                                    with _roots.heap.statement_context:
                                                        value_538 = local_t2p_l1699_9ba02651eb_529
                                                        value_539 = _Cell(value_538)
                                                        _stmt_stack[-1].append(value_539)
                                                        value_540 = local_t2p_l1700_2c73da1af7_536
                                                        value_541 = _Cell(value_540)
                                                        _stmt_stack[-1].append(value_541)
                                                        value_542 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_539, value_541)
                                                        _stmt_stack[-1].append(value_542)
                                                        local_t2p_l1701_d334225e2d_542 = value_542
                                                        _roots.scopes[-1].append(local_t2p_l1701_d334225e2d_542)
                                                    value_544 = local_t2p_l1701_d334225e2d_542
                                                    value_545 = _Cell(value_544)
                                                    _stmt_stack[-1].append(value_545)
                                                    value_546 = local_t2p_l1699_9ba02651eb_529
                                                    value_547 = _Cell(value_546)
                                                    _stmt_stack[-1].append(value_547)
                                                    value_548 = local_t2p_l1700_2c73da1af7_536
                                                    value_549 = _Cell(value_548)
                                                    _stmt_stack[-1].append(value_549)
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            value_550 = local_t2p_l1656_22616d5f26_4.get()
                                                            _stmt_stack[-1].append(value_550)
                                                            value_551 = _Cell(value_550)
                                                            _stmt_stack[-1].append(value_551)
                                                            value_552 = local_t2p_l1686_fc54688f4c_379.get()
                                                            _stmt_stack[-1].append(value_552)
                                                            value_553 = _Cell(value_552)
                                                            _stmt_stack[-1].append(value_553)
                                                            value_554 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_553)
                                                            _stmt_stack[-1].append(value_554)
                                                            value_555 = _Cell(value_554)
                                                            _stmt_stack[-1].append(value_555)
                                                            value_556 = _roots.keep(_Vector([value_551, value_555], 2))
                                                            local_t2p_l1702_81478edeba_556 = _roots.bind(_Cell(value_556))
                                                        value_558 = _roots.keep(local_t2p_l1702_81478edeba_556)
                                                        value_559 = value_558
                                                    value_560 = _Cell(value_559)
                                                    _stmt_stack[-1].append(value_560)
                                                    value_561 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_545, value_547, value_549, value_560)
                                                    _stmt_stack[-1].append(value_561)
                                                    value_562 = value_561
                                            with _roots.heap.statement_context:
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_563 = local_t2p_l1656_22616d5f26_4.get()
                                                        _stmt_stack[-1].append(value_563)
                                                        value_564 = _Cell(value_563)
                                                        _stmt_stack[-1].append(value_564)
                                                        value_565 = _Cell("deferred")
                                                        _stmt_stack[-1].append(value_565)
                                                        value_566 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_564, value_565)
                                                        _stmt_stack[-1].append(value_566)
                                                        local_t2p_l1703_c1481a5fc4_566 = value_566
                                                        _roots.scopes[-1].append(local_t2p_l1703_c1481a5fc4_566)
                                                    with _roots.heap.statement_context:
                                                        value_568 = local_t2p_l1703_c1481a5fc4_566
                                                        value_569 = _Cell(value_568)
                                                        _stmt_stack[-1].append(value_569)
                                                        value_570 = "push"
                                                        value_571 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_570,))
                                                        _stmt_stack[-1].append(value_571)
                                                        value_572 = _Cell(value_571)
                                                        _stmt_stack[-1].append(value_572)
                                                        value_573 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_569, value_572)
                                                        _stmt_stack[-1].append(value_573)
                                                        local_t2p_l1704_1b585e45bc_573 = value_573
                                                        _roots.scopes[-1].append(local_t2p_l1704_1b585e45bc_573)
                                                    with _roots.heap.statement_context:
                                                        value_575 = local_t2p_l1703_c1481a5fc4_566
                                                        value_576 = _Cell(value_575)
                                                        _stmt_stack[-1].append(value_576)
                                                        value_577 = local_t2p_l1704_1b585e45bc_573
                                                        value_578 = _Cell(value_577)
                                                        _stmt_stack[-1].append(value_578)
                                                        value_579 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_576, value_578)
                                                        _stmt_stack[-1].append(value_579)
                                                        local_t2p_l1705_ce9486d568_579 = value_579
                                                        _roots.scopes[-1].append(local_t2p_l1705_ce9486d568_579)
                                                    value_581 = local_t2p_l1705_ce9486d568_579
                                                    value_582 = _Cell(value_581)
                                                    _stmt_stack[-1].append(value_582)
                                                    value_583 = local_t2p_l1703_c1481a5fc4_566
                                                    value_584 = _Cell(value_583)
                                                    _stmt_stack[-1].append(value_584)
                                                    value_585 = local_t2p_l1704_1b585e45bc_573
                                                    value_586 = _Cell(value_585)
                                                    _stmt_stack[-1].append(value_586)
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            value_587 = _Cell("")
                                                            _stmt_stack[-1].append(value_587)
                                                            value_588 = _Cell(0.0)
                                                            _stmt_stack[-1].append(value_588)
                                                            value_589 = _Cell("() => rewriteKeyNames(ctx)")
                                                            _stmt_stack[-1].append(value_589)
                                                            value_590 = _Cell(False)
                                                            _stmt_stack[-1].append(value_590)
                                                            value_591 = _Cell(True)
                                                            _stmt_stack[-1].append(value_591)
                                                            value_592 = local_t2p_l1656_22616d5f26_4.get()
                                                            _stmt_stack[-1].append(value_592)
                                                            value_593 = _Cell(value_592)
                                                            _stmt_stack[-1].append(value_593)
                                                            def value_594(capture0):
                                                                def invoke(argument1, argument2, argument3, argument4):
                                                                    return unit_d20b8c3527a4.fn____npm_cache_packages_e149b34141797f1bdf_036c87cf70(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                                                def clone():
                                                                    value_595 = capture0.get()
                                                                    value_596 = _storage._copy_e18b50ad06c684(value_595, True)
                                                                    value_597 = _Cell(value_596)
                                                                    return value_594(value_597)
                                                                return _Function(unit_d20b8c3527a4.fn____npm_cache_packages_e149b34141797f1bdf_036c87cf70, invoke, clone, state._function_code(unit_d20b8c3527a4.fn____npm_cache_packages_e149b34141797f1bdf_036c87cf70), (state, capture0,))
                                                            value_598 = _roots.keep(value_594(value_593))
                                                            value_599 = _Cell(value_598)
                                                            _stmt_stack[-1].append(value_599)
                                                            value_600 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_587, value_588, value_589, value_590, value_591, value_599)
                                                            _stmt_stack[-1].append(value_600)
                                                            value_601 = _Cell(value_600)
                                                            _stmt_stack[-1].append(value_601)
                                                            value_602 = _roots.keep(_Vector([value_601], 1))
                                                            local_t2p_l1706_072e590982_602 = _roots.bind(_Cell(value_602))
                                                        value_604 = _roots.keep(local_t2p_l1706_072e590982_602)
                                                        value_605 = value_604
                                                    value_606 = _Cell(value_605)
                                                    _stmt_stack[-1].append(value_606)
                                                    value_607 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_582, value_584, value_586, value_606)
                                                    _stmt_stack[-1].append(value_607)
                                                    value_608 = value_607
                                        value_510()
                                    else:
                                        pass
                                _stmt_stack.append([])
                                try:
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_609 = local_t2p_l1686_fc54688f4c_379.get()
                                            _stmt_stack[-1].append(value_609)
                                            value_610 = _Cell(value_609)
                                            _stmt_stack[-1].append(value_610)
                                            value_611 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_610)
                                            _stmt_stack[-1].append(value_611)
                                            local_t2p_l1707_3c87365ab9_611 = value_611
                                            _roots.scopes[-1].append(local_t2p_l1707_3c87365ab9_611)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        _stmt_stack.append([])
                                        try:
                                            value_613 = local_t2p_l1707_3c87365ab9_611
                                            value_614 = _Cell(value_613)
                                            _stmt_stack[-1].append(value_614)
                                            value_615 = "push"
                                            value_616 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_615,))
                                            _stmt_stack[-1].append(value_616)
                                            value_617 = _Cell(value_616)
                                            _stmt_stack[-1].append(value_617)
                                            value_618 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_614, value_617)
                                            _stmt_stack[-1].append(value_618)
                                            local_t2p_l1708_1a9188ee38_618 = value_618
                                            _roots.scopes[-1].append(local_t2p_l1708_1a9188ee38_618)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        _stmt_stack.append([])
                                        try:
                                            value_620 = local_t2p_l1707_3c87365ab9_611
                                            value_621 = _Cell(value_620)
                                            _stmt_stack[-1].append(value_621)
                                            value_622 = local_t2p_l1708_1a9188ee38_618
                                            value_623 = _Cell(value_622)
                                            _stmt_stack[-1].append(value_623)
                                            value_624 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_621, value_623)
                                            _stmt_stack[-1].append(value_624)
                                            local_t2p_l1709_3be538cd91_624 = value_624
                                            _roots.scopes[-1].append(local_t2p_l1709_3be538cd91_624)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_626 = local_t2p_l1709_3be538cd91_624
                                        value_627 = _Cell(value_626)
                                        _stmt_stack[-1].append(value_627)
                                        value_628 = local_t2p_l1707_3c87365ab9_611
                                        value_629 = _Cell(value_628)
                                        _stmt_stack[-1].append(value_629)
                                        value_630 = local_t2p_l1708_1a9188ee38_618
                                        value_631 = _Cell(value_630)
                                        _stmt_stack[-1].append(value_631)
                                        def value_632():
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_633 = local_t2p_l1655_2e621b3027_3.get()
                                                    value_634 = _Cell(value_633)
                                                    value_635 = _Vector([value_634], 1)
                                                    local_t2p_l1710_9db5d9f9de_635 = _roots.bind(_Cell(value_635))
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_637 = _roots.keep(local_t2p_l1710_9db5d9f9de_635)
                                                value_638 = value_637
                                            return value_638
                                        value_639 = _roots.keep(value_632())
                                        value_640 = _Cell(value_639)
                                        _stmt_stack[-1].append(value_640)
                                        value_641 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_627, value_629, value_631, value_640)
                                        _stmt_stack[-1].append(value_641)
                                        value_642 = value_641
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                        else:
                            pass
                    with _roots.heap.statement_context:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_643 = local_t2p_l1659_bbf23fe095_10.get()
                                _stmt_stack[-1].append(value_643)
                                value_644 = _Cell(value_643)
                                _stmt_stack[-1].append(value_644)
                                value_645 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_644)
                                _stmt_stack[-1].append(value_645)
                                local_t2p_l1711_eff5b67206_645 = value_645
                                _roots.scopes[-1].append(local_t2p_l1711_eff5b67206_645)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            try:
                                value_647 = "additionalProperties"
                                value_648 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_647,))
                                local_t2p_l1712_3c4a552f24_648 = value_648
                                _roots.scopes[-1].append(local_t2p_l1712_3c4a552f24_648)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.scope_context:
                                with _roots.heap.statement_context:
                                    value_650 = state.global____npm_cache_packages_e149b34141797f1bdf_9f9ee1bdbc.get()
                                    _stmt_stack[-1].append(value_650)
                                    value_651 = _Cell(value_650)
                                    _stmt_stack[-1].append(value_651)
                                    value_652 = _Cell("processSchema")
                                    _stmt_stack[-1].append(value_652)
                                    value_653 = _Cell("processSchema")
                                    _stmt_stack[-1].append(value_653)
                                    value_654 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_651, value_652, value_653)
                                    _stmt_stack[-1].append(value_654)
                                    value_655 = _Cell(value_654)
                                    _stmt_stack[-1].append(value_655)
                                    value_656 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                    _stmt_stack[-1].append(value_656)
                                    value_657 = _Cell(value_656)
                                    _stmt_stack[-1].append(value_657)
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_658 = local_t2p_l1660_fd26f1426b_14.get()
                                            _stmt_stack[-1].append(value_658)
                                            value_659 = _Cell(value_658)
                                            _stmt_stack[-1].append(value_659)
                                            value_660 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_659)
                                            _stmt_stack[-1].append(value_660)
                                            value_661 = _Cell(value_660)
                                            _stmt_stack[-1].append(value_661)
                                            value_662 = _Cell("valueType")
                                            _stmt_stack[-1].append(value_662)
                                            value_663 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_661, value_662)
                                            _stmt_stack[-1].append(value_663)
                                            value_664 = _Cell(value_663)
                                            _stmt_stack[-1].append(value_664)
                                            value_665 = local_t2p_l1656_22616d5f26_4.get()
                                            _stmt_stack[-1].append(value_665)
                                            value_666 = _Cell(value_665)
                                            _stmt_stack[-1].append(value_666)
                                            def value_667():
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_668 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                                        _stmt_stack[-1].append(value_668)
                                                        local_t2p_l1713_0e73cc2573_668 = value_668
                                                        _roots.scopes[-1].append(local_t2p_l1713_0e73cc2573_668)
                                                    with _roots.heap.statement_context:
                                                        value_670 = local_t2p_l1713_0e73cc2573_668
                                                        value_671 = _Cell(value_670)
                                                        _stmt_stack[-1].append(value_671)
                                                        value_672 = local_t2p_l1658_8720df9d88_6.get()
                                                        _stmt_stack[-1].append(value_672)
                                                        value_673 = _Cell(value_672)
                                                        _stmt_stack[-1].append(value_673)
                                                        value_674 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCopyDataProperties_3927_6916c1250d(state, value_671, value_673)
                                                    with _roots.heap.statement_context:
                                                        value_675 = local_t2p_l1713_0e73cc2573_668
                                                        value_676 = _Cell(value_675)
                                                        _stmt_stack[-1].append(value_676)
                                                        value_677 = _Cell("path")
                                                        _stmt_stack[-1].append(value_677)
                                                        with _roots.heap.scope_context:
                                                            try:
                                                                value_678 = _Vector([], 0)
                                                                local_t2p_l1714_0656b8ade9_678 = _roots.bind(_Cell(value_678))
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            with _roots.heap.statement_context:
                                                                value_680 = _roots.keep(local_t2p_l1714_0656b8ade9_678)
                                                                value_681 = _Cell(value_680)
                                                                _stmt_stack[-1].append(value_681)
                                                                value_682 = local_t2p_l1658_8720df9d88_6.get()
                                                                _stmt_stack[-1].append(value_682)
                                                                value_683 = _Cell(value_682)
                                                                _stmt_stack[-1].append(value_683)
                                                                value_684 = _Cell("path")
                                                                _stmt_stack[-1].append(value_684)
                                                                value_685 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_683, value_684)
                                                                _stmt_stack[-1].append(value_685)
                                                                value_686 = _Cell(value_685)
                                                                _stmt_stack[-1].append(value_686)
                                                                value_687 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSpreadInto_288579____b1ff4e4db0(state, value_681, value_686)
                                                            with _roots.heap.statement_context:
                                                                value_688 = local_t2p_l1714_0656b8ade9_678.get()
                                                                _stmt_stack[-1].append(value_688)
                                                                value_689 = "additionalProperties"
                                                                value_690 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_689,))
                                                                _stmt_stack[-1].append(value_690)
                                                                value_691 = value_688.capacity
                                                                try:
                                                                    value_688.cells.append(_Cell(value_690))
                                                                    value_692 = len(value_688.cells)
                                                                    value_688.capacity = value_691 if value_692 <= value_691 else max(value_692, max(1, value_691 * 2))
                                                                    if value_688.capacity != value_691:
                                                                        value_688.owner = object()
                                                                except (MemoryError, OverflowError):
                                                                    raise PortableFault(1, None)
                                                            value_693 = _roots.keep(local_t2p_l1714_0656b8ade9_678)
                                                            value_694 = value_693
                                                        value_695 = _Cell(value_694)
                                                        _stmt_stack[-1].append(value_695)
                                                        value_696 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_695)
                                                        _stmt_stack[-1].append(value_696)
                                                        value_697 = _Cell(value_696)
                                                        _stmt_stack[-1].append(value_697)
                                                        value_698 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_676, value_677, value_697)
                                                    value_699 = local_t2p_l1713_0e73cc2573_668
                                                    value_700 = value_699
                                                return value_700
                                            value_701 = _roots.keep(value_667())
                                            value_702 = _Cell(value_701)
                                            _stmt_stack[-1].append(value_702)
                                            value_703 = _roots.keep(_Vector([value_664, value_666, value_702], 3))
                                            local_t2p_l1715_87f095d5a5_703 = _roots.bind(_Cell(value_703))
                                        value_705 = _roots.keep(local_t2p_l1715_87f095d5a5_703)
                                        value_706 = value_705
                                    value_707 = _Cell(value_706)
                                    _stmt_stack[-1].append(value_707)
                                    value_708 = _Cell("processSchema")
                                    _stmt_stack[-1].append(value_708)
                                    value_709 = _Cell(True)
                                    _stmt_stack[-1].append(value_709)
                                    value_710 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_655, value_657, value_707, value_708, value_709)
                                    _stmt_stack[-1].append(value_710)
                                    local_t2p_l1716_01c8f5e0f8_710 = value_710
                                    _roots.scopes[-1].append(local_t2p_l1716_01c8f5e0f8_710)
                                _stmt_stack.append([])
                                try:
                                    value_712 = local_t2p_l1711_eff5b67206_645
                                    value_713 = _Cell(value_712)
                                    _stmt_stack[-1].append(value_713)
                                    value_714 = local_t2p_l1712_3c4a552f24_648
                                    value_715 = _Cell(value_714)
                                    _stmt_stack[-1].append(value_715)
                                    value_716 = local_t2p_l1716_01c8f5e0f8_710
                                    value_717 = _Cell(value_716)
                                    _stmt_stack[-1].append(value_717)
                                    value_718 = _Cell(True)
                                    _stmt_stack[-1].append(value_718)
                                    value_719 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_713, value_715, value_717, value_718)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_720 = local_t2p_l1716_01c8f5e0f8_710
                                value_721 = value_720
                            value_722 = _roots.keep(value_721)
            _stmt_stack.append([])
            try:
                value_723 = local_t2p_l1663_6fcafa651f_26
                value_724 = _Cell(value_723)
                _stmt_stack[-1].append(value_724)
                value_725 = local_t2p_l1661_52dbb4c987_18
                value_726 = _Cell(value_725)
                _stmt_stack[-1].append(value_726)
                value_727 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_726)
                _stmt_stack[-1].append(value_727)
                value_728 = _Cell(value_727)
                _stmt_stack[-1].append(value_728)
                value_729 = _Cell("_zod")
                _stmt_stack[-1].append(value_729)
                value_730 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_728, value_729)
                _stmt_stack[-1].append(value_730)
                value_731 = _Cell(value_730)
                _stmt_stack[-1].append(value_731)
                value_732 = _Cell("values")
                _stmt_stack[-1].append(value_732)
                value_733 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_731, value_732)
                _stmt_stack[-1].append(value_733)
                value_734 = _Cell(value_733)
                _stmt_stack[-1].append(value_734)
                value_735 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_724, value_734)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_736 = local_t2p_l1664_c9faccc141_30.get()
                _stmt_stack[-1].append(value_736)
                value_737 = _Cell(value_736)
                _stmt_stack[-1].append(value_737)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_738 = local_t2p_l1656_22616d5f26_4.get()
                        _stmt_stack[-1].append(value_738)
                        value_739 = _Cell(value_738)
                        _stmt_stack[-1].append(value_739)
                        value_740 = _Cell("io")
                        _stmt_stack[-1].append(value_740)
                        value_741 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_739, value_740)
                        _stmt_stack[-1].append(value_741)
                        value_742 = _Cell(value_741)
                        _stmt_stack[-1].append(value_742)
                        value_743 = "input"
                        value_744 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_743,))
                        _stmt_stack[-1].append(value_744)
                        value_745 = _Cell(value_744)
                        _stmt_stack[-1].append(value_745)
                        value_746 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_742, value_745)
                        value_747 = value_746
                        value_748 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_747,))
                        _stmt_stack[-1].append(value_748)
                        local_t2p_l1717_aa343da678_748 = value_748
                        _roots.scopes[-1].append(local_t2p_l1717_aa343da678_748)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_750 = local_t2p_l1717_aa343da678_748
                    value_751 = _Cell(value_750)
                    _stmt_stack[-1].append(value_751)
                    value_752 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_751)
                    if value_752:
                        value_754 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_json_schema_processors_js:15374")
                        _stmt_stack[-1].append(value_754)
                        value_755 = _Cell("inputOptin")
                        _stmt_stack[-1].append(value_755)
                        value_756 = _Cell(1.0)
                        _stmt_stack[-1].append(value_756)
                        value_757 = _Cell("function inputOptin(schema) {\n    const def = schema._zod.def;\n    if (def.type === \"pipe\" && def.in._zod.traits.has(\"$ZodTransform\")) {\n        return inputOptin(def.out);\n    }\n    if (def.type === \"catch\") {\n        return inputOptin(def.innerType);\n    }\n    return schema._zod.optin;\n}")
                        _stmt_stack[-1].append(value_757)
                        value_758 = _Cell(True)
                        _stmt_stack[-1].append(value_758)
                        value_759 = _Cell(True)
                        _stmt_stack[-1].append(value_759)
                        def value_760():
                            def invoke(argument0, argument1, argument2, argument3):
                                return unit_b4c1e60142c7.fn____npm_cache_packages_e149b34141797f1bdf_bd6fe2e23d(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                            def clone():
                                return value_760()
                            return _Function(unit_b4c1e60142c7.fn____npm_cache_packages_e149b34141797f1bdf_bd6fe2e23d, invoke, clone, state._function_code(unit_b4c1e60142c7.fn____npm_cache_packages_e149b34141797f1bdf_bd6fe2e23d), (state, ))
                        value_761 = _roots.keep(value_760())
                        value_762 = _Cell(value_761)
                        _stmt_stack[-1].append(value_762)
                        value_763 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_754, value_755, value_756, value_757, value_758, value_759, value_762)
                        _stmt_stack[-1].append(value_763)
                        value_764 = _Cell(value_763)
                        _stmt_stack[-1].append(value_764)
                        value_765 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_765)
                        value_766 = _Cell(value_765)
                        _stmt_stack[-1].append(value_766)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_767 = local_t2p_l1660_fd26f1426b_14.get()
                                _stmt_stack[-1].append(value_767)
                                value_768 = _Cell(value_767)
                                _stmt_stack[-1].append(value_768)
                                value_769 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_768)
                                _stmt_stack[-1].append(value_769)
                                value_770 = _Cell(value_769)
                                _stmt_stack[-1].append(value_770)
                                value_771 = _Cell("valueType")
                                _stmt_stack[-1].append(value_771)
                                value_772 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_770, value_771)
                                _stmt_stack[-1].append(value_772)
                                value_773 = _Cell(value_772)
                                _stmt_stack[-1].append(value_773)
                                value_774 = _roots.keep(_Vector([value_773], 1))
                                local_t2p_l1718_b778939fb9_774 = _roots.bind(_Cell(value_774))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_776 = _roots.keep(local_t2p_l1718_b778939fb9_774)
                            value_777 = value_776
                        value_778 = _Cell(value_777)
                        _stmt_stack[-1].append(value_778)
                        value_779 = _Cell("inputOptin")
                        _stmt_stack[-1].append(value_779)
                        value_780 = _Cell(True)
                        _stmt_stack[-1].append(value_780)
                        value_781 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_764, value_766, value_778, value_779, value_780)
                        _stmt_stack[-1].append(value_781)
                        value_782 = _Cell(value_781)
                        _stmt_stack[-1].append(value_782)
                        value_783 = _Cell("undefined")
                        _stmt_stack[-1].append(value_783)
                        value_784 = _Cell(True)
                        _stmt_stack[-1].append(value_784)
                        value_785 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_783, value_784)
                        _stmt_stack[-1].append(value_785)
                        value_786 = _Cell(value_785)
                        _stmt_stack[-1].append(value_786)
                        value_787 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_782, value_786)
                        value_788 = not (value_787)
                        value_789 = value_788
                        value_790 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_789,))
                        _stmt_stack[-1].append(value_790)
                        value_753 = value_790
                    else:
                        value_791 = local_t2p_l1717_aa343da678_748
                        value_753 = value_791
                    value_792 = _roots.keep(value_753)
                value_793 = _Cell(value_792)
                _stmt_stack[-1].append(value_793)
                value_794 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_737, value_793)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_795 = local_t2p_l1663_6fcafa651f_26
                        value_796 = _Cell(value_795)
                        _stmt_stack[-1].append(value_796)
                        value_797 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_796)
                        _stmt_stack[-1].append(value_797)
                        local_t2p_l1719_f3dbdfe22f_797 = _roots.bind(_Cell(value_797))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        while True:
                            try:
                                value_799 = True
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            if not value_799:
                                break
                            try:
                                _stmt_stack.append([])
                                try:
                                    value_800 = local_t2p_l1719_f3dbdfe22f_797.get()
                                    _stmt_stack[-1].append(value_800)
                                    value_801 = _Cell(value_800)
                                    _stmt_stack[-1].append(value_801)
                                    value_802 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_801)
                                    if value_802:
                                        def value_803():
                                            _stmt_stack.append([])
                                            try:
                                                value_804 = local_t2p_l1660_fd26f1426b_14.get()
                                                _stmt_stack[-1].append(value_804)
                                                value_805 = _Cell(value_804)
                                                _stmt_stack[-1].append(value_805)
                                                value_806 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_805)
                                                _stmt_stack[-1].append(value_806)
                                                value_807 = _Cell(value_806)
                                                _stmt_stack[-1].append(value_807)
                                                value_808 = _Cell("partial")
                                                _stmt_stack[-1].append(value_808)
                                                value_809 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_807, value_808)
                                                _stmt_stack[-1].append(value_809)
                                                value_810 = _Cell(value_809)
                                                _stmt_stack[-1].append(value_810)
                                                value_811 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_810)
                                                value_812 = not (value_811)
                                                value_813 = value_812
                                                value_814 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_813,))
                                                _stmt_stack[-1].append(value_814)
                                                local_t2p_l1719_f3dbdfe22f_797.value = value_814
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_803()
                                    else:
                                        def value_815():
                                            _stmt_stack.append([])
                                            try:
                                                raise _Break()
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_815()
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_816 = local_t2p_l1719_f3dbdfe22f_797.get()
                                    _stmt_stack[-1].append(value_816)
                                    value_817 = _Cell(value_816)
                                    _stmt_stack[-1].append(value_817)
                                    value_818 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_817)
                                    if value_818:
                                        def value_819():
                                            _stmt_stack.append([])
                                            try:
                                                value_820 = local_t2p_l1664_c9faccc141_30.get()
                                                _stmt_stack[-1].append(value_820)
                                                value_821 = _Cell(value_820)
                                                _stmt_stack[-1].append(value_821)
                                                value_822 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_821)
                                                _stmt_stack[-1].append(value_822)
                                                value_823 = _Cell(value_822)
                                                _stmt_stack[-1].append(value_823)
                                                value_824 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_823)
                                                value_825 = not (value_824)
                                                value_826 = value_825
                                                value_827 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_826,))
                                                _stmt_stack[-1].append(value_827)
                                                local_t2p_l1719_f3dbdfe22f_797.value = value_827
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_819()
                                    else:
                                        def value_828():
                                            _stmt_stack.append([])
                                            try:
                                                raise _Break()
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_828()
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    raise _Break()
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                            except _Continue:
                                pass
                            except _Break:
                                break
                            try:
                                pass
                            except _Continue:
                                continue
                            except _Break:
                                break
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_829 = local_t2p_l1719_f3dbdfe22f_797.get()
                    _stmt_stack[-1].append(value_829)
                    value_830 = value_829
                value_831 = _Cell(value_830)
                _stmt_stack[-1].append(value_831)
                value_832 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_831)
                if value_832:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_833 = _Cell("validKeyValues")
                            _stmt_stack[-1].append(value_833)
                            value_834 = _Cell(False)
                            _stmt_stack[-1].append(value_834)
                            value_835 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_833, value_834)
                            _stmt_stack[-1].append(value_835)
                            local_t2p_l1720_a205effc23_835 = _roots.bind(_Cell(value_835))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_837 = local_t2p_l1720_a205effc23_835.get()
                            _stmt_stack[-1].append(value_837)
                            value_838 = _Cell(value_837)
                            _stmt_stack[-1].append(value_838)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    with _roots.heap.scope_context:
                                        try:
                                            value_839 = _Vector([], 0)
                                            local_t2p_l1721_2091e83c55_839 = _roots.bind(_Cell(value_839))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        _stmt_stack.append([])
                                        try:
                                            value_841 = _roots.keep(local_t2p_l1721_2091e83c55_839)
                                            value_842 = _Cell(value_841)
                                            _stmt_stack[-1].append(value_842)
                                            value_843 = local_t2p_l1663_6fcafa651f_26
                                            value_844 = _Cell(value_843)
                                            _stmt_stack[-1].append(value_844)
                                            value_845 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_844)
                                            _stmt_stack[-1].append(value_845)
                                            value_846 = _Cell(value_845)
                                            _stmt_stack[-1].append(value_846)
                                            value_847 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSpreadInto_288579____b1ff4e4db0(state, value_842, value_846)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_848 = _roots.keep(local_t2p_l1721_2091e83c55_839)
                                        value_849 = value_848
                                    value_850 = _Cell(value_849)
                                    _stmt_stack[-1].append(value_850)
                                    value_851 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_850)
                                    _stmt_stack[-1].append(value_851)
                                    local_t2p_l1722_6f7e1af8a8_851 = value_851
                                    _roots.scopes[-1].append(local_t2p_l1722_6f7e1af8a8_851)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_853 = local_t2p_l1722_6f7e1af8a8_851
                                    value_854 = _Cell(value_853)
                                    _stmt_stack[-1].append(value_854)
                                    value_855 = "filter"
                                    value_856 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_855,))
                                    _stmt_stack[-1].append(value_856)
                                    value_857 = _Cell(value_856)
                                    _stmt_stack[-1].append(value_857)
                                    value_858 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_854, value_857)
                                    _stmt_stack[-1].append(value_858)
                                    local_t2p_l1723_8c3b309948_858 = value_858
                                    _roots.scopes[-1].append(local_t2p_l1723_8c3b309948_858)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_860 = local_t2p_l1722_6f7e1af8a8_851
                                    value_861 = _Cell(value_860)
                                    _stmt_stack[-1].append(value_861)
                                    value_862 = local_t2p_l1723_8c3b309948_858
                                    value_863 = _Cell(value_862)
                                    _stmt_stack[-1].append(value_863)
                                    value_864 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_861, value_863)
                                    _stmt_stack[-1].append(value_864)
                                    local_t2p_l1724_6f8d172757_864 = value_864
                                    _roots.scopes[-1].append(local_t2p_l1724_6f8d172757_864)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_866 = local_t2p_l1724_6f8d172757_864
                                value_867 = _Cell(value_866)
                                _stmt_stack[-1].append(value_867)
                                value_868 = local_t2p_l1722_6f7e1af8a8_851
                                value_869 = _Cell(value_868)
                                _stmt_stack[-1].append(value_869)
                                value_870 = local_t2p_l1723_8c3b309948_858
                                value_871 = _Cell(value_870)
                                _stmt_stack[-1].append(value_871)
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_872 = _Cell("")
                                        _stmt_stack[-1].append(value_872)
                                        value_873 = _Cell(1.0)
                                        _stmt_stack[-1].append(value_873)
                                        value_874 = _Cell("(v) => typeof v === \"string\" || typeof v === \"number\"")
                                        _stmt_stack[-1].append(value_874)
                                        value_875 = _Cell(False)
                                        _stmt_stack[-1].append(value_875)
                                        value_876 = _Cell(True)
                                        _stmt_stack[-1].append(value_876)
                                        def value_877():
                                            def invoke(argument0, argument1, argument2, argument3):
                                                return unit_d7b99a5941fd.fn____npm_cache_packages_e149b34141797f1bdf_ef343372c7(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                            def clone():
                                                return value_877()
                                            return _Function(unit_d7b99a5941fd.fn____npm_cache_packages_e149b34141797f1bdf_ef343372c7, invoke, clone, state._function_code(unit_d7b99a5941fd.fn____npm_cache_packages_e149b34141797f1bdf_ef343372c7), (state, ))
                                        value_878 = _roots.keep(value_877())
                                        value_879 = _Cell(value_878)
                                        _stmt_stack[-1].append(value_879)
                                        value_880 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_872, value_873, value_874, value_875, value_876, value_879)
                                        _stmt_stack[-1].append(value_880)
                                        value_881 = _Cell(value_880)
                                        _stmt_stack[-1].append(value_881)
                                        value_882 = _roots.keep(_Vector([value_881], 1))
                                        local_t2p_l1725_8f6917fb6b_882 = _roots.bind(_Cell(value_882))
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_884 = _roots.keep(local_t2p_l1725_8f6917fb6b_882)
                                    value_885 = value_884
                                value_886 = _Cell(value_885)
                                _stmt_stack[-1].append(value_886)
                                value_887 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_867, value_869, value_871, value_886)
                                _stmt_stack[-1].append(value_887)
                                value_888 = value_887
                            value_889 = _Cell(value_888)
                            _stmt_stack[-1].append(value_889)
                            value_890 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_838, value_889)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        with _roots.heap.statement_context:
                            value_891 = local_t2p_l1720_a205effc23_835.get()
                            _stmt_stack[-1].append(value_891)
                            value_892 = _Cell(value_891)
                            _stmt_stack[-1].append(value_892)
                            value_893 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_892)
                            _stmt_stack[-1].append(value_893)
                            value_894 = _Cell(value_893)
                            _stmt_stack[-1].append(value_894)
                            value_895 = _Cell("length")
                            _stmt_stack[-1].append(value_895)
                            value_896 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_894, value_895)
                            _stmt_stack[-1].append(value_896)
                            value_897 = _Cell(value_896)
                            _stmt_stack[-1].append(value_897)
                            value_898 = 0.0
                            value_899 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_898,))
                            _stmt_stack[-1].append(value_899)
                            value_900 = _Cell(value_899)
                            _stmt_stack[-1].append(value_900)
                            value_901 = _Cell("Gt")
                            _stmt_stack[-1].append(value_901)
                            value_902 = unit_232313f05355.fn_t2p_rt_core_ts_jsRelational_367694____976b4adf7a(state, value_897, value_900, value_901)
                            value_903 = value_902
                            value_904 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_903,))
                            _stmt_stack[-1].append(value_904)
                            value_905 = _Cell(value_904)
                            _stmt_stack[-1].append(value_905)
                            value_906 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_905)
                            if value_906:
                                with _roots.heap.statement_context:
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_907 = local_t2p_l1659_bbf23fe095_10.get()
                                            _stmt_stack[-1].append(value_907)
                                            value_908 = _Cell(value_907)
                                            _stmt_stack[-1].append(value_908)
                                            value_909 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_908)
                                            _stmt_stack[-1].append(value_909)
                                            local_t2p_l1726_00abcf0e1f_909 = _roots.bind(_Cell(value_909))
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        try:
                                            value_911 = "required"
                                            value_912 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_911,))
                                            local_t2p_l1727_5c9ab8bba3_912 = _roots.bind(_Cell(value_912))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        def value_914():
                                            with _roots.heap.scope_context:
                                                with _roots.heap.statement_context:
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            value_915 = local_t2p_l1720_a205effc23_835.get()
                                                            _stmt_stack[-1].append(value_915)
                                                            value_916 = _Cell(value_915)
                                                            _stmt_stack[-1].append(value_916)
                                                            value_917 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_916)
                                                            _stmt_stack[-1].append(value_917)
                                                            local_t2p_l1728_bc9a76fea5_917 = value_917
                                                            _roots.scopes[-1].append(local_t2p_l1728_bc9a76fea5_917)
                                                        with _roots.heap.statement_context:
                                                            value_919 = local_t2p_l1728_bc9a76fea5_917
                                                            value_920 = _Cell(value_919)
                                                            _stmt_stack[-1].append(value_920)
                                                            value_921 = "map"
                                                            value_922 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_921,))
                                                            _stmt_stack[-1].append(value_922)
                                                            value_923 = _Cell(value_922)
                                                            _stmt_stack[-1].append(value_923)
                                                            value_924 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_920, value_923)
                                                            _stmt_stack[-1].append(value_924)
                                                            local_t2p_l1729_d5fb8267a7_924 = value_924
                                                            _roots.scopes[-1].append(local_t2p_l1729_d5fb8267a7_924)
                                                        with _roots.heap.statement_context:
                                                            value_926 = local_t2p_l1728_bc9a76fea5_917
                                                            value_927 = _Cell(value_926)
                                                            _stmt_stack[-1].append(value_927)
                                                            value_928 = local_t2p_l1729_d5fb8267a7_924
                                                            value_929 = _Cell(value_928)
                                                            _stmt_stack[-1].append(value_929)
                                                            value_930 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_927, value_929)
                                                            _stmt_stack[-1].append(value_930)
                                                            local_t2p_l1730_05bb28ad5a_930 = value_930
                                                            _roots.scopes[-1].append(local_t2p_l1730_05bb28ad5a_930)
                                                        value_932 = local_t2p_l1730_05bb28ad5a_930
                                                        value_933 = _Cell(value_932)
                                                        _stmt_stack[-1].append(value_933)
                                                        value_934 = local_t2p_l1728_bc9a76fea5_917
                                                        value_935 = _Cell(value_934)
                                                        _stmt_stack[-1].append(value_935)
                                                        value_936 = local_t2p_l1729_d5fb8267a7_924
                                                        value_937 = _Cell(value_936)
                                                        _stmt_stack[-1].append(value_937)
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_938 = _Cell("String")
                                                                _stmt_stack[-1].append(value_938)
                                                                value_939 = _Cell(True)
                                                                _stmt_stack[-1].append(value_939)
                                                                value_940 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_938, value_939)
                                                                _stmt_stack[-1].append(value_940)
                                                                value_941 = _Cell(value_940)
                                                                _stmt_stack[-1].append(value_941)
                                                                value_942 = _roots.keep(_Vector([value_941], 1))
                                                                local_t2p_l1731_c24e0893ea_942 = _roots.bind(_Cell(value_942))
                                                            value_944 = _roots.keep(local_t2p_l1731_c24e0893ea_942)
                                                            value_945 = value_944
                                                        value_946 = _Cell(value_945)
                                                        _stmt_stack[-1].append(value_946)
                                                        value_947 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_933, value_935, value_937, value_946)
                                                        _stmt_stack[-1].append(value_947)
                                                        value_948 = value_947
                                                    local_t2p_l1732_87c7f8248c_948 = value_948
                                                    _roots.scopes[-1].append(local_t2p_l1732_87c7f8248c_948)
                                                _stmt_stack.append([])
                                                try:
                                                    value_950 = local_t2p_l1726_00abcf0e1f_909.get()
                                                    _stmt_stack[-1].append(value_950)
                                                    value_951 = _Cell(value_950)
                                                    _stmt_stack[-1].append(value_951)
                                                    value_952 = local_t2p_l1727_5c9ab8bba3_912.get()
                                                    _stmt_stack[-1].append(value_952)
                                                    value_953 = _Cell(value_952)
                                                    _stmt_stack[-1].append(value_953)
                                                    value_954 = local_t2p_l1732_87c7f8248c_948
                                                    value_955 = _Cell(value_954)
                                                    _stmt_stack[-1].append(value_955)
                                                    value_956 = _Cell(True)
                                                    _stmt_stack[-1].append(value_956)
                                                    value_957 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_951, value_953, value_955, value_956)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_958 = local_t2p_l1732_87c7f8248c_948
                                                value_959 = value_958
                                            return value_959
                                        value_960 = _roots.keep(value_914())
                                        value_961 = value_960
                            else:
                                pass
                else:
                    pass
            _stmt_stack.append([])
            try:
                value_962 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_962)
                raise _Return(value_962)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_e5591fd7df = False
def fn____npm_cache_packages_e149b34141797f1bdf_e5591fd7df(state, local_t2p_l1939_9246affe1b_0, local_t2p_l1940_2435d75da1_1, local_t2p_l1941_e81d1b1fb1_2, local_t2p_l1942_30afcc0432_3, local_t2p_l1943_6e28042bce_4, local_t2p_l1944_e286f8afbd_5, local_t2p_l1945_c177fcdab3_6):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_e5591fd7df"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_e5591fd7df, unit_1cd8e40752bf, unit_232313f05355, unit_5f1acd6a945c, unit_7b3fe7ddb961, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_e5591fd7df:
        from pcc_npm_zod.units.v4.core import to_json_schema_2660ebdc59 as unit_1cd8e40752bf
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_e5591fd7df = True
    with state._heap.frame(state, (local_t2p_l1939_9246affe1b_0, local_t2p_l1940_2435d75da1_1, local_t2p_l1941_e81d1b1fb1_2, local_t2p_l1942_30afcc0432_3, local_t2p_l1943_6e28042bce_4, local_t2p_l1944_e286f8afbd_5, local_t2p_l1945_c177fcdab3_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = _Cell("def")
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(False)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_8, value_9)
                _stmt_stack[-1].append(value_10)
                local_t2p_l1946_3867da3718_10 = value_10
                _roots.scopes[-1].append(local_t2p_l1946_3867da3718_10)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_12 = _Cell("seen")
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(False)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                local_t2p_l1947_7d23d56ec0_14 = value_14
                _roots.scopes[-1].append(local_t2p_l1947_7d23d56ec0_14)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_16 = local_t2p_l1946_3867da3718_10
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l1942_30afcc0432_3.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell("_zod")
                _stmt_stack[-1].append(value_20)
                value_21 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_19, value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell("def")
                _stmt_stack[-1].append(value_23)
                value_24 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_22, value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_17, value_25)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_27 = state.global____npm_cache_packages_e149b34141797f1bdf_9f9ee1bdbc.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell("processSchema")
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell("processSchema")
                _stmt_stack[-1].append(value_30)
                value_31 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_28, value_29, value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_35 = local_t2p_l1946_3867da3718_10
                        value_36 = _Cell(value_35)
                        _stmt_stack[-1].append(value_36)
                        value_37 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_36)
                        _stmt_stack[-1].append(value_37)
                        value_38 = _Cell(value_37)
                        _stmt_stack[-1].append(value_38)
                        value_39 = _Cell("innerType")
                        _stmt_stack[-1].append(value_39)
                        value_40 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_38, value_39)
                        _stmt_stack[-1].append(value_40)
                        value_41 = _Cell(value_40)
                        _stmt_stack[-1].append(value_41)
                        value_42 = local_t2p_l1943_6e28042bce_4.get()
                        _stmt_stack[-1].append(value_42)
                        value_43 = _Cell(value_42)
                        _stmt_stack[-1].append(value_43)
                        value_44 = local_t2p_l1945_c177fcdab3_6.get()
                        _stmt_stack[-1].append(value_44)
                        value_45 = _Cell(value_44)
                        _stmt_stack[-1].append(value_45)
                        value_46 = _roots.keep(_Vector([value_41, value_43, value_45], 3))
                        local_t2p_l1948_3a6e1f72a0_46 = _roots.bind(_Cell(value_46))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_48 = _roots.keep(local_t2p_l1948_3a6e1f72a0_46)
                    value_49 = value_48
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = _Cell("processSchema")
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell(True)
                _stmt_stack[-1].append(value_52)
                value_53 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_32, value_34, value_50, value_51, value_52)
                _stmt_stack[-1].append(value_53)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_54 = local_t2p_l1947_7d23d56ec0_14
                value_55 = _Cell(value_54)
                _stmt_stack[-1].append(value_55)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_56 = local_t2p_l1943_6e28042bce_4.get()
                        _stmt_stack[-1].append(value_56)
                        value_57 = _Cell(value_56)
                        _stmt_stack[-1].append(value_57)
                        value_58 = _Cell("seen")
                        _stmt_stack[-1].append(value_58)
                        value_59 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_57, value_58)
                        _stmt_stack[-1].append(value_59)
                        local_t2p_l1949_63bca7a4ee_59 = value_59
                        _roots.scopes[-1].append(local_t2p_l1949_63bca7a4ee_59)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_61 = local_t2p_l1949_63bca7a4ee_59
                        value_62 = _Cell(value_61)
                        _stmt_stack[-1].append(value_62)
                        value_63 = "get"
                        value_64 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_63,))
                        _stmt_stack[-1].append(value_64)
                        value_65 = _Cell(value_64)
                        _stmt_stack[-1].append(value_65)
                        value_66 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_62, value_65)
                        _stmt_stack[-1].append(value_66)
                        local_t2p_l1950_d33c759ad1_66 = value_66
                        _roots.scopes[-1].append(local_t2p_l1950_d33c759ad1_66)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_68 = local_t2p_l1949_63bca7a4ee_59
                        value_69 = _Cell(value_68)
                        _stmt_stack[-1].append(value_69)
                        value_70 = local_t2p_l1950_d33c759ad1_66
                        value_71 = _Cell(value_70)
                        _stmt_stack[-1].append(value_71)
                        value_72 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_69, value_71)
                        _stmt_stack[-1].append(value_72)
                        local_t2p_l1951_7cd0ef6037_72 = value_72
                        _roots.scopes[-1].append(local_t2p_l1951_7cd0ef6037_72)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_74 = local_t2p_l1951_7cd0ef6037_72
                    value_75 = _Cell(value_74)
                    _stmt_stack[-1].append(value_75)
                    value_76 = local_t2p_l1949_63bca7a4ee_59
                    value_77 = _Cell(value_76)
                    _stmt_stack[-1].append(value_77)
                    value_78 = local_t2p_l1950_d33c759ad1_66
                    value_79 = _Cell(value_78)
                    _stmt_stack[-1].append(value_79)
                    with _roots.heap.scope_context:
                        try:
                            value_80 = local_t2p_l1942_30afcc0432_3.get()
                            value_81 = _Cell(value_80)
                            value_82 = _Vector([value_81], 1)
                            local_t2p_l1952_f207d3ada9_82 = _roots.bind(_Cell(value_82))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_84 = _roots.keep(local_t2p_l1952_f207d3ada9_82)
                        value_85 = value_84
                    value_86 = _Cell(value_85)
                    _stmt_stack[-1].append(value_86)
                    value_87 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_75, value_77, value_79, value_86)
                    _stmt_stack[-1].append(value_87)
                    value_88 = value_87
                value_89 = _Cell(value_88)
                _stmt_stack[-1].append(value_89)
                value_90 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_55, value_89)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_91 = local_t2p_l1947_7d23d56ec0_14
                        value_92 = _Cell(value_91)
                        _stmt_stack[-1].append(value_92)
                        value_93 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_92)
                        _stmt_stack[-1].append(value_93)
                        local_t2p_l1953_75368baa4c_93 = value_93
                        _roots.scopes[-1].append(local_t2p_l1953_75368baa4c_93)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_95 = "ref"
                        value_96 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_95,))
                        local_t2p_l1954_9e156839e7_96 = value_96
                        _roots.scopes[-1].append(local_t2p_l1954_9e156839e7_96)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_98 = local_t2p_l1946_3867da3718_10
                            value_99 = _Cell(value_98)
                            _stmt_stack[-1].append(value_99)
                            value_100 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_99)
                            _stmt_stack[-1].append(value_100)
                            value_101 = _Cell(value_100)
                            _stmt_stack[-1].append(value_101)
                            value_102 = _Cell("innerType")
                            _stmt_stack[-1].append(value_102)
                            value_103 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_101, value_102)
                            _stmt_stack[-1].append(value_103)
                            local_t2p_l1955_a305959a88_103 = value_103
                            _roots.scopes[-1].append(local_t2p_l1955_a305959a88_103)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_105 = local_t2p_l1953_75368baa4c_93
                            value_106 = _Cell(value_105)
                            _stmt_stack[-1].append(value_106)
                            value_107 = local_t2p_l1954_9e156839e7_96
                            value_108 = _Cell(value_107)
                            _stmt_stack[-1].append(value_108)
                            value_109 = local_t2p_l1955_a305959a88_103
                            value_110 = _Cell(value_109)
                            _stmt_stack[-1].append(value_110)
                            value_111 = _Cell(True)
                            _stmt_stack[-1].append(value_111)
                            value_112 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_106, value_108, value_110, value_111)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_113 = local_t2p_l1955_a305959a88_103
                        value_114 = value_113
                    value_115 = _roots.keep(value_114)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_116 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_116)
                return value_116
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_2bdf766087 = False
def fn____npm_cache_packages_e149b34141797f1bdf_2bdf766087(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_2bdf766087"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_2bdf766087, unit_0ff292b212bb
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_2bdf766087:
        from pcc_npm_zod.units.v4.core import json_schema_processors_4f9652e92f as unit_0ff292b212bb
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_2bdf766087 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_d6abc7d22e.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn____npm_cache_packages_e149b34141797f1bdf_3ae32f51ac = False
def fn____npm_cache_packages_e149b34141797f1bdf_3ae32f51ac(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_3ae32f51ac"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_3ae32f51ac, unit_0ff292b212bb
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_3ae32f51ac:
        from pcc_npm_zod.units.v4.core import json_schema_processors_4f9652e92f as unit_0ff292b212bb
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_3ae32f51ac = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_4414e96a18.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn____npm_cache_packages_e149b34141797f1bdf_d6557e0b14 = False
def fn____npm_cache_packages_e149b34141797f1bdf_d6557e0b14(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_d6557e0b14"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_d6557e0b14, unit_0ff292b212bb
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_d6557e0b14:
        from pcc_npm_zod.units.v4.core import json_schema_processors_4f9652e92f as unit_0ff292b212bb
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_d6557e0b14 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_e9e4c41bad.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn____npm_cache_packages_e149b34141797f1bdf_a5932b9619 = False
def fn____npm_cache_packages_e149b34141797f1bdf_a5932b9619(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_a5932b9619"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_a5932b9619, unit_0ff292b212bb
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_a5932b9619:
        from pcc_npm_zod.units.v4.core import json_schema_processors_4f9652e92f as unit_0ff292b212bb
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_a5932b9619 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_9a59f2a00b.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn____npm_cache_packages_e149b34141797f1bdf_343acf369c = False
def fn____npm_cache_packages_e149b34141797f1bdf_343acf369c(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_343acf369c"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_343acf369c, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_343acf369c:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_343acf369c = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("narrowMax")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(False)
                _stmt_stack[-1].append(value_2)
                value_3 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_1, value_2)
                _stmt_stack[-1].append(value_3)
                _roots.operands[0].append(value_3)
                return value_3
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_cafb6875a3 = False
def fn____npm_cache_packages_e149b34141797f1bdf_cafb6875a3(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_cafb6875a3"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_cafb6875a3, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_cafb6875a3:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_cafb6875a3 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("recordProcessor")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(False)
                _stmt_stack[-1].append(value_2)
                value_3 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_1, value_2)
                _stmt_stack[-1].append(value_3)
                _roots.operands[0].append(value_3)
                return value_3
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value
