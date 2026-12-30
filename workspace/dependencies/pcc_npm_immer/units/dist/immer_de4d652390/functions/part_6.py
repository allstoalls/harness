# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_immer._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_immer import _values as _storage
_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_96ca443267 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_96ca443267(state, local_t2p_l290_3751000242_0, local_t2p_l291_5809a249c8_1, local_t2p_l292_88a9b18506_2):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_96ca443267"
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_96ca443267, unit_014911dcc996, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_96ca443267:
        from pcc_npm_immer.units.dist import immer_de4d652390 as unit_014911dcc996
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_96ca443267 = True
    with state._heap.frame(state, (local_t2p_l290_3751000242_0, local_t2p_l291_5809a249c8_1, local_t2p_l292_88a9b18506_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = state.global____npm_cache_packages_77ff974cddf37ce0f2_025b7389d6.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("currentScope")
                _stmt_stack[-1].append(value_6)
                value_7 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_5, value_6)
                _stmt_stack[-1].append(value_7)
                _roots.operands[0].append(value_7)
                return value_7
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
                value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_8)
                return value_8
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_1079b61f89 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_1079b61f89(state, local_t2p_l777_73013fae5a_0, local_t2p_l778_53aa33fb10_1, local_t2p_l779_c8c1da2317_2, local_t2p_l780_fbfd6948bc_3):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_1079b61f89"
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_1079b61f89, unit_c3722fe670d9, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_1079b61f89:
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_7 as unit_c3722fe670d9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_1079b61f89 = True
    with state._heap.frame(state, (local_t2p_l777_73013fae5a_0, local_t2p_l778_53aa33fb10_1, local_t2p_l779_c8c1da2317_2, local_t2p_l780_fbfd6948bc_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l778_53aa33fb10_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l780_fbfd6948bc_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l777_73013fae5a_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l780_fbfd6948bc_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_c3722fe670d9.fn____npm_cache_packages_77ff974cddf37ce0f2_7ccb05c991(state, value_6, value_8, value_10, value_15)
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

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_ab64b8d565 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_ab64b8d565(state, local_t2p_l947_dfaeb78d22_0, local_t2p_l948_6a49b6293e_1, local_t2p_l949_8b2ab5495f_2, local_t2p_l950_7de07bd2bf_3):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_ab64b8d565"
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_ab64b8d565, unit_9efdf695ef3d, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_ab64b8d565:
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_3 as unit_9efdf695ef3d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_ab64b8d565 = True
    with state._heap.frame(state, (local_t2p_l947_dfaeb78d22_0, local_t2p_l948_6a49b6293e_1, local_t2p_l949_8b2ab5495f_2, local_t2p_l950_7de07bd2bf_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l948_6a49b6293e_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l950_7de07bd2bf_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l947_dfaeb78d22_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l950_7de07bd2bf_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l950_7de07bd2bf_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_9efdf695ef3d.fn____npm_cache_packages_77ff974cddf37ce0f2_c30f2c1893(state, value_6, value_8, value_10, value_15, value_20)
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

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_87a240c8e6 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_87a240c8e6(state, local_t2p_l1007_cf393ce8a8_0, local_t2p_l1008_bf0a245b94_1, local_t2p_l1009_59750beb02_2, local_t2p_l1010_9d06159309_3):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_87a240c8e6"
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_87a240c8e6, unit_c3722fe670d9, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_87a240c8e6:
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_7 as unit_c3722fe670d9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_87a240c8e6 = True
    with state._heap.frame(state, (local_t2p_l1007_cf393ce8a8_0, local_t2p_l1008_bf0a245b94_1, local_t2p_l1009_59750beb02_2, local_t2p_l1010_9d06159309_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l1008_bf0a245b94_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l1010_9d06159309_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l1007_cf393ce8a8_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l1010_9d06159309_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l1010_9d06159309_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_c3722fe670d9.fn____npm_cache_packages_77ff974cddf37ce0f2_6866aae31f(state, value_6, value_8, value_10, value_15, value_20)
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

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_4c216ccdfb = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_4c216ccdfb(state, local_t2p_l1119_a7f4635d43_0, local_t2p_l1120_c39107b961_1, local_t2p_l1121_bb05cbfa67_2, local_t2p_l1122_b3c1f89f72_3, local_t2p_l1123_ac5b5e871f_4):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_4c216ccdfb"
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_4c216ccdfb, unit_014911dcc996, unit_232313f05355, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_4c216ccdfb:
        from pcc_npm_immer.units.dist import immer_de4d652390 as unit_014911dcc996
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_4c216ccdfb = True
    with state._heap.frame(state, (local_t2p_l1119_a7f4635d43_0, local_t2p_l1120_c39107b961_1, local_t2p_l1121_bb05cbfa67_2, local_t2p_l1122_b3c1f89f72_3, local_t2p_l1123_ac5b5e871f_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = state.global____npm_cache_packages_77ff974cddf37ce0f2_08252c2175.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell("getPrototypeOf")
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
                        value_13 = local_t2p_l1123_ac5b5e871f_4.get()
                        _stmt_stack[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = _Cell("base_")
                        _stmt_stack[-1].append(value_15)
                        value_16 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_14, value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = _roots.keep(_Vector([value_17], 1))
                        local_t2p_l1124_23445257a5_18 = _roots.bind(_Cell(value_18))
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
                    value_20 = _roots.keep(local_t2p_l1124_23445257a5_18)
                    value_21 = value_20
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell("getPrototypeOf")
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(True)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_10, value_12, value_22, value_23, value_24)
                _stmt_stack[-1].append(value_25)
                _roots.operands[0].append(value_25)
                return value_25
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
                value_26 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_26)
                return value_26
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_8ceb2dc75e = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_8ceb2dc75e(state, local_t2p_l1210_f2562269ef_0, local_t2p_l1211_2004cbb1f3_1, local_t2p_l1212_1a9f128058_2, local_t2p_l1213_2ffbcadcdd_3):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_8ceb2dc75e"
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_8ceb2dc75e, unit_609a8d483fcd, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_8ceb2dc75e:
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_c as unit_609a8d483fcd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_8ceb2dc75e = True
    with state._heap.frame(state, (local_t2p_l1210_f2562269ef_0, local_t2p_l1211_2004cbb1f3_1, local_t2p_l1212_1a9f128058_2, local_t2p_l1213_2ffbcadcdd_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l1211_2004cbb1f3_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l1213_2ffbcadcdd_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l1210_f2562269ef_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l1213_2ffbcadcdd_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_609a8d483fcd.fn____npm_cache_packages_77ff974cddf37ce0f2_e182154064(state, value_6, value_8, value_10, value_15)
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

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_3bee5b6488 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_3bee5b6488(state, local_t2p_l1260_54ede439a7_0, local_t2p_l1261_b8de300dd3_1, local_t2p_l1262_54f2257155_2):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_3bee5b6488"
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_3bee5b6488, unit_7b3fe7ddb961, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_3bee5b6488:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_3bee5b6488 = True
    with state._heap.frame(state, (local_t2p_l1260_54ede439a7_0, local_t2p_l1261_b8de300dd3_1, local_t2p_l1262_54f2257155_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_4 = local_t2p_l1261_b8de300dd3_1.get()
                        local_t2p_l1263_ded13b6c2a_4 = value_4
                        _roots.scopes[-1].append(local_t2p_l1263_ded13b6c2a_4)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_6 = "autoFreeze_"
                        value_7 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_6,))
                        local_t2p_l1264_205ab2dc4c_7 = value_7
                        _roots.scopes[-1].append(local_t2p_l1264_205ab2dc4c_7)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        try:
                            value_9 = local_t2p_l1262_54f2257155_2.get()
                            local_t2p_l1265_ed8f8ec145_9 = value_9
                            _roots.scopes[-1].append(local_t2p_l1265_ed8f8ec145_9)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_11 = local_t2p_l1263_ded13b6c2a_4
                            value_12 = _Cell(value_11)
                            _stmt_stack[-1].append(value_12)
                            value_13 = local_t2p_l1264_205ab2dc4c_7
                            value_14 = _Cell(value_13)
                            _stmt_stack[-1].append(value_14)
                            value_15 = local_t2p_l1265_ed8f8ec145_9
                            value_16 = _Cell(value_15)
                            _stmt_stack[-1].append(value_16)
                            value_17 = _Cell(True)
                            _stmt_stack[-1].append(value_17)
                            value_18 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_12, value_14, value_16, value_17)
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
                        value_19 = local_t2p_l1265_ed8f8ec145_9
                        value_20 = value_19
                    value_21 = _roots.keep(value_20)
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
                value_22 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_22)
                return value_22
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_d66cfb0399 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_d66cfb0399(state, local_t2p_l1266_4b898b4f34_0, local_t2p_l1267_d33e6ac9cb_1, local_t2p_l1268_099379b84d_2):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_d66cfb0399"
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_d66cfb0399, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_d66cfb0399:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_d66cfb0399 = True
    with state._heap.frame(state, (local_t2p_l1266_4b898b4f34_0, local_t2p_l1267_d33e6ac9cb_1, local_t2p_l1268_099379b84d_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l1266_4b898b4f34_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l1267_d33e6ac9cb_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l1268_099379b84d_2.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(0.0)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = fn____npm_cache_packages_77ff974cddf37ce0f2_3bee5b6488(state, value_5, value_7, value_12)
                _stmt_stack[-1].append(value_13)
                _roots.operands[0].append(value_13)
                return value_13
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

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_a3dddc44c9 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_a3dddc44c9(state, local_t2p_l1278_68996767a6_0, local_t2p_l1279_3218deda96_1, local_t2p_l1280_d765974cf1_2):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_a3dddc44c9"
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_a3dddc44c9, unit_7b3fe7ddb961, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_a3dddc44c9:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_a3dddc44c9 = True
    with state._heap.frame(state, (local_t2p_l1278_68996767a6_0, local_t2p_l1279_3218deda96_1, local_t2p_l1280_d765974cf1_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_4 = local_t2p_l1279_3218deda96_1.get()
                        local_t2p_l1281_1d37910f04_4 = value_4
                        _roots.scopes[-1].append(local_t2p_l1281_1d37910f04_4)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_6 = "useStrictIteration_"
                        value_7 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_6,))
                        local_t2p_l1282_a3c76ab328_7 = value_7
                        _roots.scopes[-1].append(local_t2p_l1282_a3c76ab328_7)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        try:
                            value_9 = local_t2p_l1280_d765974cf1_2.get()
                            local_t2p_l1283_c52587626a_9 = value_9
                            _roots.scopes[-1].append(local_t2p_l1283_c52587626a_9)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_11 = local_t2p_l1281_1d37910f04_4
                            value_12 = _Cell(value_11)
                            _stmt_stack[-1].append(value_12)
                            value_13 = local_t2p_l1282_a3c76ab328_7
                            value_14 = _Cell(value_13)
                            _stmt_stack[-1].append(value_14)
                            value_15 = local_t2p_l1283_c52587626a_9
                            value_16 = _Cell(value_15)
                            _stmt_stack[-1].append(value_16)
                            value_17 = _Cell(True)
                            _stmt_stack[-1].append(value_17)
                            value_18 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_12, value_14, value_16, value_17)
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
                        value_19 = local_t2p_l1283_c52587626a_9
                        value_20 = value_19
                    value_21 = _roots.keep(value_20)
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
                value_22 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_22)
                return value_22
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_e23f40d171 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_e23f40d171(state, local_t2p_l1284_8eb395771a_0, local_t2p_l1285_349f76df3f_1, local_t2p_l1286_6858a65314_2):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_e23f40d171"
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_e23f40d171, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_e23f40d171:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_e23f40d171 = True
    with state._heap.frame(state, (local_t2p_l1284_8eb395771a_0, local_t2p_l1285_349f76df3f_1, local_t2p_l1286_6858a65314_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l1284_8eb395771a_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l1285_349f76df3f_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l1286_6858a65314_2.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(0.0)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = fn____npm_cache_packages_77ff974cddf37ce0f2_a3dddc44c9(state, value_5, value_7, value_12)
                _stmt_stack[-1].append(value_13)
                _roots.operands[0].append(value_13)
                return value_13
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

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_bacf8f50d5 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_bacf8f50d5(state, local_t2p_l1446_00fdbe6111_0, local_t2p_l1447_d40dc0db3a_1, local_t2p_l1448_57f6fbc394_2, local_t2p_l1449_bccc8241d6_3, local_t2p_l1450_b5967a632e_4, local_t2p_l1451_1d76c18c75_5, local_t2p_l1452_e5cf3b933a_6, local_t2p_l1453_f235627b99_7):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_bacf8f50d5"
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_bacf8f50d5, unit_4d89f1d7a209, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_de913ad79b15, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_bacf8f50d5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_1 as unit_de913ad79b15
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_bacf8f50d5 = True
    with state._heap.frame(state, (local_t2p_l1446_00fdbe6111_0, local_t2p_l1447_d40dc0db3a_1, local_t2p_l1448_57f6fbc394_2, local_t2p_l1449_bccc8241d6_3, local_t2p_l1450_b5967a632e_4, local_t2p_l1451_1d76c18c75_5, local_t2p_l1452_e5cf3b933a_6, local_t2p_l1453_f235627b99_7,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_9 = local_t2p_l1447_d40dc0db3a_1.get()
                        local_t2p_l1454_ea662182fb_9 = value_9
                        _roots.scopes[-1].append(local_t2p_l1454_ea662182fb_9)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_11 = local_t2p_l1454_ea662182fb_9
                        value_12 = _Cell(value_11)
                        _stmt_stack[-1].append(value_12)
                        value_13 = "produceWithPatches"
                        value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_13,))
                        _stmt_stack[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_12, value_15)
                        _stmt_stack[-1].append(value_16)
                        local_t2p_l1455_12aa55b642_16 = value_16
                        _roots.scopes[-1].append(local_t2p_l1455_12aa55b642_16)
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
                        value_18 = local_t2p_l1454_ea662182fb_9
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = local_t2p_l1455_12aa55b642_16
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_19, value_21)
                        _stmt_stack[-1].append(value_22)
                        local_t2p_l1456_c9ca9afa10_22 = value_22
                        _roots.scopes[-1].append(local_t2p_l1456_c9ca9afa10_22)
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
                    value_24 = local_t2p_l1456_c9ca9afa10_22
                    value_25 = _Cell(value_24)
                    _stmt_stack[-1].append(value_25)
                    value_26 = local_t2p_l1454_ea662182fb_9
                    value_27 = _Cell(value_26)
                    _stmt_stack[-1].append(value_27)
                    value_28 = local_t2p_l1455_12aa55b642_16
                    value_29 = _Cell(value_28)
                    _stmt_stack[-1].append(value_29)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_30 = local_t2p_l1452_e5cf3b933a_6.get()
                            _stmt_stack[-1].append(value_30)
                            value_31 = _Cell(value_30)
                            _stmt_stack[-1].append(value_31)
                            value_32 = _Cell("")
                            _stmt_stack[-1].append(value_32)
                            value_33 = _Cell(1.0)
                            _stmt_stack[-1].append(value_33)
                            value_34 = _Cell("")
                            _stmt_stack[-1].append(value_34)
                            value_35 = _Cell(False)
                            _stmt_stack[-1].append(value_35)
                            value_36 = _Cell(True)
                            _stmt_stack[-1].append(value_36)
                            value_37 = local_t2p_l1446_00fdbe6111_0.get()
                            _stmt_stack[-1].append(value_37)
                            value_38 = _Cell(value_37)
                            _stmt_stack[-1].append(value_38)
                            value_39 = local_t2p_l1448_57f6fbc394_2.get()
                            _stmt_stack[-1].append(value_39)
                            value_40 = _Cell(value_39)
                            _stmt_stack[-1].append(value_40)
                            value_41 = local_t2p_l1453_f235627b99_7.get()
                            _stmt_stack[-1].append(value_41)
                            value_42 = _Cell(value_41)
                            _stmt_stack[-1].append(value_42)
                            def value_43(capture0, capture1, capture2):
                                def invoke(argument3, argument4, argument5, argument6):
                                    return unit_de913ad79b15.fn____npm_cache_packages_77ff974cddf37ce0f2_1f7752b96e(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4), _Cell(argument5), _Cell(argument6))
                                def clone():
                                    value_44 = capture0.get()
                                    value_45 = _Cell(value_44)
                                    value_46 = capture1.get()
                                    value_47 = _storage._copy_e18b50ad06c684(value_46, True)
                                    value_48 = _Cell(value_47)
                                    value_49 = capture2.get()
                                    value_50 = _storage._copy_e18b50ad06c684(value_49, True)
                                    value_51 = _Cell(value_50)
                                    return value_43(value_45, value_48, value_51)
                                return _Function(unit_de913ad79b15.fn____npm_cache_packages_77ff974cddf37ce0f2_1f7752b96e, invoke, clone, state._function_code(unit_de913ad79b15.fn____npm_cache_packages_77ff974cddf37ce0f2_1f7752b96e), (state, capture0, capture1, capture2,))
                            value_52 = _roots.keep(value_43(value_38, value_40, value_42))
                            value_53 = _Cell(value_52)
                            _stmt_stack[-1].append(value_53)
                            value_54 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_32, value_33, value_34, value_35, value_36, value_53)
                            _stmt_stack[-1].append(value_54)
                            value_55 = _Cell(value_54)
                            _stmt_stack[-1].append(value_55)
                            value_56 = _roots.keep(_Vector([value_31, value_55], 2))
                            local_t2p_l1457_fed9838c88_56 = _roots.bind(_Cell(value_56))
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
                        value_58 = _roots.keep(local_t2p_l1457_fed9838c88_56)
                        value_59 = value_58
                    value_60 = _Cell(value_59)
                    _stmt_stack[-1].append(value_60)
                    value_61 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_25, value_27, value_29, value_60)
                    _stmt_stack[-1].append(value_61)
                    value_62 = value_61
                _roots.operands[0].append(value_62)
                return value_62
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

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_5078eb93aa = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_5078eb93aa(state, local_t2p_l1878_8fe7fe1461_0, local_t2p_l1879_d1454baf46_1, local_t2p_l1880_657ac10569_2, local_t2p_l1881_7b0c7ba553_3, local_t2p_l1882_24408d83c1_4, local_t2p_l1883_7eedaf20ca_5, local_t2p_l1884_e2935acd67_6, local_t2p_l1885_76ecdb8310_7, local_t2p_l1886_7ac3c057ab_8):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_5078eb93aa"
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_5078eb93aa, unit_014911dcc996, unit_232313f05355, unit_3d0c4d3b503e, unit_73e301235121, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_5078eb93aa:
        from pcc_npm_immer.units.dist import immer_de4d652390 as unit_014911dcc996
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_5078eb93aa = True
    with state._heap.frame(state, (local_t2p_l1878_8fe7fe1461_0, local_t2p_l1879_d1454baf46_1, local_t2p_l1880_657ac10569_2, local_t2p_l1881_7b0c7ba553_3, local_t2p_l1882_24408d83c1_4, local_t2p_l1883_7eedaf20ca_5, local_t2p_l1884_e2935acd67_6, local_t2p_l1885_76ecdb8310_7, local_t2p_l1886_7ac3c057ab_8,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_10 = local_t2p_l1885_76ecdb8310_7.get()
                        local_t2p_l1887_e8d24eeff2_10 = value_10
                        _roots.scopes[-1].append(local_t2p_l1887_e8d24eeff2_10)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_12 = local_t2p_l1887_e8d24eeff2_10
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = "push"
                        value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_14,))
                        _stmt_stack[-1].append(value_15)
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_13, value_16)
                        _stmt_stack[-1].append(value_17)
                        local_t2p_l1888_4a70e2bfc5_17 = value_17
                        _roots.scopes[-1].append(local_t2p_l1888_4a70e2bfc5_17)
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
                        value_19 = local_t2p_l1887_e8d24eeff2_10
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = local_t2p_l1888_4a70e2bfc5_17
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_20, value_22)
                        _stmt_stack[-1].append(value_23)
                        local_t2p_l1889_15e4a43fb1_23 = value_23
                        _roots.scopes[-1].append(local_t2p_l1889_15e4a43fb1_23)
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
                    value_25 = local_t2p_l1889_15e4a43fb1_23
                    value_26 = _Cell(value_25)
                    _stmt_stack[-1].append(value_26)
                    value_27 = local_t2p_l1887_e8d24eeff2_10
                    value_28 = _Cell(value_27)
                    _stmt_stack[-1].append(value_28)
                    value_29 = local_t2p_l1888_4a70e2bfc5_17
                    value_30 = _Cell(value_29)
                    _stmt_stack[-1].append(value_30)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_31 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                    _stmt_stack[-1].append(value_31)
                                    local_t2p_l1890_ed09ee3299_31 = value_31
                                    _roots.scopes[-1].append(local_t2p_l1890_ed09ee3299_31)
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
                                    value_33 = local_t2p_l1890_ed09ee3299_31
                                    value_34 = _Cell(value_33)
                                    _stmt_stack[-1].append(value_34)
                                    value_35 = _Cell("op")
                                    _stmt_stack[-1].append(value_35)
                                    value_36 = local_t2p_l1878_8fe7fe1461_0.get()
                                    _stmt_stack[-1].append(value_36)
                                    value_37 = _Cell(value_36)
                                    _stmt_stack[-1].append(value_37)
                                    value_38 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_37)
                                    _stmt_stack[-1].append(value_38)
                                    value_39 = _Cell(value_38)
                                    _stmt_stack[-1].append(value_39)
                                    value_40 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_34, value_35, value_39)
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
                                    value_41 = local_t2p_l1890_ed09ee3299_31
                                    value_42 = _Cell(value_41)
                                    _stmt_stack[-1].append(value_42)
                                    value_43 = _Cell("path")
                                    _stmt_stack[-1].append(value_43)
                                    with _roots.heap.scope_context:
                                        try:
                                            value_44 = _Vector([], 0)
                                            local_t2p_l1891_a5f4bf42ff_44 = _roots.bind(_Cell(value_44))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_46 = _roots.keep(local_t2p_l1891_a5f4bf42ff_44)
                                        value_47 = value_46
                                    value_48 = _Cell(value_47)
                                    _stmt_stack[-1].append(value_48)
                                    value_49 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_48)
                                    _stmt_stack[-1].append(value_49)
                                    value_50 = _Cell(value_49)
                                    _stmt_stack[-1].append(value_50)
                                    value_51 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_42, value_43, value_50)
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
                                    value_52 = local_t2p_l1890_ed09ee3299_31
                                    value_53 = _Cell(value_52)
                                    _stmt_stack[-1].append(value_53)
                                    value_54 = _Cell("value")
                                    _stmt_stack[-1].append(value_54)
                                    value_55 = local_t2p_l1884_e2935acd67_6.get()
                                    _stmt_stack[-1].append(value_55)
                                    value_56 = _Cell(value_55)
                                    _stmt_stack[-1].append(value_56)
                                    value_57 = state.global____npm_cache_packages_77ff974cddf37ce0f2_afd67f157c.get()
                                    _stmt_stack[-1].append(value_57)
                                    value_58 = _Cell(value_57)
                                    _stmt_stack[-1].append(value_58)
                                    value_59 = _Cell("NOTHING")
                                    _stmt_stack[-1].append(value_59)
                                    value_60 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_58, value_59)
                                    _stmt_stack[-1].append(value_60)
                                    value_61 = _Cell(value_60)
                                    _stmt_stack[-1].append(value_61)
                                    value_62 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_56, value_61)
                                    value_63 = value_62
                                    value_64 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_63,))
                                    _stmt_stack[-1].append(value_64)
                                    value_65 = _Cell(value_64)
                                    _stmt_stack[-1].append(value_65)
                                    value_66 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_65)
                                    if value_66:
                                        def value_68():
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_69 = 0.0
                                                    value_70 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_69,))
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_71 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                _stmt_stack[-1].append(value_71)
                                                value_72 = value_71
                                            return value_72
                                        value_73 = _roots.keep(value_68())
                                        value_67 = value_73
                                    else:
                                        value_74 = local_t2p_l1884_e2935acd67_6.get()
                                        _stmt_stack[-1].append(value_74)
                                        value_67 = value_74
                                    value_75 = _Cell(value_67)
                                    _stmt_stack[-1].append(value_75)
                                    value_76 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_53, value_54, value_75)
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
                                value_77 = local_t2p_l1890_ed09ee3299_31
                                value_78 = value_77
                            value_79 = _Cell(value_78)
                            _stmt_stack[-1].append(value_79)
                            value_80 = _roots.keep(_Vector([value_79], 1))
                            local_t2p_l1892_7e834fefd5_80 = _roots.bind(_Cell(value_80))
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
                        value_82 = _roots.keep(local_t2p_l1892_7e834fefd5_80)
                        value_83 = value_82
                    value_84 = _Cell(value_83)
                    _stmt_stack[-1].append(value_84)
                    value_85 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_26, value_28, value_30, value_84)
                    _stmt_stack[-1].append(value_85)
                    value_86 = value_85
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
                    try:
                        value_87 = local_t2p_l1886_7ac3c057ab_8.get()
                        local_t2p_l1893_8b144a1ce0_87 = value_87
                        _roots.scopes[-1].append(local_t2p_l1893_8b144a1ce0_87)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_89 = local_t2p_l1893_8b144a1ce0_87
                        value_90 = _Cell(value_89)
                        _stmt_stack[-1].append(value_90)
                        value_91 = "push"
                        value_92 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_91,))
                        _stmt_stack[-1].append(value_92)
                        value_93 = _Cell(value_92)
                        _stmt_stack[-1].append(value_93)
                        value_94 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_90, value_93)
                        _stmt_stack[-1].append(value_94)
                        local_t2p_l1894_2c10ac8920_94 = value_94
                        _roots.scopes[-1].append(local_t2p_l1894_2c10ac8920_94)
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
                        value_96 = local_t2p_l1893_8b144a1ce0_87
                        value_97 = _Cell(value_96)
                        _stmt_stack[-1].append(value_97)
                        value_98 = local_t2p_l1894_2c10ac8920_94
                        value_99 = _Cell(value_98)
                        _stmt_stack[-1].append(value_99)
                        value_100 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_97, value_99)
                        _stmt_stack[-1].append(value_100)
                        local_t2p_l1895_7046e2934f_100 = value_100
                        _roots.scopes[-1].append(local_t2p_l1895_7046e2934f_100)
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
                    value_102 = local_t2p_l1895_7046e2934f_100
                    value_103 = _Cell(value_102)
                    _stmt_stack[-1].append(value_103)
                    value_104 = local_t2p_l1893_8b144a1ce0_87
                    value_105 = _Cell(value_104)
                    _stmt_stack[-1].append(value_105)
                    value_106 = local_t2p_l1894_2c10ac8920_94
                    value_107 = _Cell(value_106)
                    _stmt_stack[-1].append(value_107)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_108 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                    _stmt_stack[-1].append(value_108)
                                    local_t2p_l1896_d8e19aa529_108 = value_108
                                    _roots.scopes[-1].append(local_t2p_l1896_d8e19aa529_108)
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
                                    value_110 = local_t2p_l1896_d8e19aa529_108
                                    value_111 = _Cell(value_110)
                                    _stmt_stack[-1].append(value_111)
                                    value_112 = _Cell("op")
                                    _stmt_stack[-1].append(value_112)
                                    value_113 = local_t2p_l1878_8fe7fe1461_0.get()
                                    _stmt_stack[-1].append(value_113)
                                    value_114 = _Cell(value_113)
                                    _stmt_stack[-1].append(value_114)
                                    value_115 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_114)
                                    _stmt_stack[-1].append(value_115)
                                    value_116 = _Cell(value_115)
                                    _stmt_stack[-1].append(value_116)
                                    value_117 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_111, value_112, value_116)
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
                                    value_118 = local_t2p_l1896_d8e19aa529_108
                                    value_119 = _Cell(value_118)
                                    _stmt_stack[-1].append(value_119)
                                    value_120 = _Cell("path")
                                    _stmt_stack[-1].append(value_120)
                                    with _roots.heap.scope_context:
                                        try:
                                            value_121 = _Vector([], 0)
                                            local_t2p_l1897_b3d2fb176d_121 = _roots.bind(_Cell(value_121))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_123 = _roots.keep(local_t2p_l1897_b3d2fb176d_121)
                                        value_124 = value_123
                                    value_125 = _Cell(value_124)
                                    _stmt_stack[-1].append(value_125)
                                    value_126 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_125)
                                    _stmt_stack[-1].append(value_126)
                                    value_127 = _Cell(value_126)
                                    _stmt_stack[-1].append(value_127)
                                    value_128 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_119, value_120, value_127)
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
                                    value_129 = local_t2p_l1896_d8e19aa529_108
                                    value_130 = _Cell(value_129)
                                    _stmt_stack[-1].append(value_130)
                                    value_131 = _Cell("value")
                                    _stmt_stack[-1].append(value_131)
                                    value_132 = local_t2p_l1883_7eedaf20ca_5.get()
                                    _stmt_stack[-1].append(value_132)
                                    value_133 = _Cell(value_132)
                                    _stmt_stack[-1].append(value_133)
                                    value_134 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_130, value_131, value_133)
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
                                value_135 = local_t2p_l1896_d8e19aa529_108
                                value_136 = value_135
                            value_137 = _Cell(value_136)
                            _stmt_stack[-1].append(value_137)
                            value_138 = _roots.keep(_Vector([value_137], 1))
                            local_t2p_l1898_567562dcd4_138 = _roots.bind(_Cell(value_138))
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
                        value_140 = _roots.keep(local_t2p_l1898_567562dcd4_138)
                        value_141 = value_140
                    value_142 = _Cell(value_141)
                    _stmt_stack[-1].append(value_142)
                    value_143 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_103, value_105, value_107, value_142)
                    _stmt_stack[-1].append(value_143)
                    value_144 = value_143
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
                value_145 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_145)
                return value_145
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_c95c53c13e = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_c95c53c13e(state, local_t2p_l2006_4eeafad773_0, local_t2p_l2007_8fcd3faea7_1, local_t2p_l2008_5f870fe065_2, local_t2p_l2009_f670b30780_3, local_t2p_l2010_212b194a15_4, local_t2p_l2011_a12269e2a2_5, local_t2p_l2012_bae27620fb_6, local_t2p_l2013_55024c2d40_7, local_t2p_l2014_0259681da8_8, local_t2p_l2015_5f0ad967f0_9, local_t2p_l2016_ca709060e8_10):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_c95c53c13e"
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_c95c53c13e, unit_4d89f1d7a209, unit_96befe66df6e, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_c95c53c13e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_9 as unit_96befe66df6e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_c95c53c13e = True
    with state._heap.frame(state, (local_t2p_l2006_4eeafad773_0, local_t2p_l2007_8fcd3faea7_1, local_t2p_l2008_5f870fe065_2, local_t2p_l2009_f670b30780_3, local_t2p_l2010_212b194a15_4, local_t2p_l2011_a12269e2a2_5, local_t2p_l2012_bae27620fb_6, local_t2p_l2013_55024c2d40_7, local_t2p_l2014_0259681da8_8, local_t2p_l2015_5f0ad967f0_9, local_t2p_l2016_ca709060e8_10,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_12 = local_t2p_l2016_ca709060e8_10.get()
                        local_t2p_l2017_f3861869a8_12 = value_12
                        _roots.scopes[-1].append(local_t2p_l2017_f3861869a8_12)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_14 = local_t2p_l2017_f3861869a8_12
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = "forEach"
                        value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_16,))
                        _stmt_stack[-1].append(value_17)
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_15, value_18)
                        _stmt_stack[-1].append(value_19)
                        local_t2p_l2018_b7ee36701f_19 = value_19
                        _roots.scopes[-1].append(local_t2p_l2018_b7ee36701f_19)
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
                        value_21 = local_t2p_l2017_f3861869a8_12
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = local_t2p_l2018_b7ee36701f_19
                        value_24 = _Cell(value_23)
                        _stmt_stack[-1].append(value_24)
                        value_25 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_22, value_24)
                        _stmt_stack[-1].append(value_25)
                        local_t2p_l2019_15fb981a03_25 = value_25
                        _roots.scopes[-1].append(local_t2p_l2019_15fb981a03_25)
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
                    value_27 = local_t2p_l2019_15fb981a03_25
                    value_28 = _Cell(value_27)
                    _stmt_stack[-1].append(value_28)
                    value_29 = local_t2p_l2017_f3861869a8_12
                    value_30 = _Cell(value_29)
                    _stmt_stack[-1].append(value_30)
                    value_31 = local_t2p_l2018_b7ee36701f_19
                    value_32 = _Cell(value_31)
                    _stmt_stack[-1].append(value_32)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_33 = _Cell("")
                            _stmt_stack[-1].append(value_33)
                            value_34 = _Cell(1.0)
                            _stmt_stack[-1].append(value_34)
                            value_35 = _Cell("")
                            _stmt_stack[-1].append(value_35)
                            value_36 = _Cell(False)
                            _stmt_stack[-1].append(value_36)
                            value_37 = _Cell(True)
                            _stmt_stack[-1].append(value_37)
                            value_38 = local_t2p_l2006_4eeafad773_0.get()
                            _stmt_stack[-1].append(value_38)
                            value_39 = _Cell(value_38)
                            _stmt_stack[-1].append(value_39)
                            value_40 = local_t2p_l2007_8fcd3faea7_1.get()
                            _stmt_stack[-1].append(value_40)
                            value_41 = _Cell(value_40)
                            _stmt_stack[-1].append(value_41)
                            value_42 = local_t2p_l2008_5f870fe065_2.get()
                            _stmt_stack[-1].append(value_42)
                            value_43 = _Cell(value_42)
                            _stmt_stack[-1].append(value_43)
                            value_44 = local_t2p_l2009_f670b30780_3.get()
                            _stmt_stack[-1].append(value_44)
                            value_45 = _Cell(value_44)
                            _stmt_stack[-1].append(value_45)
                            value_46 = local_t2p_l2015_5f0ad967f0_9.get()
                            _stmt_stack[-1].append(value_46)
                            value_47 = _Cell(value_46)
                            _stmt_stack[-1].append(value_47)
                            value_48 = local_t2p_l2010_212b194a15_4.get()
                            _stmt_stack[-1].append(value_48)
                            value_49 = _Cell(value_48)
                            _stmt_stack[-1].append(value_49)
                            def value_50(capture0, capture1, capture2, capture3, capture4, capture5):
                                def invoke(argument6, argument7, argument8, argument9):
                                    return unit_96befe66df6e.fn____npm_cache_packages_77ff974cddf37ce0f2_119359ed1e(state, capture0, capture1, capture2, capture3, capture4, capture5, _Cell(argument6), _Cell(argument7), _Cell(argument8), _Cell(argument9))
                                def clone():
                                    value_51 = capture0.get()
                                    value_52 = _Cell(value_51)
                                    value_53 = capture1.get()
                                    value_54 = _Cell(value_53)
                                    value_55 = capture2.get()
                                    value_56 = _Cell(value_55)
                                    value_57 = capture3.get()
                                    value_58 = _Cell(value_57)
                                    value_59 = capture4.get()
                                    value_60 = _storage._copy_e18b50ad06c684(value_59, True)
                                    value_61 = _Cell(value_60)
                                    value_62 = capture5.get()
                                    value_63 = _Cell(value_62)
                                    return value_50(value_52, value_54, value_56, value_58, value_61, value_63)
                                return _Function(unit_96befe66df6e.fn____npm_cache_packages_77ff974cddf37ce0f2_119359ed1e, invoke, clone, state._function_code(unit_96befe66df6e.fn____npm_cache_packages_77ff974cddf37ce0f2_119359ed1e), (state, capture0, capture1, capture2, capture3, capture4, capture5,))
                            value_64 = _roots.keep(value_50(value_39, value_41, value_43, value_45, value_47, value_49))
                            value_65 = _Cell(value_64)
                            _stmt_stack[-1].append(value_65)
                            value_66 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_33, value_34, value_35, value_36, value_37, value_65)
                            _stmt_stack[-1].append(value_66)
                            value_67 = _Cell(value_66)
                            _stmt_stack[-1].append(value_67)
                            value_68 = _roots.keep(_Vector([value_67], 1))
                            local_t2p_l2020_a4e788f130_68 = _roots.bind(_Cell(value_68))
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
                        value_70 = _roots.keep(local_t2p_l2020_a4e788f130_68)
                        value_71 = value_70
                    value_72 = _Cell(value_71)
                    _stmt_stack[-1].append(value_72)
                    value_73 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_28, value_30, value_32, value_72)
                    _stmt_stack[-1].append(value_73)
                    value_74 = value_73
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
                value_75 = local_t2p_l2015_5f0ad967f0_9.get()
                _roots.operands[0].append(value_75)
                return value_75
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_76 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_76)
                return value_76
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_c78fe07419 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_c78fe07419(state, local_t2p_l2141_f343ed8047_0, local_t2p_l2142_9ddc4df635_1, local_t2p_l2143_af3c324277_2, local_t2p_l2144_a848b50348_3):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_c78fe07419"
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_c78fe07419, unit_96befe66df6e, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_c78fe07419:
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_9 as unit_96befe66df6e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_c78fe07419 = True
    with state._heap.frame(state, (local_t2p_l2141_f343ed8047_0, local_t2p_l2142_9ddc4df635_1, local_t2p_l2143_af3c324277_2, local_t2p_l2144_a848b50348_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l2144_a848b50348_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l2141_f343ed8047_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l2142_9ddc4df635_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l2143_af3c324277_2.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l2144_a848b50348_3.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(0.0)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_14, value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_96befe66df6e.fn____npm_cache_packages_77ff974cddf37ce0f2_0611367cec(state, value_6, value_8, value_10, value_12, value_17)
                _stmt_stack[-1].append(value_18)
                _roots.operands[0].append(value_18)
                return value_18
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

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_3f7556be42 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_3f7556be42(state, local_t2p_l2230_93866a0b9b_0, local_t2p_l2231_9b2a490b24_1, local_t2p_l2232_404e9e3f0f_2, local_t2p_l2233_2bdeed0a57_3):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_3f7556be42"
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_3f7556be42, unit_c5fed1039dd5, unit_e3b8b841a18a
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_3f7556be42:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_8 as unit_e3b8b841a18a
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_3f7556be42 = True
    with state._heap.frame(state, (local_t2p_l2230_93866a0b9b_0, local_t2p_l2231_9b2a490b24_1, local_t2p_l2232_404e9e3f0f_2, local_t2p_l2233_2bdeed0a57_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l2233_2bdeed0a57_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l2230_93866a0b9b_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l2231_9b2a490b24_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l2232_404e9e3f0f_2.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l2233_2bdeed0a57_3.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(0.0)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_14, value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_e3b8b841a18a.fn____npm_cache_packages_77ff974cddf37ce0f2_b90db02c23(state, value_6, value_8, value_10, value_12, value_17)
                _stmt_stack[-1].append(value_18)
                _roots.operands[0].append(value_18)
                return value_18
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

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_5822796871 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_5822796871(state, local_t2p_l2272_3a3034b26b_0, local_t2p_l2273_27c24d3fb4_1, local_t2p_l2274_fd9289a24d_2, local_t2p_l2275_b868aa19b7_3, local_t2p_l2276_d5d6ecaea4_4, local_t2p_l2277_ea4ee45495_5):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_5822796871"
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_5822796871, unit_2bc0b27e3f94, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_5822796871:
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_f as unit_2bc0b27e3f94
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_5822796871 = True
    with state._heap.frame(state, (local_t2p_l2272_3a3034b26b_0, local_t2p_l2273_27c24d3fb4_1, local_t2p_l2274_fd9289a24d_2, local_t2p_l2275_b868aa19b7_3, local_t2p_l2276_d5d6ecaea4_4, local_t2p_l2277_ea4ee45495_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l2272_3a3034b26b_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l2273_27c24d3fb4_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l2274_fd9289a24d_2.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l2276_d5d6ecaea4_4.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l2275_b868aa19b7_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l2277_ea4ee45495_5.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(0.0)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_18, value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_2bc0b27e3f94.fn____npm_cache_packages_77ff974cddf37ce0f2_a9cced1001(state, value_8, value_10, value_12, value_14, value_16, value_21)
                _stmt_stack[-1].append(value_22)
                _roots.operands[0].append(value_22)
                return value_22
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

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_7bc19e4679 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_7bc19e4679(state, local_t2p_l2395_24c24955ca_0, local_t2p_l2396_f7888f7815_1, local_t2p_l2397_41e4c50039_2, local_t2p_l2398_8fbc045fe4_3, local_t2p_l2399_59d403042f_4, local_t2p_l2400_f66aabf3ee_5, local_t2p_l2401_867febf691_6, local_t2p_l2402_533fd0da7e_7, local_t2p_l2403_13502bb314_8, local_t2p_l2404_3c43f612dd_9):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_7bc19e4679"
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_7bc19e4679, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_7bc19e4679:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_7bc19e4679 = True
    with state._heap.frame(state, (local_t2p_l2395_24c24955ca_0, local_t2p_l2396_f7888f7815_1, local_t2p_l2397_41e4c50039_2, local_t2p_l2398_8fbc045fe4_3, local_t2p_l2399_59d403042f_4, local_t2p_l2400_f66aabf3ee_5, local_t2p_l2401_867febf691_6, local_t2p_l2402_533fd0da7e_7, local_t2p_l2403_13502bb314_8, local_t2p_l2404_3c43f612dd_9,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_11 = local_t2p_l2397_41e4c50039_2.get()
                        local_t2p_l2405_4b627aeded_11 = value_11
                        _roots.scopes[-1].append(local_t2p_l2405_4b627aeded_11)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_13 = local_t2p_l2405_4b627aeded_11
                        value_14 = _Cell(value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = "call"
                        value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_15,))
                        _stmt_stack[-1].append(value_16)
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_14, value_17)
                        _stmt_stack[-1].append(value_18)
                        local_t2p_l2406_fa14c38769_18 = value_18
                        _roots.scopes[-1].append(local_t2p_l2406_fa14c38769_18)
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
                        value_20 = local_t2p_l2405_4b627aeded_11
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = local_t2p_l2406_fa14c38769_18
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_21, value_23)
                        _stmt_stack[-1].append(value_24)
                        local_t2p_l2407_7f7a6a023f_24 = value_24
                        _roots.scopes[-1].append(local_t2p_l2407_7f7a6a023f_24)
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
                    value_26 = local_t2p_l2407_7f7a6a023f_24
                    value_27 = _Cell(value_26)
                    _stmt_stack[-1].append(value_27)
                    value_28 = local_t2p_l2405_4b627aeded_11
                    value_29 = _Cell(value_28)
                    _stmt_stack[-1].append(value_29)
                    value_30 = local_t2p_l2406_fa14c38769_18
                    value_31 = _Cell(value_30)
                    _stmt_stack[-1].append(value_31)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_32 = local_t2p_l2398_8fbc045fe4_3.get()
                            _stmt_stack[-1].append(value_32)
                            value_33 = _Cell(value_32)
                            _stmt_stack[-1].append(value_33)
                            with _roots.heap.scope_context:
                                try:
                                    value_34 = local_t2p_l2396_f7888f7815_1.get()
                                    local_t2p_l2408_d4fd08d81c_34 = value_34
                                    _roots.scopes[-1].append(local_t2p_l2408_d4fd08d81c_34)
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_36 = local_t2p_l2408_d4fd08d81c_34
                                    value_37 = _Cell(value_36)
                                    _stmt_stack[-1].append(value_37)
                                    value_38 = "get"
                                    value_39 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_38,))
                                    _stmt_stack[-1].append(value_39)
                                    value_40 = _Cell(value_39)
                                    _stmt_stack[-1].append(value_40)
                                    value_41 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_37, value_40)
                                    _stmt_stack[-1].append(value_41)
                                    local_t2p_l2409_3809eed3a7_41 = value_41
                                    _roots.scopes[-1].append(local_t2p_l2409_3809eed3a7_41)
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
                                    value_43 = local_t2p_l2408_d4fd08d81c_34
                                    value_44 = _Cell(value_43)
                                    _stmt_stack[-1].append(value_44)
                                    value_45 = local_t2p_l2409_3809eed3a7_41
                                    value_46 = _Cell(value_45)
                                    _stmt_stack[-1].append(value_46)
                                    value_47 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_44, value_46)
                                    _stmt_stack[-1].append(value_47)
                                    local_t2p_l2410_073e2042a6_47 = value_47
                                    _roots.scopes[-1].append(local_t2p_l2410_073e2042a6_47)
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
                                value_49 = local_t2p_l2410_073e2042a6_47
                                value_50 = _Cell(value_49)
                                _stmt_stack[-1].append(value_50)
                                value_51 = local_t2p_l2408_d4fd08d81c_34
                                value_52 = _Cell(value_51)
                                _stmt_stack[-1].append(value_52)
                                value_53 = local_t2p_l2409_3809eed3a7_41
                                value_54 = _Cell(value_53)
                                _stmt_stack[-1].append(value_54)
                                with _roots.heap.scope_context:
                                    try:
                                        value_55 = local_t2p_l2403_13502bb314_8.get()
                                        value_56 = _Cell(value_55)
                                        value_57 = _Vector([value_56], 1)
                                        local_t2p_l2411_6b69dab564_57 = _roots.bind(_Cell(value_57))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_59 = _roots.keep(local_t2p_l2411_6b69dab564_57)
                                    value_60 = value_59
                                value_61 = _Cell(value_60)
                                _stmt_stack[-1].append(value_61)
                                value_62 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_50, value_52, value_54, value_61)
                                _stmt_stack[-1].append(value_62)
                                value_63 = value_62
                            value_64 = _Cell(value_63)
                            _stmt_stack[-1].append(value_64)
                            value_65 = local_t2p_l2403_13502bb314_8.get()
                            _stmt_stack[-1].append(value_65)
                            value_66 = _Cell(value_65)
                            _stmt_stack[-1].append(value_66)
                            value_67 = local_t2p_l2396_f7888f7815_1.get()
                            _stmt_stack[-1].append(value_67)
                            value_68 = _Cell(value_67)
                            _stmt_stack[-1].append(value_68)
                            value_69 = _roots.keep(_Vector([value_33, value_64, value_66, value_68], 4))
                            local_t2p_l2412_688feffcb4_69 = _roots.bind(_Cell(value_69))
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
                        value_71 = _roots.keep(local_t2p_l2412_688feffcb4_69)
                        value_72 = value_71
                    value_73 = _Cell(value_72)
                    _stmt_stack[-1].append(value_73)
                    value_74 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_27, value_29, value_31, value_73)
                    _stmt_stack[-1].append(value_74)
                    value_75 = value_74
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
                value_76 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_76)
                return value_76
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_ea99d0011a = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_ea99d0011a(state, local_t2p_l2617_1742403929_0, local_t2p_l2618_c3eb5c4157_1, local_t2p_l2619_66cc41cc57_2, local_t2p_l2620_8127273fb5_3, local_t2p_l2621_c967de8961_4, local_t2p_l2622_3b5bba7ef5_5, local_t2p_l2623_4d66d539eb_6, local_t2p_l2624_5b39513ebe_7):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_ea99d0011a"
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_ea99d0011a, unit_014911dcc996, unit_232313f05355, unit_3d0c4d3b503e, unit_609a8d483fcd, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_978244ecfe9e, unit_a28d0c353178, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_ea99d0011a:
        from pcc_npm_immer.units.dist import immer_de4d652390 as unit_014911dcc996
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_c as unit_609a8d483fcd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_ea99d0011a = True
    with state._heap.frame(state, (local_t2p_l2617_1742403929_0, local_t2p_l2618_c3eb5c4157_1, local_t2p_l2619_66cc41cc57_2, local_t2p_l2620_8127273fb5_3, local_t2p_l2621_c967de8961_4, local_t2p_l2622_3b5bba7ef5_5, local_t2p_l2623_4d66d539eb_6, local_t2p_l2624_5b39513ebe_7,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l2621_c967de8961_4.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l2620_8127273fb5_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                with _roots.heap.scope_context:
                    try:
                        value_13 = _Vector([], 0)
                        local_t2p_l2625_0ac5c67c67_13 = _roots.bind(_Cell(value_13))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_15 = _roots.keep(local_t2p_l2625_0ac5c67c67_13)
                    value_16 = value_15
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l2617_1742403929_0.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l2624_5b39513ebe_7.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsSuperConstructValueAt_9_2b37688e2b(state, value_10, value_12, value_17, value_21, value_23)
                _stmt_stack[-1].append(value_24)
                local_t2p_l2620_8127273fb5_3.value = value_24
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
                    try:
                        value_25 = local_t2p_l2620_8127273fb5_3.get()
                        local_t2p_l2626_7b4300c799_25 = value_25
                        _roots.scopes[-1].append(local_t2p_l2626_7b4300c799_25)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_27 = state.global____npm_cache_packages_77ff974cddf37ce0f2_978b8cd868.get()
                        _stmt_stack[-1].append(value_27)
                        value_28 = _Cell(value_27)
                        _stmt_stack[-1].append(value_28)
                        value_29 = _Cell("DRAFT_STATE")
                        _stmt_stack[-1].append(value_29)
                        value_30 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_28, value_29)
                        _stmt_stack[-1].append(value_30)
                        local_t2p_l2627_8f038299e1_30 = value_30
                        _roots.scopes[-1].append(local_t2p_l2627_8f038299e1_30)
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
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_32 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                    _stmt_stack[-1].append(value_32)
                                    local_t2p_l2628_bf5bed9e6d_32 = value_32
                                    _roots.scopes[-1].append(local_t2p_l2628_bf5bed9e6d_32)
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
                                    value_34 = local_t2p_l2628_bf5bed9e6d_32
                                    value_35 = _Cell(value_34)
                                    _stmt_stack[-1].append(value_35)
                                    value_36 = _Cell("type_")
                                    _stmt_stack[-1].append(value_36)
                                    value_37 = 2.0
                                    value_38 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_37,))
                                    _stmt_stack[-1].append(value_38)
                                    value_39 = _Cell(value_38)
                                    _stmt_stack[-1].append(value_39)
                                    value_40 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_35, value_36, value_39)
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
                                    value_41 = local_t2p_l2628_bf5bed9e6d_32
                                    value_42 = _Cell(value_41)
                                    _stmt_stack[-1].append(value_42)
                                    value_43 = _Cell("parent_")
                                    _stmt_stack[-1].append(value_43)
                                    value_44 = local_t2p_l2623_4d66d539eb_6.get()
                                    _stmt_stack[-1].append(value_44)
                                    value_45 = _Cell(value_44)
                                    _stmt_stack[-1].append(value_45)
                                    value_46 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_42, value_43, value_45)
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
                                    value_47 = local_t2p_l2628_bf5bed9e6d_32
                                    value_48 = _Cell(value_47)
                                    _stmt_stack[-1].append(value_48)
                                    value_49 = _Cell("scope_")
                                    _stmt_stack[-1].append(value_49)
                                    value_50 = local_t2p_l2623_4d66d539eb_6.get()
                                    _stmt_stack[-1].append(value_50)
                                    value_51 = _Cell(value_50)
                                    _stmt_stack[-1].append(value_51)
                                    value_52 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_51)
                                    if value_52:
                                        value_54 = local_t2p_l2623_4d66d539eb_6.get()
                                        _stmt_stack[-1].append(value_54)
                                        value_55 = _Cell(value_54)
                                        _stmt_stack[-1].append(value_55)
                                        value_56 = _Cell("scope_")
                                        _stmt_stack[-1].append(value_56)
                                        value_57 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_55, value_56)
                                        _stmt_stack[-1].append(value_57)
                                        value_53 = value_57
                                    else:
                                        value_58 = _Cell("___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:6942")
                                        _stmt_stack[-1].append(value_58)
                                        value_59 = _Cell("getCurrentScope")
                                        _stmt_stack[-1].append(value_59)
                                        value_60 = _Cell(0.0)
                                        _stmt_stack[-1].append(value_60)
                                        value_61 = _Cell("")
                                        _stmt_stack[-1].append(value_61)
                                        value_62 = _Cell(True)
                                        _stmt_stack[-1].append(value_62)
                                        value_63 = _Cell(True)
                                        _stmt_stack[-1].append(value_63)
                                        def value_64():
                                            def invoke(argument0, argument1, argument2, argument3):
                                                return unit_609a8d483fcd.fn____npm_cache_packages_77ff974cddf37ce0f2_0b2c2e0cd6(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                            def clone():
                                                return value_64()
                                            return _Function(unit_609a8d483fcd.fn____npm_cache_packages_77ff974cddf37ce0f2_0b2c2e0cd6, invoke, clone, state._function_code(unit_609a8d483fcd.fn____npm_cache_packages_77ff974cddf37ce0f2_0b2c2e0cd6), (state, ))
                                        value_65 = _roots.keep(value_64())
                                        value_66 = _Cell(value_65)
                                        _stmt_stack[-1].append(value_66)
                                        value_67 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_58, value_59, value_60, value_61, value_62, value_63, value_66)
                                        _stmt_stack[-1].append(value_67)
                                        value_68 = _Cell(value_67)
                                        _stmt_stack[-1].append(value_68)
                                        value_69 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        _stmt_stack[-1].append(value_69)
                                        value_70 = _Cell(value_69)
                                        _stmt_stack[-1].append(value_70)
                                        def value_71():
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_72 = _Vector([], 0)
                                                    local_t2p_l2629_622a57bfde_72 = _roots.bind(_Cell(value_72))
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_74 = _roots.keep(local_t2p_l2629_622a57bfde_72)
                                                value_75 = value_74
                                            return value_75
                                        value_76 = _roots.keep(value_71())
                                        value_77 = _Cell(value_76)
                                        _stmt_stack[-1].append(value_77)
                                        value_78 = _Cell("getCurrentScope")
                                        _stmt_stack[-1].append(value_78)
                                        value_79 = _Cell(True)
                                        _stmt_stack[-1].append(value_79)
                                        value_80 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_68, value_70, value_77, value_78, value_79)
                                        _stmt_stack[-1].append(value_80)
                                        value_53 = value_80
                                    value_81 = _Cell(value_53)
                                    _stmt_stack[-1].append(value_81)
                                    value_82 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_48, value_49, value_81)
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
                                    value_83 = local_t2p_l2628_bf5bed9e6d_32
                                    value_84 = _Cell(value_83)
                                    _stmt_stack[-1].append(value_84)
                                    value_85 = _Cell("modified_")
                                    _stmt_stack[-1].append(value_85)
                                    value_86 = False
                                    value_87 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_86,))
                                    _stmt_stack[-1].append(value_87)
                                    value_88 = _Cell(value_87)
                                    _stmt_stack[-1].append(value_88)
                                    value_89 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_84, value_85, value_88)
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
                                    value_90 = local_t2p_l2628_bf5bed9e6d_32
                                    value_91 = _Cell(value_90)
                                    _stmt_stack[-1].append(value_91)
                                    value_92 = _Cell("finalized_")
                                    _stmt_stack[-1].append(value_92)
                                    value_93 = False
                                    value_94 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_93,))
                                    _stmt_stack[-1].append(value_94)
                                    value_95 = _Cell(value_94)
                                    _stmt_stack[-1].append(value_95)
                                    value_96 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_91, value_92, value_95)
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
                                    value_97 = local_t2p_l2628_bf5bed9e6d_32
                                    value_98 = _Cell(value_97)
                                    _stmt_stack[-1].append(value_98)
                                    value_99 = _Cell("copy_")
                                    _stmt_stack[-1].append(value_99)
                                    with _roots.heap.scope_context:
                                        try:
                                            value_100 = 0.0
                                            value_101 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_100,))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_102 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        _stmt_stack[-1].append(value_102)
                                        value_103 = value_102
                                    value_104 = _Cell(value_103)
                                    _stmt_stack[-1].append(value_104)
                                    value_105 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_98, value_99, value_104)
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
                                    value_106 = local_t2p_l2628_bf5bed9e6d_32
                                    value_107 = _Cell(value_106)
                                    _stmt_stack[-1].append(value_107)
                                    value_108 = _Cell("assigned_")
                                    _stmt_stack[-1].append(value_108)
                                    with _roots.heap.scope_context:
                                        try:
                                            value_109 = 0.0
                                            value_110 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_109,))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_111 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        _stmt_stack[-1].append(value_111)
                                        value_112 = value_111
                                    value_113 = _Cell(value_112)
                                    _stmt_stack[-1].append(value_113)
                                    value_114 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_107, value_108, value_113)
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
                                    value_115 = local_t2p_l2628_bf5bed9e6d_32
                                    value_116 = _Cell(value_115)
                                    _stmt_stack[-1].append(value_116)
                                    value_117 = _Cell("base_")
                                    _stmt_stack[-1].append(value_117)
                                    value_118 = local_t2p_l2622_3b5bba7ef5_5.get()
                                    _stmt_stack[-1].append(value_118)
                                    value_119 = _Cell(value_118)
                                    _stmt_stack[-1].append(value_119)
                                    value_120 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_116, value_117, value_119)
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
                                    value_121 = local_t2p_l2628_bf5bed9e6d_32
                                    value_122 = _Cell(value_121)
                                    _stmt_stack[-1].append(value_122)
                                    value_123 = _Cell("draft_")
                                    _stmt_stack[-1].append(value_123)
                                    value_124 = local_t2p_l2620_8127273fb5_3.get()
                                    _stmt_stack[-1].append(value_124)
                                    value_125 = _Cell(value_124)
                                    _stmt_stack[-1].append(value_125)
                                    value_126 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_122, value_123, value_125)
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
                                    value_127 = local_t2p_l2628_bf5bed9e6d_32
                                    value_128 = _Cell(value_127)
                                    _stmt_stack[-1].append(value_128)
                                    value_129 = _Cell("isManual_")
                                    _stmt_stack[-1].append(value_129)
                                    value_130 = False
                                    value_131 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_130,))
                                    _stmt_stack[-1].append(value_131)
                                    value_132 = _Cell(value_131)
                                    _stmt_stack[-1].append(value_132)
                                    value_133 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_128, value_129, value_132)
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
                                    value_134 = local_t2p_l2628_bf5bed9e6d_32
                                    value_135 = _Cell(value_134)
                                    _stmt_stack[-1].append(value_135)
                                    value_136 = _Cell("revoked_")
                                    _stmt_stack[-1].append(value_136)
                                    value_137 = False
                                    value_138 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_137,))
                                    _stmt_stack[-1].append(value_138)
                                    value_139 = _Cell(value_138)
                                    _stmt_stack[-1].append(value_139)
                                    value_140 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_135, value_136, value_139)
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
                                value_141 = local_t2p_l2628_bf5bed9e6d_32
                                value_142 = value_141
                            local_t2p_l2630_9eb1e8ccca_142 = value_142
                            _roots.scopes[-1].append(local_t2p_l2630_9eb1e8ccca_142)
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
                            value_144 = local_t2p_l2626_7b4300c799_25
                            value_145 = _Cell(value_144)
                            _stmt_stack[-1].append(value_145)
                            value_146 = local_t2p_l2627_8f038299e1_30
                            value_147 = _Cell(value_146)
                            _stmt_stack[-1].append(value_147)
                            value_148 = local_t2p_l2630_9eb1e8ccca_142
                            value_149 = _Cell(value_148)
                            _stmt_stack[-1].append(value_149)
                            value_150 = _Cell(True)
                            _stmt_stack[-1].append(value_150)
                            value_151 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_145, value_147, value_149, value_150)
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
                        value_152 = local_t2p_l2630_9eb1e8ccca_142
                        value_153 = value_152
                    value_154 = _roots.keep(value_153)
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
                value_155 = local_t2p_l2620_8127273fb5_3.get()
                _roots.operands[0].append(value_155)
                return value_155
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_d081684916 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_d081684916(state, local_t2p_l2870_2aee5315ee_0, local_t2p_l2871_691a6d4acb_1, local_t2p_l2872_70ca752c9f_2, local_t2p_l2873_c16f6eaadb_3, local_t2p_l2874_8fdb0a19c9_4, local_t2p_l2875_fa6bfcd261_5, local_t2p_l2876_52add3e195_6, local_t2p_l2877_b1b7ff14a7_7):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_d081684916"
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_d081684916, unit_014911dcc996, unit_232313f05355, unit_3d0c4d3b503e, unit_609a8d483fcd, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_d081684916:
        from pcc_npm_immer.units.dist import immer_de4d652390 as unit_014911dcc996
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_c as unit_609a8d483fcd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_d081684916 = True
    with state._heap.frame(state, (local_t2p_l2870_2aee5315ee_0, local_t2p_l2871_691a6d4acb_1, local_t2p_l2872_70ca752c9f_2, local_t2p_l2873_c16f6eaadb_3, local_t2p_l2874_8fdb0a19c9_4, local_t2p_l2875_fa6bfcd261_5, local_t2p_l2876_52add3e195_6, local_t2p_l2877_b1b7ff14a7_7,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l2874_8fdb0a19c9_4.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l2873_c16f6eaadb_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                with _roots.heap.scope_context:
                    try:
                        value_13 = _Vector([], 0)
                        local_t2p_l2878_02cfe5e390_13 = _roots.bind(_Cell(value_13))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_15 = _roots.keep(local_t2p_l2878_02cfe5e390_13)
                    value_16 = value_15
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l2870_2aee5315ee_0.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l2877_b1b7ff14a7_7.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsSuperConstructValueAt_9_2b37688e2b(state, value_10, value_12, value_17, value_21, value_23)
                _stmt_stack[-1].append(value_24)
                local_t2p_l2873_c16f6eaadb_3.value = value_24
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
                    try:
                        value_25 = local_t2p_l2873_c16f6eaadb_3.get()
                        local_t2p_l2879_a3a324f11c_25 = value_25
                        _roots.scopes[-1].append(local_t2p_l2879_a3a324f11c_25)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_27 = state.global____npm_cache_packages_77ff974cddf37ce0f2_978b8cd868.get()
                        _stmt_stack[-1].append(value_27)
                        value_28 = _Cell(value_27)
                        _stmt_stack[-1].append(value_28)
                        value_29 = _Cell("DRAFT_STATE")
                        _stmt_stack[-1].append(value_29)
                        value_30 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_28, value_29)
                        _stmt_stack[-1].append(value_30)
                        local_t2p_l2880_e3fd7a56c0_30 = value_30
                        _roots.scopes[-1].append(local_t2p_l2880_e3fd7a56c0_30)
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
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_32 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                    _stmt_stack[-1].append(value_32)
                                    local_t2p_l2881_34a726802b_32 = value_32
                                    _roots.scopes[-1].append(local_t2p_l2881_34a726802b_32)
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
                                    value_34 = local_t2p_l2881_34a726802b_32
                                    value_35 = _Cell(value_34)
                                    _stmt_stack[-1].append(value_35)
                                    value_36 = _Cell("type_")
                                    _stmt_stack[-1].append(value_36)
                                    value_37 = 3.0
                                    value_38 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_37,))
                                    _stmt_stack[-1].append(value_38)
                                    value_39 = _Cell(value_38)
                                    _stmt_stack[-1].append(value_39)
                                    value_40 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_35, value_36, value_39)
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
                                    value_41 = local_t2p_l2881_34a726802b_32
                                    value_42 = _Cell(value_41)
                                    _stmt_stack[-1].append(value_42)
                                    value_43 = _Cell("parent_")
                                    _stmt_stack[-1].append(value_43)
                                    value_44 = local_t2p_l2876_52add3e195_6.get()
                                    _stmt_stack[-1].append(value_44)
                                    value_45 = _Cell(value_44)
                                    _stmt_stack[-1].append(value_45)
                                    value_46 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_42, value_43, value_45)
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
                                    value_47 = local_t2p_l2881_34a726802b_32
                                    value_48 = _Cell(value_47)
                                    _stmt_stack[-1].append(value_48)
                                    value_49 = _Cell("scope_")
                                    _stmt_stack[-1].append(value_49)
                                    value_50 = local_t2p_l2876_52add3e195_6.get()
                                    _stmt_stack[-1].append(value_50)
                                    value_51 = _Cell(value_50)
                                    _stmt_stack[-1].append(value_51)
                                    value_52 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_51)
                                    if value_52:
                                        value_54 = local_t2p_l2876_52add3e195_6.get()
                                        _stmt_stack[-1].append(value_54)
                                        value_55 = _Cell(value_54)
                                        _stmt_stack[-1].append(value_55)
                                        value_56 = _Cell("scope_")
                                        _stmt_stack[-1].append(value_56)
                                        value_57 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_55, value_56)
                                        _stmt_stack[-1].append(value_57)
                                        value_53 = value_57
                                    else:
                                        value_58 = _Cell("___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:6942")
                                        _stmt_stack[-1].append(value_58)
                                        value_59 = _Cell("getCurrentScope")
                                        _stmt_stack[-1].append(value_59)
                                        value_60 = _Cell(0.0)
                                        _stmt_stack[-1].append(value_60)
                                        value_61 = _Cell("")
                                        _stmt_stack[-1].append(value_61)
                                        value_62 = _Cell(True)
                                        _stmt_stack[-1].append(value_62)
                                        value_63 = _Cell(True)
                                        _stmt_stack[-1].append(value_63)
                                        def value_64():
                                            def invoke(argument0, argument1, argument2, argument3):
                                                return unit_609a8d483fcd.fn____npm_cache_packages_77ff974cddf37ce0f2_0b2c2e0cd6(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                            def clone():
                                                return value_64()
                                            return _Function(unit_609a8d483fcd.fn____npm_cache_packages_77ff974cddf37ce0f2_0b2c2e0cd6, invoke, clone, state._function_code(unit_609a8d483fcd.fn____npm_cache_packages_77ff974cddf37ce0f2_0b2c2e0cd6), (state, ))
                                        value_65 = _roots.keep(value_64())
                                        value_66 = _Cell(value_65)
                                        _stmt_stack[-1].append(value_66)
                                        value_67 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_58, value_59, value_60, value_61, value_62, value_63, value_66)
                                        _stmt_stack[-1].append(value_67)
                                        value_68 = _Cell(value_67)
                                        _stmt_stack[-1].append(value_68)
                                        value_69 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        _stmt_stack[-1].append(value_69)
                                        value_70 = _Cell(value_69)
                                        _stmt_stack[-1].append(value_70)
                                        def value_71():
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_72 = _Vector([], 0)
                                                    local_t2p_l2882_d7691964a6_72 = _roots.bind(_Cell(value_72))
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_74 = _roots.keep(local_t2p_l2882_d7691964a6_72)
                                                value_75 = value_74
                                            return value_75
                                        value_76 = _roots.keep(value_71())
                                        value_77 = _Cell(value_76)
                                        _stmt_stack[-1].append(value_77)
                                        value_78 = _Cell("getCurrentScope")
                                        _stmt_stack[-1].append(value_78)
                                        value_79 = _Cell(True)
                                        _stmt_stack[-1].append(value_79)
                                        value_80 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_68, value_70, value_77, value_78, value_79)
                                        _stmt_stack[-1].append(value_80)
                                        value_53 = value_80
                                    value_81 = _Cell(value_53)
                                    _stmt_stack[-1].append(value_81)
                                    value_82 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_48, value_49, value_81)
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
                                    value_83 = local_t2p_l2881_34a726802b_32
                                    value_84 = _Cell(value_83)
                                    _stmt_stack[-1].append(value_84)
                                    value_85 = _Cell("modified_")
                                    _stmt_stack[-1].append(value_85)
                                    value_86 = False
                                    value_87 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_86,))
                                    _stmt_stack[-1].append(value_87)
                                    value_88 = _Cell(value_87)
                                    _stmt_stack[-1].append(value_88)
                                    value_89 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_84, value_85, value_88)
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
                                    value_90 = local_t2p_l2881_34a726802b_32
                                    value_91 = _Cell(value_90)
                                    _stmt_stack[-1].append(value_91)
                                    value_92 = _Cell("finalized_")
                                    _stmt_stack[-1].append(value_92)
                                    value_93 = False
                                    value_94 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_93,))
                                    _stmt_stack[-1].append(value_94)
                                    value_95 = _Cell(value_94)
                                    _stmt_stack[-1].append(value_95)
                                    value_96 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_91, value_92, value_95)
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
                                    value_97 = local_t2p_l2881_34a726802b_32
                                    value_98 = _Cell(value_97)
                                    _stmt_stack[-1].append(value_98)
                                    value_99 = _Cell("copy_")
                                    _stmt_stack[-1].append(value_99)
                                    with _roots.heap.scope_context:
                                        try:
                                            value_100 = 0.0
                                            value_101 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_100,))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_102 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        _stmt_stack[-1].append(value_102)
                                        value_103 = value_102
                                    value_104 = _Cell(value_103)
                                    _stmt_stack[-1].append(value_104)
                                    value_105 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_98, value_99, value_104)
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
                                    value_106 = local_t2p_l2881_34a726802b_32
                                    value_107 = _Cell(value_106)
                                    _stmt_stack[-1].append(value_107)
                                    value_108 = _Cell("base_")
                                    _stmt_stack[-1].append(value_108)
                                    value_109 = local_t2p_l2875_fa6bfcd261_5.get()
                                    _stmt_stack[-1].append(value_109)
                                    value_110 = _Cell(value_109)
                                    _stmt_stack[-1].append(value_110)
                                    value_111 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_107, value_108, value_110)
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
                                    value_112 = local_t2p_l2881_34a726802b_32
                                    value_113 = _Cell(value_112)
                                    _stmt_stack[-1].append(value_113)
                                    value_114 = _Cell("draft_")
                                    _stmt_stack[-1].append(value_114)
                                    value_115 = local_t2p_l2873_c16f6eaadb_3.get()
                                    _stmt_stack[-1].append(value_115)
                                    value_116 = _Cell(value_115)
                                    _stmt_stack[-1].append(value_116)
                                    value_117 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_113, value_114, value_116)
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
                                    value_118 = local_t2p_l2881_34a726802b_32
                                    value_119 = _Cell(value_118)
                                    _stmt_stack[-1].append(value_119)
                                    value_120 = _Cell("drafts_")
                                    _stmt_stack[-1].append(value_120)
                                    value_121 = _Cell("Map")
                                    _stmt_stack[-1].append(value_121)
                                    value_122 = _Cell(True)
                                    _stmt_stack[-1].append(value_122)
                                    value_123 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_121, value_122)
                                    _stmt_stack[-1].append(value_123)
                                    value_124 = _Cell(value_123)
                                    _stmt_stack[-1].append(value_124)
                                    with _roots.heap.scope_context:
                                        try:
                                            value_125 = _Vector([], 0)
                                            local_t2p_l2883_26a18b66a6_125 = _roots.bind(_Cell(value_125))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_127 = _roots.keep(local_t2p_l2883_26a18b66a6_125)
                                        value_128 = value_127
                                    value_129 = _Cell(value_128)
                                    _stmt_stack[-1].append(value_129)
                                    value_130 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2(state, value_124, value_129)
                                    _stmt_stack[-1].append(value_130)
                                    value_131 = _Cell(value_130)
                                    _stmt_stack[-1].append(value_131)
                                    value_132 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_119, value_120, value_131)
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
                                    value_133 = local_t2p_l2881_34a726802b_32
                                    value_134 = _Cell(value_133)
                                    _stmt_stack[-1].append(value_134)
                                    value_135 = _Cell("revoked_")
                                    _stmt_stack[-1].append(value_135)
                                    value_136 = False
                                    value_137 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_136,))
                                    _stmt_stack[-1].append(value_137)
                                    value_138 = _Cell(value_137)
                                    _stmt_stack[-1].append(value_138)
                                    value_139 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_134, value_135, value_138)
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
                                    value_140 = local_t2p_l2881_34a726802b_32
                                    value_141 = _Cell(value_140)
                                    _stmt_stack[-1].append(value_141)
                                    value_142 = _Cell("isManual_")
                                    _stmt_stack[-1].append(value_142)
                                    value_143 = False
                                    value_144 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_143,))
                                    _stmt_stack[-1].append(value_144)
                                    value_145 = _Cell(value_144)
                                    _stmt_stack[-1].append(value_145)
                                    value_146 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_141, value_142, value_145)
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
                                value_147 = local_t2p_l2881_34a726802b_32
                                value_148 = value_147
                            local_t2p_l2884_5eae0c7da6_148 = value_148
                            _roots.scopes[-1].append(local_t2p_l2884_5eae0c7da6_148)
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
                            value_150 = local_t2p_l2879_a3a324f11c_25
                            value_151 = _Cell(value_150)
                            _stmt_stack[-1].append(value_151)
                            value_152 = local_t2p_l2880_e3fd7a56c0_30
                            value_153 = _Cell(value_152)
                            _stmt_stack[-1].append(value_153)
                            value_154 = local_t2p_l2884_5eae0c7da6_148
                            value_155 = _Cell(value_154)
                            _stmt_stack[-1].append(value_155)
                            value_156 = _Cell(True)
                            _stmt_stack[-1].append(value_156)
                            value_157 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_151, value_153, value_155, value_156)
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
                        value_158 = local_t2p_l2884_5eae0c7da6_148
                        value_159 = value_158
                    value_160 = _roots.keep(value_159)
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
                value_161 = local_t2p_l2873_c16f6eaadb_3.get()
                _roots.operands[0].append(value_161)
                return value_161
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value
