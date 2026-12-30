# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zod._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zod import _values as _storage
_linked_fn____npm_cache_packages_e149b34141797f1bdf_e9f581e62a = False
def fn____npm_cache_packages_e149b34141797f1bdf_e9f581e62a(state, local_t2p_l197_205f8a75d2_0, local_t2p_l198_da5bf2b888_1, local_t2p_l199_7c77063e68_2, local_t2p_l200_41909c15b8_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_e9f581e62a"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_e9f581e62a, unit_ac73ed8aef22
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_e9f581e62a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_e9f581e62a = True
    with state._heap.frame(state, (local_t2p_l197_205f8a75d2_0, local_t2p_l198_da5bf2b888_1, local_t2p_l199_7c77063e68_2, local_t2p_l200_41909c15b8_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l197_205f8a75d2_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell("message")
                _stmt_stack[-1].append(value_7)
                value_8 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_6, value_7)
                _stmt_stack[-1].append(value_8)
                _roots.operands[0].append(value_8)
                return value_8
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

def fn____npm_cache_packages_e149b34141797f1bdf_e539744d48(state, local_t2p_l201_6cec617665_0, local_t2p_l202_29620d5fd4_1, local_t2p_l203_4e0e49947a_2, local_t2p_l204_5d2babe075_3, local_t2p_l205_1523613f66_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_e539744d48"
    with state._heap.frame(state, (local_t2p_l201_6cec617665_0, local_t2p_l202_29620d5fd4_1, local_t2p_l203_4e0e49947a_2, local_t2p_l204_5d2babe075_3, local_t2p_l205_1523613f66_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l201_6cec617665_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l205_1523613f66_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l202_29620d5fd4_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l203_4e0e49947a_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = fn____npm_cache_packages_e149b34141797f1bdf_e9f581e62a(state, value_7, value_9, value_11, value_13)
                _stmt_stack[-1].append(value_14)
                _roots.operands[0].append(value_14)
                return value_14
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_18978d5f94 = False
def fn____npm_cache_packages_e149b34141797f1bdf_18978d5f94(state, local_t2p_l298_485020c907_0, local_t2p_l299_75376850f1_1, local_t2p_l300_5837fcac6d_2, local_t2p_l301_ffbfeb1fe0_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_18978d5f94"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_18978d5f94, unit_ac73ed8aef22
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_18978d5f94:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_18978d5f94 = True
    with state._heap.frame(state, (local_t2p_l298_485020c907_0, local_t2p_l299_75376850f1_1, local_t2p_l300_5837fcac6d_2, local_t2p_l301_ffbfeb1fe0_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l301_ffbfeb1fe0_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell("message")
                _stmt_stack[-1].append(value_7)
                value_8 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_6, value_7)
                _stmt_stack[-1].append(value_8)
                _roots.operands[0].append(value_8)
                return value_8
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_b944e8c7d5 = False
def fn____npm_cache_packages_e149b34141797f1bdf_b944e8c7d5(state, local_t2p_l302_10e8864d93_0, local_t2p_l303_3e82642130_1, local_t2p_l304_f7bf752b09_2, local_t2p_l305_b60955803d_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_b944e8c7d5"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_b944e8c7d5, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_b944e8c7d5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_b944e8c7d5 = True
    with state._heap.frame(state, (local_t2p_l302_10e8864d93_0, local_t2p_l303_3e82642130_1, local_t2p_l304_f7bf752b09_2, local_t2p_l305_b60955803d_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l305_b60955803d_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l302_10e8864d93_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l303_3e82642130_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l305_b60955803d_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = fn____npm_cache_packages_e149b34141797f1bdf_18978d5f94(state, value_6, value_8, value_10, value_15)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_f4fbc640ff = False
def fn____npm_cache_packages_e149b34141797f1bdf_f4fbc640ff(state, local_t2p_l421_8683cd7679_0, local_t2p_l422_e0d8907585_1, local_t2p_l423_fc274b76e1_2, local_t2p_l424_7b20a309d4_3, local_t2p_l425_ecf64a3b95_4, local_t2p_l426_7af04a8f4d_5, local_t2p_l427_7597dba74e_6, local_t2p_l428_bb839307d8_7):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_f4fbc640ff"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_f4fbc640ff, unit_232313f05355, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_704840b5a92e, unit_73e301235121, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c, unit_eb829ee37b31, unit_f27a6b9cd6f7, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_f4fbc640ff:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_npm_zod.units.v4.core.errors_9b5c07b2a9.functions import part_d as unit_704840b5a92e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_f4fbc640ff = True
    with state._heap.frame(state, (local_t2p_l421_8683cd7679_0, local_t2p_l422_e0d8907585_1, local_t2p_l423_fc274b76e1_2, local_t2p_l424_7b20a309d4_3, local_t2p_l425_ecf64a3b95_4, local_t2p_l426_7af04a8f4d_5, local_t2p_l427_7597dba74e_6, local_t2p_l428_bb839307d8_7,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_9 = local_t2p_l428_bb839307d8_7.get()
                        local_t2p_l429_566fb868c4_9 = value_9
                        _roots.scopes[-1].append(local_t2p_l429_566fb868c4_9)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_11 = local_t2p_l429_566fb868c4_9
                    value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                    _stmt_stack[-1].append(value_12)
                    value_13 = _storage._equal_e18b50ad06c684(value_11, value_12)
                    if value_13:
                        with _roots.heap.scope_context:
                            try:
                                value_15 = _Vector([], 0)
                                local_t2p_l430_688a88d892_15 = _roots.bind(_Cell(value_15))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_17 = _roots.keep(local_t2p_l430_688a88d892_15)
                            value_18 = value_17
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_19)
                        _stmt_stack[-1].append(value_20)
                        value_14 = value_20
                    else:
                        value_21 = local_t2p_l429_566fb868c4_9
                        value_14 = value_21
                    value_22 = _roots.keep(value_14)
                local_t2p_l431_a3c7a6ae7b_22 = _roots.bind(_Cell(value_22))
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
                value_24 = _Cell("_a")
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(True)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_24, value_25)
                _stmt_stack[-1].append(value_26)
                local_t2p_l432_a407c87dff_26 = _roots.bind(_Cell(value_26))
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
                value_28 = local_t2p_l432_a407c87dff_26.get()
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_29, value_31)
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
                        value_33 = local_t2p_l427_7597dba74e_6.get()
                        _stmt_stack[-1].append(value_33)
                        value_34 = _Cell(value_33)
                        _stmt_stack[-1].append(value_34)
                        value_35 = _Cell("issues")
                        _stmt_stack[-1].append(value_35)
                        value_36 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_34, value_35)
                        _stmt_stack[-1].append(value_36)
                        value_37 = _Cell(value_36)
                        _stmt_stack[-1].append(value_37)
                        value_38 = unit_de618a50001c.fn_t2p_rt_core_ts_jsForOfStart_282654____0e673d8674(state, value_37)
                        _stmt_stack[-1].append(value_38)
                        local_t2p_l433_9754cc4ce1_38 = _roots.bind(_Cell(value_38))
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
                        value_40 = local_t2p_l433_9754cc4ce1_38.get()
                        _stmt_stack[-1].append(value_40)
                        value_41 = _Cell(value_40)
                        _stmt_stack[-1].append(value_41)
                        value_42 = _Cell(0.0)
                        _stmt_stack[-1].append(value_42)
                        value_43 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_41, value_42)
                        local_t2p_l434_82ee72bd7a_43 = value_43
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
                        value_45 = None
                        try:
                            try:
                                with _roots.heap.statement_context:
                                    while True:
                                        try:
                                            value_47 = local_t2p_l434_82ee72bd7a_43
                                            value_48 = value_47 >= 0.0
                                            value_49 = value_48
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        if not value_49:
                                            break
                                        try:
                                            def value_50():
                                                nonlocal local_t2p_l434_82ee72bd7a_43
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_51 = local_t2p_l433_9754cc4ce1_38.get()
                                                        _stmt_stack[-1].append(value_51)
                                                        value_52 = _Cell(value_51)
                                                        _stmt_stack[-1].append(value_52)
                                                        value_53 = local_t2p_l434_82ee72bd7a_43
                                                        value_54 = _Cell(value_53)
                                                        _stmt_stack[-1].append(value_54)
                                                        value_55 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForOfAt_287495____d78341d09b(state, value_52, value_54)
                                                        _stmt_stack[-1].append(value_55)
                                                        local_t2p_l435_db9aa165d2_55 = _roots.bind(_Cell(value_55))
                                                    with _roots.heap.statement_context:
                                                        try:
                                                            local_t2p_l436_f9299e6a57_56 = True
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        with _roots.heap.statement_context:
                                                            value_58 = local_t2p_l436_f9299e6a57_56
                                                            if value_58:
                                                                with _roots.heap.statement_context:
                                                                    with _roots.heap.scope_context:
                                                                        with _roots.heap.statement_context:
                                                                            value_59 = local_t2p_l435_db9aa165d2_55.get()
                                                                            _stmt_stack[-1].append(value_59)
                                                                            value_60 = _Cell(value_59)
                                                                            _stmt_stack[-1].append(value_60)
                                                                            value_61 = _Cell("code")
                                                                            _stmt_stack[-1].append(value_61)
                                                                            value_62 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_60, value_61)
                                                                            _stmt_stack[-1].append(value_62)
                                                                            value_63 = _Cell(value_62)
                                                                            _stmt_stack[-1].append(value_63)
                                                                            value_64 = "invalid_union"
                                                                            value_65 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_64,))
                                                                            _stmt_stack[-1].append(value_65)
                                                                            value_66 = _Cell(value_65)
                                                                            _stmt_stack[-1].append(value_66)
                                                                            value_67 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_63, value_66)
                                                                            value_68 = value_67
                                                                            value_69 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_68,))
                                                                            _stmt_stack[-1].append(value_69)
                                                                            local_t2p_l437_889804e607_69 = value_69
                                                                            _roots.scopes[-1].append(local_t2p_l437_889804e607_69)
                                                                        value_71 = local_t2p_l437_889804e607_69
                                                                        value_72 = _Cell(value_71)
                                                                        _stmt_stack[-1].append(value_72)
                                                                        value_73 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_72)
                                                                        if value_73:
                                                                            value_75 = local_t2p_l435_db9aa165d2_55.get()
                                                                            _stmt_stack[-1].append(value_75)
                                                                            value_76 = _Cell(value_75)
                                                                            _stmt_stack[-1].append(value_76)
                                                                            value_77 = _Cell("errors")
                                                                            _stmt_stack[-1].append(value_77)
                                                                            value_78 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_76, value_77)
                                                                            _stmt_stack[-1].append(value_78)
                                                                            value_79 = _Cell(value_78)
                                                                            _stmt_stack[-1].append(value_79)
                                                                            value_80 = _Cell("length")
                                                                            _stmt_stack[-1].append(value_80)
                                                                            value_81 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_79, value_80)
                                                                            _stmt_stack[-1].append(value_81)
                                                                            value_74 = value_81
                                                                        else:
                                                                            value_82 = local_t2p_l437_889804e607_69
                                                                            value_74 = value_82
                                                                        value_83 = _roots.keep(value_74)
                                                                    value_84 = _Cell(value_83)
                                                                    _stmt_stack[-1].append(value_84)
                                                                    value_85 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_84)
                                                                    if value_85:
                                                                        try:
                                                                            local_t2p_l436_f9299e6a57_56 = False
                                                                        finally:
                                                                            if _stmt_heap.tables:
                                                                                _stmt_heap.work += 1
                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                    _stmt_heap.collect()
                                                                        with _roots.heap.statement_context:
                                                                            with _roots.heap.scope_context:
                                                                                with _roots.heap.statement_context:
                                                                                    value_86 = local_t2p_l435_db9aa165d2_55.get()
                                                                                    _stmt_stack[-1].append(value_86)
                                                                                    value_87 = _Cell(value_86)
                                                                                    _stmt_stack[-1].append(value_87)
                                                                                    value_88 = _Cell("errors")
                                                                                    _stmt_stack[-1].append(value_88)
                                                                                    value_89 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_87, value_88)
                                                                                    _stmt_stack[-1].append(value_89)
                                                                                    local_t2p_l438_aa2616c465_89 = value_89
                                                                                    _roots.scopes[-1].append(local_t2p_l438_aa2616c465_89)
                                                                                with _roots.heap.statement_context:
                                                                                    value_91 = local_t2p_l438_aa2616c465_89
                                                                                    value_92 = _Cell(value_91)
                                                                                    _stmt_stack[-1].append(value_92)
                                                                                    value_93 = "map"
                                                                                    value_94 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_93,))
                                                                                    _stmt_stack[-1].append(value_94)
                                                                                    value_95 = _Cell(value_94)
                                                                                    _stmt_stack[-1].append(value_95)
                                                                                    value_96 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_92, value_95)
                                                                                    _stmt_stack[-1].append(value_96)
                                                                                    local_t2p_l439_3c123da189_96 = value_96
                                                                                    _roots.scopes[-1].append(local_t2p_l439_3c123da189_96)
                                                                                with _roots.heap.statement_context:
                                                                                    value_98 = local_t2p_l438_aa2616c465_89
                                                                                    value_99 = _Cell(value_98)
                                                                                    _stmt_stack[-1].append(value_99)
                                                                                    value_100 = local_t2p_l439_3c123da189_96
                                                                                    value_101 = _Cell(value_100)
                                                                                    _stmt_stack[-1].append(value_101)
                                                                                    value_102 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_99, value_101)
                                                                                    _stmt_stack[-1].append(value_102)
                                                                                    local_t2p_l440_8d797c0d3a_102 = value_102
                                                                                    _roots.scopes[-1].append(local_t2p_l440_8d797c0d3a_102)
                                                                                value_104 = local_t2p_l440_8d797c0d3a_102
                                                                                value_105 = _Cell(value_104)
                                                                                _stmt_stack[-1].append(value_105)
                                                                                value_106 = local_t2p_l438_aa2616c465_89
                                                                                value_107 = _Cell(value_106)
                                                                                _stmt_stack[-1].append(value_107)
                                                                                value_108 = local_t2p_l439_3c123da189_96
                                                                                value_109 = _Cell(value_108)
                                                                                _stmt_stack[-1].append(value_109)
                                                                                with _roots.heap.scope_context:
                                                                                    with _roots.heap.statement_context:
                                                                                        value_110 = _Cell("")
                                                                                        _stmt_stack[-1].append(value_110)
                                                                                        value_111 = _Cell(1.0)
                                                                                        _stmt_stack[-1].append(value_111)
                                                                                        value_112 = _Cell("(issues) => processError({ issues }, [...path, ...issue.path])")
                                                                                        _stmt_stack[-1].append(value_112)
                                                                                        value_113 = _Cell(False)
                                                                                        _stmt_stack[-1].append(value_113)
                                                                                        value_114 = _Cell(True)
                                                                                        _stmt_stack[-1].append(value_114)
                                                                                        value_115 = local_t2p_l423_fc274b76e1_2.get()
                                                                                        _stmt_stack[-1].append(value_115)
                                                                                        value_116 = _Cell(value_115)
                                                                                        _stmt_stack[-1].append(value_116)
                                                                                        value_117 = local_t2p_l431_a3c7a6ae7b_22.get()
                                                                                        _stmt_stack[-1].append(value_117)
                                                                                        value_118 = _Cell(value_117)
                                                                                        _stmt_stack[-1].append(value_118)
                                                                                        value_119 = local_t2p_l435_db9aa165d2_55.get()
                                                                                        _stmt_stack[-1].append(value_119)
                                                                                        value_120 = _Cell(value_119)
                                                                                        _stmt_stack[-1].append(value_120)
                                                                                        def value_121(capture0, capture1, capture2):
                                                                                            def invoke(argument3, argument4, argument5, argument6):
                                                                                                return unit_704840b5a92e.fn____npm_cache_packages_e149b34141797f1bdf_a5ec0fb55b(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4), _Cell(argument5), _Cell(argument6))
                                                                                            def clone():
                                                                                                value_122 = capture0.get()
                                                                                                value_123 = _Cell(value_122)
                                                                                                value_124 = capture1.get()
                                                                                                value_125 = _storage._copy_e18b50ad06c684(value_124, True)
                                                                                                value_126 = _Cell(value_125)
                                                                                                value_127 = capture2.get()
                                                                                                value_128 = _storage._copy_e18b50ad06c684(value_127, True)
                                                                                                value_129 = _Cell(value_128)
                                                                                                return value_121(value_123, value_126, value_129)
                                                                                            return _Function(unit_704840b5a92e.fn____npm_cache_packages_e149b34141797f1bdf_a5ec0fb55b, invoke, clone, state._function_code(unit_704840b5a92e.fn____npm_cache_packages_e149b34141797f1bdf_a5ec0fb55b), (state, capture0, capture1, capture2,))
                                                                                        value_130 = _roots.keep(value_121(value_116, value_118, value_120))
                                                                                        value_131 = _Cell(value_130)
                                                                                        _stmt_stack[-1].append(value_131)
                                                                                        value_132 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_110, value_111, value_112, value_113, value_114, value_131)
                                                                                        _stmt_stack[-1].append(value_132)
                                                                                        value_133 = _Cell(value_132)
                                                                                        _stmt_stack[-1].append(value_133)
                                                                                        value_134 = _roots.keep(_Vector([value_133], 1))
                                                                                        local_t2p_l441_8510a59661_134 = _roots.bind(_Cell(value_134))
                                                                                    value_136 = _roots.keep(local_t2p_l441_8510a59661_134)
                                                                                    value_137 = value_136
                                                                                value_138 = _Cell(value_137)
                                                                                _stmt_stack[-1].append(value_138)
                                                                                value_139 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_105, value_107, value_109, value_138)
                                                                                _stmt_stack[-1].append(value_139)
                                                                                value_140 = value_139
                                                                    else:
                                                                        pass
                                                            else:
                                                                pass
                                                        with _roots.heap.statement_context:
                                                            value_141 = local_t2p_l436_f9299e6a57_56
                                                            if value_141:
                                                                with _roots.heap.statement_context:
                                                                    value_142 = local_t2p_l435_db9aa165d2_55.get()
                                                                    _stmt_stack[-1].append(value_142)
                                                                    value_143 = _Cell(value_142)
                                                                    _stmt_stack[-1].append(value_143)
                                                                    value_144 = _Cell("code")
                                                                    _stmt_stack[-1].append(value_144)
                                                                    value_145 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_143, value_144)
                                                                    _stmt_stack[-1].append(value_145)
                                                                    value_146 = _Cell(value_145)
                                                                    _stmt_stack[-1].append(value_146)
                                                                    value_147 = "invalid_key"
                                                                    value_148 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_147,))
                                                                    _stmt_stack[-1].append(value_148)
                                                                    value_149 = _Cell(value_148)
                                                                    _stmt_stack[-1].append(value_149)
                                                                    value_150 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_146, value_149)
                                                                    value_151 = value_150
                                                                    value_152 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_151,))
                                                                    _stmt_stack[-1].append(value_152)
                                                                    value_153 = _Cell(value_152)
                                                                    _stmt_stack[-1].append(value_153)
                                                                    value_154 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_153)
                                                                    if value_154:
                                                                        try:
                                                                            local_t2p_l436_f9299e6a57_56 = False
                                                                        finally:
                                                                            if _stmt_heap.tables:
                                                                                _stmt_heap.work += 1
                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                    _stmt_heap.collect()
                                                                        with _roots.heap.statement_context:
                                                                            value_155 = local_t2p_l423_fc274b76e1_2.get()
                                                                            _stmt_stack[-1].append(value_155)
                                                                            value_156 = _Cell(value_155)
                                                                            _stmt_stack[-1].append(value_156)
                                                                            value_157 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_156)
                                                                            _stmt_stack[-1].append(value_157)
                                                                            value_158 = _Cell(value_157)
                                                                            _stmt_stack[-1].append(value_158)
                                                                            value_159 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                                            _stmt_stack[-1].append(value_159)
                                                                            value_160 = _Cell(value_159)
                                                                            _stmt_stack[-1].append(value_160)
                                                                            with _roots.heap.scope_context:
                                                                                with _roots.heap.statement_context:
                                                                                    with _roots.heap.scope_context:
                                                                                        with _roots.heap.statement_context:
                                                                                            value_161 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                                                                            _stmt_stack[-1].append(value_161)
                                                                                            local_t2p_l442_981916214f_161 = value_161
                                                                                            _roots.scopes[-1].append(local_t2p_l442_981916214f_161)
                                                                                        with _roots.heap.statement_context:
                                                                                            value_163 = local_t2p_l442_981916214f_161
                                                                                            value_164 = _Cell(value_163)
                                                                                            _stmt_stack[-1].append(value_164)
                                                                                            value_165 = _Cell("issues")
                                                                                            _stmt_stack[-1].append(value_165)
                                                                                            value_166 = local_t2p_l435_db9aa165d2_55.get()
                                                                                            _stmt_stack[-1].append(value_166)
                                                                                            value_167 = _Cell(value_166)
                                                                                            _stmt_stack[-1].append(value_167)
                                                                                            value_168 = _Cell("issues")
                                                                                            _stmt_stack[-1].append(value_168)
                                                                                            value_169 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_167, value_168)
                                                                                            _stmt_stack[-1].append(value_169)
                                                                                            value_170 = _Cell(value_169)
                                                                                            _stmt_stack[-1].append(value_170)
                                                                                            value_171 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_164, value_165, value_170)
                                                                                        value_172 = local_t2p_l442_981916214f_161
                                                                                        value_173 = value_172
                                                                                    value_174 = _Cell(value_173)
                                                                                    _stmt_stack[-1].append(value_174)
                                                                                    with _roots.heap.scope_context:
                                                                                        try:
                                                                                            value_175 = _Vector([], 0)
                                                                                            local_t2p_l443_7cdff1acde_175 = _roots.bind(_Cell(value_175))
                                                                                        finally:
                                                                                            if _stmt_heap.tables:
                                                                                                _stmt_heap.work += 1
                                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                    _stmt_heap.collect()
                                                                                        with _roots.heap.statement_context:
                                                                                            value_177 = _roots.keep(local_t2p_l443_7cdff1acde_175)
                                                                                            value_178 = _Cell(value_177)
                                                                                            _stmt_stack[-1].append(value_178)
                                                                                            value_179 = local_t2p_l431_a3c7a6ae7b_22.get()
                                                                                            _stmt_stack[-1].append(value_179)
                                                                                            value_180 = _Cell(value_179)
                                                                                            _stmt_stack[-1].append(value_180)
                                                                                            value_181 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSpreadInto_288579____b1ff4e4db0(state, value_178, value_180)
                                                                                        with _roots.heap.statement_context:
                                                                                            value_182 = _roots.keep(local_t2p_l443_7cdff1acde_175)
                                                                                            value_183 = _Cell(value_182)
                                                                                            _stmt_stack[-1].append(value_183)
                                                                                            value_184 = local_t2p_l435_db9aa165d2_55.get()
                                                                                            _stmt_stack[-1].append(value_184)
                                                                                            value_185 = _Cell(value_184)
                                                                                            _stmt_stack[-1].append(value_185)
                                                                                            value_186 = _Cell("path")
                                                                                            _stmt_stack[-1].append(value_186)
                                                                                            value_187 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_185, value_186)
                                                                                            _stmt_stack[-1].append(value_187)
                                                                                            value_188 = _Cell(value_187)
                                                                                            _stmt_stack[-1].append(value_188)
                                                                                            value_189 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSpreadInto_288579____b1ff4e4db0(state, value_183, value_188)
                                                                                        value_190 = _roots.keep(local_t2p_l443_7cdff1acde_175)
                                                                                        value_191 = value_190
                                                                                    value_192 = _Cell(value_191)
                                                                                    _stmt_stack[-1].append(value_192)
                                                                                    value_193 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_192)
                                                                                    _stmt_stack[-1].append(value_193)
                                                                                    value_194 = _Cell(value_193)
                                                                                    _stmt_stack[-1].append(value_194)
                                                                                    value_195 = _roots.keep(_Vector([value_174, value_194], 2))
                                                                                    local_t2p_l444_0c7325cf67_195 = _roots.bind(_Cell(value_195))
                                                                                value_197 = _roots.keep(local_t2p_l444_0c7325cf67_195)
                                                                                value_198 = value_197
                                                                            value_199 = _Cell(value_198)
                                                                            _stmt_stack[-1].append(value_199)
                                                                            value_200 = _Cell("processError")
                                                                            _stmt_stack[-1].append(value_200)
                                                                            value_201 = _Cell(True)
                                                                            _stmt_stack[-1].append(value_201)
                                                                            value_202 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_158, value_160, value_199, value_200, value_201)
                                                                            _stmt_stack[-1].append(value_202)
                                                                    else:
                                                                        pass
                                                            else:
                                                                pass
                                                        with _roots.heap.statement_context:
                                                            value_203 = local_t2p_l436_f9299e6a57_56
                                                            if value_203:
                                                                with _roots.heap.statement_context:
                                                                    value_204 = local_t2p_l435_db9aa165d2_55.get()
                                                                    _stmt_stack[-1].append(value_204)
                                                                    value_205 = _Cell(value_204)
                                                                    _stmt_stack[-1].append(value_205)
                                                                    value_206 = _Cell("code")
                                                                    _stmt_stack[-1].append(value_206)
                                                                    value_207 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_205, value_206)
                                                                    _stmt_stack[-1].append(value_207)
                                                                    value_208 = _Cell(value_207)
                                                                    _stmt_stack[-1].append(value_208)
                                                                    value_209 = "invalid_element"
                                                                    value_210 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_209,))
                                                                    _stmt_stack[-1].append(value_210)
                                                                    value_211 = _Cell(value_210)
                                                                    _stmt_stack[-1].append(value_211)
                                                                    value_212 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_208, value_211)
                                                                    value_213 = value_212
                                                                    value_214 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_213,))
                                                                    _stmt_stack[-1].append(value_214)
                                                                    value_215 = _Cell(value_214)
                                                                    _stmt_stack[-1].append(value_215)
                                                                    value_216 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_215)
                                                                    if value_216:
                                                                        try:
                                                                            local_t2p_l436_f9299e6a57_56 = False
                                                                        finally:
                                                                            if _stmt_heap.tables:
                                                                                _stmt_heap.work += 1
                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                    _stmt_heap.collect()
                                                                        with _roots.heap.statement_context:
                                                                            value_217 = local_t2p_l423_fc274b76e1_2.get()
                                                                            _stmt_stack[-1].append(value_217)
                                                                            value_218 = _Cell(value_217)
                                                                            _stmt_stack[-1].append(value_218)
                                                                            value_219 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_218)
                                                                            _stmt_stack[-1].append(value_219)
                                                                            value_220 = _Cell(value_219)
                                                                            _stmt_stack[-1].append(value_220)
                                                                            value_221 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                                            _stmt_stack[-1].append(value_221)
                                                                            value_222 = _Cell(value_221)
                                                                            _stmt_stack[-1].append(value_222)
                                                                            with _roots.heap.scope_context:
                                                                                with _roots.heap.statement_context:
                                                                                    with _roots.heap.scope_context:
                                                                                        with _roots.heap.statement_context:
                                                                                            value_223 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                                                                            _stmt_stack[-1].append(value_223)
                                                                                            local_t2p_l445_8af2c7bced_223 = value_223
                                                                                            _roots.scopes[-1].append(local_t2p_l445_8af2c7bced_223)
                                                                                        with _roots.heap.statement_context:
                                                                                            value_225 = local_t2p_l445_8af2c7bced_223
                                                                                            value_226 = _Cell(value_225)
                                                                                            _stmt_stack[-1].append(value_226)
                                                                                            value_227 = _Cell("issues")
                                                                                            _stmt_stack[-1].append(value_227)
                                                                                            value_228 = local_t2p_l435_db9aa165d2_55.get()
                                                                                            _stmt_stack[-1].append(value_228)
                                                                                            value_229 = _Cell(value_228)
                                                                                            _stmt_stack[-1].append(value_229)
                                                                                            value_230 = _Cell("issues")
                                                                                            _stmt_stack[-1].append(value_230)
                                                                                            value_231 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_229, value_230)
                                                                                            _stmt_stack[-1].append(value_231)
                                                                                            value_232 = _Cell(value_231)
                                                                                            _stmt_stack[-1].append(value_232)
                                                                                            value_233 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_226, value_227, value_232)
                                                                                        value_234 = local_t2p_l445_8af2c7bced_223
                                                                                        value_235 = value_234
                                                                                    value_236 = _Cell(value_235)
                                                                                    _stmt_stack[-1].append(value_236)
                                                                                    with _roots.heap.scope_context:
                                                                                        try:
                                                                                            value_237 = _Vector([], 0)
                                                                                            local_t2p_l446_a340583acc_237 = _roots.bind(_Cell(value_237))
                                                                                        finally:
                                                                                            if _stmt_heap.tables:
                                                                                                _stmt_heap.work += 1
                                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                    _stmt_heap.collect()
                                                                                        with _roots.heap.statement_context:
                                                                                            value_239 = _roots.keep(local_t2p_l446_a340583acc_237)
                                                                                            value_240 = _Cell(value_239)
                                                                                            _stmt_stack[-1].append(value_240)
                                                                                            value_241 = local_t2p_l431_a3c7a6ae7b_22.get()
                                                                                            _stmt_stack[-1].append(value_241)
                                                                                            value_242 = _Cell(value_241)
                                                                                            _stmt_stack[-1].append(value_242)
                                                                                            value_243 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSpreadInto_288579____b1ff4e4db0(state, value_240, value_242)
                                                                                        with _roots.heap.statement_context:
                                                                                            value_244 = _roots.keep(local_t2p_l446_a340583acc_237)
                                                                                            value_245 = _Cell(value_244)
                                                                                            _stmt_stack[-1].append(value_245)
                                                                                            value_246 = local_t2p_l435_db9aa165d2_55.get()
                                                                                            _stmt_stack[-1].append(value_246)
                                                                                            value_247 = _Cell(value_246)
                                                                                            _stmt_stack[-1].append(value_247)
                                                                                            value_248 = _Cell("path")
                                                                                            _stmt_stack[-1].append(value_248)
                                                                                            value_249 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_247, value_248)
                                                                                            _stmt_stack[-1].append(value_249)
                                                                                            value_250 = _Cell(value_249)
                                                                                            _stmt_stack[-1].append(value_250)
                                                                                            value_251 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSpreadInto_288579____b1ff4e4db0(state, value_245, value_250)
                                                                                        value_252 = _roots.keep(local_t2p_l446_a340583acc_237)
                                                                                        value_253 = value_252
                                                                                    value_254 = _Cell(value_253)
                                                                                    _stmt_stack[-1].append(value_254)
                                                                                    value_255 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_254)
                                                                                    _stmt_stack[-1].append(value_255)
                                                                                    value_256 = _Cell(value_255)
                                                                                    _stmt_stack[-1].append(value_256)
                                                                                    value_257 = _roots.keep(_Vector([value_236, value_256], 2))
                                                                                    local_t2p_l447_55e12650b7_257 = _roots.bind(_Cell(value_257))
                                                                                value_259 = _roots.keep(local_t2p_l447_55e12650b7_257)
                                                                                value_260 = value_259
                                                                            value_261 = _Cell(value_260)
                                                                            _stmt_stack[-1].append(value_261)
                                                                            value_262 = _Cell("processError")
                                                                            _stmt_stack[-1].append(value_262)
                                                                            value_263 = _Cell(True)
                                                                            _stmt_stack[-1].append(value_263)
                                                                            value_264 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_220, value_222, value_261, value_262, value_263)
                                                                            _stmt_stack[-1].append(value_264)
                                                                    else:
                                                                        pass
                                                            else:
                                                                pass
                                                        with _roots.heap.statement_context:
                                                            value_265 = local_t2p_l436_f9299e6a57_56
                                                            if value_265:
                                                                with _roots.heap.scope_context:
                                                                    with _roots.heap.statement_context:
                                                                        value_266 = _Cell("fullpath")
                                                                        _stmt_stack[-1].append(value_266)
                                                                        value_267 = _Cell(False)
                                                                        _stmt_stack[-1].append(value_267)
                                                                        value_268 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_266, value_267)
                                                                        _stmt_stack[-1].append(value_268)
                                                                        local_t2p_l448_5962b1b3fa_268 = value_268
                                                                        _roots.scopes[-1].append(local_t2p_l448_5962b1b3fa_268)
                                                                    with _roots.heap.statement_context:
                                                                        value_270 = _Cell("curr")
                                                                        _stmt_stack[-1].append(value_270)
                                                                        value_271 = _Cell(True)
                                                                        _stmt_stack[-1].append(value_271)
                                                                        value_272 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_270, value_271)
                                                                        _stmt_stack[-1].append(value_272)
                                                                        local_t2p_l449_a4336b834a_272 = _roots.bind(_Cell(value_272))
                                                                    with _roots.heap.statement_context:
                                                                        value_274 = _Cell("i")
                                                                        _stmt_stack[-1].append(value_274)
                                                                        value_275 = _Cell(True)
                                                                        _stmt_stack[-1].append(value_275)
                                                                        value_276 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_274, value_275)
                                                                        _stmt_stack[-1].append(value_276)
                                                                        local_t2p_l450_ac16e4845a_276 = _roots.bind(_Cell(value_276))
                                                                    with _roots.heap.statement_context:
                                                                        value_278 = local_t2p_l448_5962b1b3fa_268
                                                                        value_279 = _Cell(value_278)
                                                                        _stmt_stack[-1].append(value_279)
                                                                        with _roots.heap.scope_context:
                                                                            try:
                                                                                value_280 = _Vector([], 0)
                                                                                local_t2p_l451_be64301109_280 = _roots.bind(_Cell(value_280))
                                                                            finally:
                                                                                if _stmt_heap.tables:
                                                                                    _stmt_heap.work += 1
                                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                        _stmt_heap.collect()
                                                                            with _roots.heap.statement_context:
                                                                                value_282 = _roots.keep(local_t2p_l451_be64301109_280)
                                                                                value_283 = _Cell(value_282)
                                                                                _stmt_stack[-1].append(value_283)
                                                                                value_284 = local_t2p_l431_a3c7a6ae7b_22.get()
                                                                                _stmt_stack[-1].append(value_284)
                                                                                value_285 = _Cell(value_284)
                                                                                _stmt_stack[-1].append(value_285)
                                                                                value_286 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSpreadInto_288579____b1ff4e4db0(state, value_283, value_285)
                                                                            with _roots.heap.statement_context:
                                                                                value_287 = _roots.keep(local_t2p_l451_be64301109_280)
                                                                                value_288 = _Cell(value_287)
                                                                                _stmt_stack[-1].append(value_288)
                                                                                value_289 = local_t2p_l435_db9aa165d2_55.get()
                                                                                _stmt_stack[-1].append(value_289)
                                                                                value_290 = _Cell(value_289)
                                                                                _stmt_stack[-1].append(value_290)
                                                                                value_291 = _Cell("path")
                                                                                _stmt_stack[-1].append(value_291)
                                                                                value_292 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_290, value_291)
                                                                                _stmt_stack[-1].append(value_292)
                                                                                value_293 = _Cell(value_292)
                                                                                _stmt_stack[-1].append(value_293)
                                                                                value_294 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSpreadInto_288579____b1ff4e4db0(state, value_288, value_293)
                                                                            value_295 = _roots.keep(local_t2p_l451_be64301109_280)
                                                                            value_296 = value_295
                                                                        value_297 = _Cell(value_296)
                                                                        _stmt_stack[-1].append(value_297)
                                                                        value_298 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_297)
                                                                        _stmt_stack[-1].append(value_298)
                                                                        value_299 = _Cell(value_298)
                                                                        _stmt_stack[-1].append(value_299)
                                                                        value_300 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_279, value_299)
                                                                    with _roots.heap.statement_context:
                                                                        value_301 = local_t2p_l448_5962b1b3fa_268
                                                                        value_302 = _Cell(value_301)
                                                                        _stmt_stack[-1].append(value_302)
                                                                        value_303 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_302)
                                                                        _stmt_stack[-1].append(value_303)
                                                                        value_304 = _Cell(value_303)
                                                                        _stmt_stack[-1].append(value_304)
                                                                        value_305 = _Cell("length")
                                                                        _stmt_stack[-1].append(value_305)
                                                                        value_306 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_304, value_305)
                                                                        _stmt_stack[-1].append(value_306)
                                                                        value_307 = _Cell(value_306)
                                                                        _stmt_stack[-1].append(value_307)
                                                                        value_308 = 0.0
                                                                        value_309 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_308,))
                                                                        _stmt_stack[-1].append(value_309)
                                                                        value_310 = _Cell(value_309)
                                                                        _stmt_stack[-1].append(value_310)
                                                                        value_311 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_307, value_310)
                                                                        value_312 = value_311
                                                                        value_313 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_312,))
                                                                        _stmt_stack[-1].append(value_313)
                                                                        value_314 = _Cell(value_313)
                                                                        _stmt_stack[-1].append(value_314)
                                                                        value_315 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_314)
                                                                        if value_315:
                                                                            with _roots.heap.statement_context:
                                                                                with _roots.heap.scope_context:
                                                                                    with _roots.heap.statement_context:
                                                                                        value_316 = local_t2p_l422_e0d8907585_1.get()
                                                                                        _stmt_stack[-1].append(value_316)
                                                                                        value_317 = _Cell(value_316)
                                                                                        _stmt_stack[-1].append(value_317)
                                                                                        value_318 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_317)
                                                                                        _stmt_stack[-1].append(value_318)
                                                                                        value_319 = _Cell(value_318)
                                                                                        _stmt_stack[-1].append(value_319)
                                                                                        value_320 = _Cell("errors")
                                                                                        _stmt_stack[-1].append(value_320)
                                                                                        value_321 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_319, value_320)
                                                                                        _stmt_stack[-1].append(value_321)
                                                                                        local_t2p_l452_bb5b1c697e_321 = value_321
                                                                                        _roots.scopes[-1].append(local_t2p_l452_bb5b1c697e_321)
                                                                                    with _roots.heap.statement_context:
                                                                                        value_323 = local_t2p_l452_bb5b1c697e_321
                                                                                        value_324 = _Cell(value_323)
                                                                                        _stmt_stack[-1].append(value_324)
                                                                                        value_325 = "push"
                                                                                        value_326 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_325,))
                                                                                        _stmt_stack[-1].append(value_326)
                                                                                        value_327 = _Cell(value_326)
                                                                                        _stmt_stack[-1].append(value_327)
                                                                                        value_328 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_324, value_327)
                                                                                        _stmt_stack[-1].append(value_328)
                                                                                        local_t2p_l453_89415d9cf4_328 = value_328
                                                                                        _roots.scopes[-1].append(local_t2p_l453_89415d9cf4_328)
                                                                                    with _roots.heap.statement_context:
                                                                                        value_330 = local_t2p_l452_bb5b1c697e_321
                                                                                        value_331 = _Cell(value_330)
                                                                                        _stmt_stack[-1].append(value_331)
                                                                                        value_332 = local_t2p_l453_89415d9cf4_328
                                                                                        value_333 = _Cell(value_332)
                                                                                        _stmt_stack[-1].append(value_333)
                                                                                        value_334 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_331, value_333)
                                                                                        _stmt_stack[-1].append(value_334)
                                                                                        local_t2p_l454_5c168e2a85_334 = value_334
                                                                                        _roots.scopes[-1].append(local_t2p_l454_5c168e2a85_334)
                                                                                    value_336 = local_t2p_l454_5c168e2a85_334
                                                                                    value_337 = _Cell(value_336)
                                                                                    _stmt_stack[-1].append(value_337)
                                                                                    value_338 = local_t2p_l452_bb5b1c697e_321
                                                                                    value_339 = _Cell(value_338)
                                                                                    _stmt_stack[-1].append(value_339)
                                                                                    value_340 = local_t2p_l453_89415d9cf4_328
                                                                                    value_341 = _Cell(value_340)
                                                                                    _stmt_stack[-1].append(value_341)
                                                                                    with _roots.heap.scope_context:
                                                                                        with _roots.heap.statement_context:
                                                                                            value_342 = local_t2p_l421_8683cd7679_0.get()
                                                                                            _stmt_stack[-1].append(value_342)
                                                                                            value_343 = _Cell(value_342)
                                                                                            _stmt_stack[-1].append(value_343)
                                                                                            value_344 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                                                            _stmt_stack[-1].append(value_344)
                                                                                            value_345 = _Cell(value_344)
                                                                                            _stmt_stack[-1].append(value_345)
                                                                                            def value_346():
                                                                                                nonlocal local_t2p_l434_82ee72bd7a_43, local_t2p_l436_f9299e6a57_56
                                                                                                with _roots.heap.scope_context:
                                                                                                    try:
                                                                                                        value_347 = local_t2p_l435_db9aa165d2_55.get()
                                                                                                        value_348 = _Cell(value_347)
                                                                                                        value_349 = _Vector([value_348], 1)
                                                                                                        local_t2p_l455_0676711305_349 = _roots.bind(_Cell(value_349))
                                                                                                    finally:
                                                                                                        if _stmt_heap.tables:
                                                                                                            _stmt_heap.work += 1
                                                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                                _stmt_heap.collect()
                                                                                                    value_351 = _roots.keep(local_t2p_l455_0676711305_349)
                                                                                                    value_352 = value_351
                                                                                                return value_352
                                                                                            value_353 = _roots.keep(value_346())
                                                                                            value_354 = _Cell(value_353)
                                                                                            _stmt_stack[-1].append(value_354)
                                                                                            value_355 = _Cell("mapper")
                                                                                            _stmt_stack[-1].append(value_355)
                                                                                            value_356 = _Cell(True)
                                                                                            _stmt_stack[-1].append(value_356)
                                                                                            value_357 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_343, value_345, value_354, value_355, value_356)
                                                                                            _stmt_stack[-1].append(value_357)
                                                                                            value_358 = _Cell(value_357)
                                                                                            _stmt_stack[-1].append(value_358)
                                                                                            value_359 = _roots.keep(_Vector([value_358], 1))
                                                                                            local_t2p_l456_b9221b7e47_359 = _roots.bind(_Cell(value_359))
                                                                                        value_361 = _roots.keep(local_t2p_l456_b9221b7e47_359)
                                                                                        value_362 = value_361
                                                                                    value_363 = _Cell(value_362)
                                                                                    _stmt_stack[-1].append(value_363)
                                                                                    value_364 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_337, value_339, value_341, value_363)
                                                                                    _stmt_stack[-1].append(value_364)
                                                                                    value_365 = value_364
                                                                            with _roots.heap.statement_context:
                                                                                raise _Continue()
                                                                        else:
                                                                            pass
                                                                    with _roots.heap.statement_context:
                                                                        value_366 = local_t2p_l449_a4336b834a_272.get()
                                                                        _stmt_stack[-1].append(value_366)
                                                                        value_367 = _Cell(value_366)
                                                                        _stmt_stack[-1].append(value_367)
                                                                        value_368 = local_t2p_l422_e0d8907585_1.get()
                                                                        _stmt_stack[-1].append(value_368)
                                                                        value_369 = _Cell(value_368)
                                                                        _stmt_stack[-1].append(value_369)
                                                                        value_370 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_369)
                                                                        _stmt_stack[-1].append(value_370)
                                                                        value_371 = _Cell(value_370)
                                                                        _stmt_stack[-1].append(value_371)
                                                                        value_372 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_367, value_371)
                                                                    with _roots.heap.statement_context:
                                                                        value_373 = local_t2p_l450_ac16e4845a_276.get()
                                                                        _stmt_stack[-1].append(value_373)
                                                                        value_374 = _Cell(value_373)
                                                                        _stmt_stack[-1].append(value_374)
                                                                        value_375 = 0.0
                                                                        value_376 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_375,))
                                                                        _stmt_stack[-1].append(value_376)
                                                                        value_377 = _Cell(value_376)
                                                                        _stmt_stack[-1].append(value_377)
                                                                        value_378 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_374, value_377)
                                                                    with _roots.heap.statement_context:
                                                                        while True:
                                                                            with _roots.heap.statement_context:
                                                                                value_379 = local_t2p_l450_ac16e4845a_276.get()
                                                                                _stmt_stack[-1].append(value_379)
                                                                                value_380 = _Cell(value_379)
                                                                                _stmt_stack[-1].append(value_380)
                                                                                value_381 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_380)
                                                                                _stmt_stack[-1].append(value_381)
                                                                                value_382 = _Cell(value_381)
                                                                                _stmt_stack[-1].append(value_382)
                                                                                value_383 = local_t2p_l448_5962b1b3fa_268
                                                                                value_384 = _Cell(value_383)
                                                                                _stmt_stack[-1].append(value_384)
                                                                                value_385 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_384)
                                                                                _stmt_stack[-1].append(value_385)
                                                                                value_386 = _Cell(value_385)
                                                                                _stmt_stack[-1].append(value_386)
                                                                                value_387 = _Cell("length")
                                                                                _stmt_stack[-1].append(value_387)
                                                                                value_388 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_386, value_387)
                                                                                _stmt_stack[-1].append(value_388)
                                                                                value_389 = _Cell(value_388)
                                                                                _stmt_stack[-1].append(value_389)
                                                                                value_390 = _Cell("Lt")
                                                                                _stmt_stack[-1].append(value_390)
                                                                                value_391 = unit_232313f05355.fn_t2p_rt_core_ts_jsRelational_367694____976b4adf7a(state, value_382, value_389, value_390)
                                                                                value_392 = value_391
                                                                                value_393 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_392,))
                                                                                _stmt_stack[-1].append(value_393)
                                                                                value_394 = _Cell(value_393)
                                                                                _stmt_stack[-1].append(value_394)
                                                                                value_395 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_394)
                                                                                value_396 = value_395
                                                                            if not value_396:
                                                                                break
                                                                            try:
                                                                                with _roots.heap.scope_context:
                                                                                    with _roots.heap.statement_context:
                                                                                        value_397 = _Cell("el")
                                                                                        _stmt_stack[-1].append(value_397)
                                                                                        value_398 = _Cell(False)
                                                                                        _stmt_stack[-1].append(value_398)
                                                                                        value_399 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_397, value_398)
                                                                                        _stmt_stack[-1].append(value_399)
                                                                                        local_t2p_l457_5c93c63624_399 = _roots.bind(_Cell(value_399))
                                                                                    with _roots.heap.statement_context:
                                                                                        value_401 = _Cell("terminal")
                                                                                        _stmt_stack[-1].append(value_401)
                                                                                        value_402 = _Cell(False)
                                                                                        _stmt_stack[-1].append(value_402)
                                                                                        value_403 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_401, value_402)
                                                                                        _stmt_stack[-1].append(value_403)
                                                                                        local_t2p_l458_738c2d6f83_403 = value_403
                                                                                        _roots.scopes[-1].append(local_t2p_l458_738c2d6f83_403)
                                                                                    with _roots.heap.statement_context:
                                                                                        value_405 = local_t2p_l457_5c93c63624_399.get()
                                                                                        _stmt_stack[-1].append(value_405)
                                                                                        value_406 = _Cell(value_405)
                                                                                        _stmt_stack[-1].append(value_406)
                                                                                        value_407 = local_t2p_l448_5962b1b3fa_268
                                                                                        value_408 = _Cell(value_407)
                                                                                        _stmt_stack[-1].append(value_408)
                                                                                        value_409 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_408)
                                                                                        _stmt_stack[-1].append(value_409)
                                                                                        value_410 = _Cell(value_409)
                                                                                        _stmt_stack[-1].append(value_410)
                                                                                        value_411 = local_t2p_l450_ac16e4845a_276.get()
                                                                                        _stmt_stack[-1].append(value_411)
                                                                                        value_412 = _Cell(value_411)
                                                                                        _stmt_stack[-1].append(value_412)
                                                                                        value_413 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_412)
                                                                                        _stmt_stack[-1].append(value_413)
                                                                                        value_414 = _Cell(value_413)
                                                                                        _stmt_stack[-1].append(value_414)
                                                                                        value_415 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_410, value_414)
                                                                                        _stmt_stack[-1].append(value_415)
                                                                                        value_416 = _Cell(value_415)
                                                                                        _stmt_stack[-1].append(value_416)
                                                                                        value_417 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_406, value_416)
                                                                                    with _roots.heap.statement_context:
                                                                                        value_418 = local_t2p_l458_738c2d6f83_403
                                                                                        value_419 = _Cell(value_418)
                                                                                        _stmt_stack[-1].append(value_419)
                                                                                        value_420 = local_t2p_l450_ac16e4845a_276.get()
                                                                                        _stmt_stack[-1].append(value_420)
                                                                                        value_421 = _Cell(value_420)
                                                                                        _stmt_stack[-1].append(value_421)
                                                                                        value_422 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_421)
                                                                                        _stmt_stack[-1].append(value_422)
                                                                                        value_423 = _Cell(value_422)
                                                                                        _stmt_stack[-1].append(value_423)
                                                                                        value_424 = local_t2p_l448_5962b1b3fa_268
                                                                                        value_425 = _Cell(value_424)
                                                                                        _stmt_stack[-1].append(value_425)
                                                                                        value_426 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_425)
                                                                                        _stmt_stack[-1].append(value_426)
                                                                                        value_427 = _Cell(value_426)
                                                                                        _stmt_stack[-1].append(value_427)
                                                                                        value_428 = _Cell("length")
                                                                                        _stmt_stack[-1].append(value_428)
                                                                                        value_429 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_427, value_428)
                                                                                        _stmt_stack[-1].append(value_429)
                                                                                        value_430 = _Cell(value_429)
                                                                                        _stmt_stack[-1].append(value_430)
                                                                                        value_431 = 1.0
                                                                                        value_432 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_431,))
                                                                                        _stmt_stack[-1].append(value_432)
                                                                                        value_433 = _Cell(value_432)
                                                                                        _stmt_stack[-1].append(value_433)
                                                                                        value_434 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSubtract_366606____685250664f(state, value_430, value_433)
                                                                                        _stmt_stack[-1].append(value_434)
                                                                                        value_435 = _Cell(value_434)
                                                                                        _stmt_stack[-1].append(value_435)
                                                                                        value_436 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_423, value_435)
                                                                                        value_437 = value_436
                                                                                        value_438 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_437,))
                                                                                        _stmt_stack[-1].append(value_438)
                                                                                        value_439 = _Cell(value_438)
                                                                                        _stmt_stack[-1].append(value_439)
                                                                                        value_440 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_419, value_439)
                                                                                    with _roots.heap.statement_context:
                                                                                        value_441 = local_t2p_l457_5c93c63624_399.get()
                                                                                        _stmt_stack[-1].append(value_441)
                                                                                        value_442 = _Cell(value_441)
                                                                                        _stmt_stack[-1].append(value_442)
                                                                                        value_443 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_442)
                                                                                        _stmt_stack[-1].append(value_443)
                                                                                        value_444 = _Cell(value_443)
                                                                                        _stmt_stack[-1].append(value_444)
                                                                                        value_445 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsTypeof_132606____0bac68399c(state, value_444)
                                                                                        value_446 = value_445
                                                                                        value_447 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_446,))
                                                                                        _stmt_stack[-1].append(value_447)
                                                                                        value_448 = _Cell(value_447)
                                                                                        _stmt_stack[-1].append(value_448)
                                                                                        value_449 = "string"
                                                                                        value_450 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_449,))
                                                                                        _stmt_stack[-1].append(value_450)
                                                                                        value_451 = _Cell(value_450)
                                                                                        _stmt_stack[-1].append(value_451)
                                                                                        value_452 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_448, value_451)
                                                                                        value_453 = value_452
                                                                                        value_454 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_453,))
                                                                                        _stmt_stack[-1].append(value_454)
                                                                                        value_455 = _Cell(value_454)
                                                                                        _stmt_stack[-1].append(value_455)
                                                                                        value_456 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_455)
                                                                                        if value_456:
                                                                                            def value_457():
                                                                                                nonlocal local_t2p_l434_82ee72bd7a_43, local_t2p_l436_f9299e6a57_56
                                                                                                with _roots.heap.statement_context:
                                                                                                    with _roots.heap.scope_context:
                                                                                                        with _roots.heap.statement_context:
                                                                                                            value_458 = local_t2p_l449_a4336b834a_272.get()
                                                                                                            _stmt_stack[-1].append(value_458)
                                                                                                            value_459 = _Cell(value_458)
                                                                                                            _stmt_stack[-1].append(value_459)
                                                                                                            value_460 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_459)
                                                                                                            _stmt_stack[-1].append(value_460)
                                                                                                            value_461 = _Cell(value_460)
                                                                                                            _stmt_stack[-1].append(value_461)
                                                                                                            value_462 = _Cell("properties")
                                                                                                            _stmt_stack[-1].append(value_462)
                                                                                                            value_463 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_461, value_462)
                                                                                                            _stmt_stack[-1].append(value_463)
                                                                                                            local_t2p_l459_f025a8fe43_463 = value_463
                                                                                                            _roots.scopes[-1].append(local_t2p_l459_f025a8fe43_463)
                                                                                                        value_465 = local_t2p_l459_f025a8fe43_463
                                                                                                        value_466 = value_465.tag
                                                                                                        value_467 = value_466 == 0
                                                                                                        value_468 = value_467
                                                                                                        if not value_467:
                                                                                                            value_469 = local_t2p_l459_f025a8fe43_463
                                                                                                            value_470 = value_469.tag
                                                                                                            value_471 = value_470 == 1
                                                                                                            value_468 = value_471
                                                                                                        if value_468:
                                                                                                            with _roots.heap.scope_context:
                                                                                                                with _roots.heap.statement_context:
                                                                                                                    value_473 = local_t2p_l449_a4336b834a_272.get()
                                                                                                                    _stmt_stack[-1].append(value_473)
                                                                                                                    value_474 = _Cell(value_473)
                                                                                                                    _stmt_stack[-1].append(value_474)
                                                                                                                    value_475 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_474)
                                                                                                                    _stmt_stack[-1].append(value_475)
                                                                                                                    local_t2p_l460_9b507ad7c4_475 = value_475
                                                                                                                    _roots.scopes[-1].append(local_t2p_l460_9b507ad7c4_475)
                                                                                                                try:
                                                                                                                    value_477 = "properties"
                                                                                                                    value_478 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_477,))
                                                                                                                    local_t2p_l461_2459c399db_478 = value_478
                                                                                                                    _roots.scopes[-1].append(local_t2p_l461_2459c399db_478)
                                                                                                                finally:
                                                                                                                    if _stmt_heap.tables:
                                                                                                                        _stmt_heap.work += 1
                                                                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                                            _stmt_heap.collect()
                                                                                                                with _roots.heap.scope_context:
                                                                                                                    with _roots.heap.statement_context:
                                                                                                                        with _roots.heap.scope_context:
                                                                                                                            with _roots.heap.statement_context:
                                                                                                                                value_480 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                                                                                                                _stmt_stack[-1].append(value_480)
                                                                                                                                local_t2p_l462_8dbc4a143e_480 = value_480
                                                                                                                                _roots.scopes[-1].append(local_t2p_l462_8dbc4a143e_480)
                                                                                                                            value_482 = local_t2p_l462_8dbc4a143e_480
                                                                                                                            value_483 = value_482
                                                                                                                        local_t2p_l463_04970c883d_483 = value_483
                                                                                                                        _roots.scopes[-1].append(local_t2p_l463_04970c883d_483)
                                                                                                                    with _roots.heap.statement_context:
                                                                                                                        value_485 = local_t2p_l460_9b507ad7c4_475
                                                                                                                        value_486 = _Cell(value_485)
                                                                                                                        _stmt_stack[-1].append(value_486)
                                                                                                                        value_487 = local_t2p_l461_2459c399db_478
                                                                                                                        value_488 = _Cell(value_487)
                                                                                                                        _stmt_stack[-1].append(value_488)
                                                                                                                        value_489 = local_t2p_l463_04970c883d_483
                                                                                                                        value_490 = _Cell(value_489)
                                                                                                                        _stmt_stack[-1].append(value_490)
                                                                                                                        value_491 = _Cell(True)
                                                                                                                        _stmt_stack[-1].append(value_491)
                                                                                                                        value_492 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_486, value_488, value_490, value_491)
                                                                                                                    value_493 = local_t2p_l463_04970c883d_483
                                                                                                                    value_494 = value_493
                                                                                                                value_495 = _roots.keep(value_494)
                                                                                                            value_472 = value_495
                                                                                                        else:
                                                                                                            value_496 = local_t2p_l459_f025a8fe43_463
                                                                                                            value_472 = value_496
                                                                                                        value_497 = _roots.keep(value_472)
                                                                                                with _roots.heap.statement_context:
                                                                                                    with _roots.heap.scope_context:
                                                                                                        with _roots.heap.statement_context:
                                                                                                            value_498 = _Cell("Object")
                                                                                                            _stmt_stack[-1].append(value_498)
                                                                                                            value_499 = _Cell(True)
                                                                                                            _stmt_stack[-1].append(value_499)
                                                                                                            value_500 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_498, value_499)
                                                                                                            _stmt_stack[-1].append(value_500)
                                                                                                            value_501 = _Cell(value_500)
                                                                                                            _stmt_stack[-1].append(value_501)
                                                                                                            value_502 = _Cell("prototype")
                                                                                                            _stmt_stack[-1].append(value_502)
                                                                                                            value_503 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_501, value_502)
                                                                                                            _stmt_stack[-1].append(value_503)
                                                                                                            value_504 = _Cell(value_503)
                                                                                                            _stmt_stack[-1].append(value_504)
                                                                                                            value_505 = _Cell("hasOwnProperty")
                                                                                                            _stmt_stack[-1].append(value_505)
                                                                                                            value_506 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_504, value_505)
                                                                                                            _stmt_stack[-1].append(value_506)
                                                                                                            local_t2p_l464_06b95a23fa_506 = value_506
                                                                                                            _roots.scopes[-1].append(local_t2p_l464_06b95a23fa_506)
                                                                                                        with _roots.heap.statement_context:
                                                                                                            value_508 = local_t2p_l464_06b95a23fa_506
                                                                                                            value_509 = _Cell(value_508)
                                                                                                            _stmt_stack[-1].append(value_509)
                                                                                                            value_510 = "call"
                                                                                                            value_511 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_510,))
                                                                                                            _stmt_stack[-1].append(value_511)
                                                                                                            value_512 = _Cell(value_511)
                                                                                                            _stmt_stack[-1].append(value_512)
                                                                                                            value_513 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_509, value_512)
                                                                                                            _stmt_stack[-1].append(value_513)
                                                                                                            local_t2p_l465_674f3ec0aa_513 = value_513
                                                                                                            _roots.scopes[-1].append(local_t2p_l465_674f3ec0aa_513)
                                                                                                        with _roots.heap.statement_context:
                                                                                                            value_515 = local_t2p_l464_06b95a23fa_506
                                                                                                            value_516 = _Cell(value_515)
                                                                                                            _stmt_stack[-1].append(value_516)
                                                                                                            value_517 = local_t2p_l465_674f3ec0aa_513
                                                                                                            value_518 = _Cell(value_517)
                                                                                                            _stmt_stack[-1].append(value_518)
                                                                                                            value_519 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_516, value_518)
                                                                                                            _stmt_stack[-1].append(value_519)
                                                                                                            local_t2p_l466_b2a921a891_519 = value_519
                                                                                                            _roots.scopes[-1].append(local_t2p_l466_b2a921a891_519)
                                                                                                        value_521 = local_t2p_l466_b2a921a891_519
                                                                                                        value_522 = _Cell(value_521)
                                                                                                        _stmt_stack[-1].append(value_522)
                                                                                                        value_523 = local_t2p_l464_06b95a23fa_506
                                                                                                        value_524 = _Cell(value_523)
                                                                                                        _stmt_stack[-1].append(value_524)
                                                                                                        value_525 = local_t2p_l465_674f3ec0aa_513
                                                                                                        value_526 = _Cell(value_525)
                                                                                                        _stmt_stack[-1].append(value_526)
                                                                                                        with _roots.heap.scope_context:
                                                                                                            with _roots.heap.statement_context:
                                                                                                                value_527 = local_t2p_l449_a4336b834a_272.get()
                                                                                                                _stmt_stack[-1].append(value_527)
                                                                                                                value_528 = _Cell(value_527)
                                                                                                                _stmt_stack[-1].append(value_528)
                                                                                                                value_529 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_528)
                                                                                                                _stmt_stack[-1].append(value_529)
                                                                                                                value_530 = _Cell(value_529)
                                                                                                                _stmt_stack[-1].append(value_530)
                                                                                                                value_531 = _Cell("properties")
                                                                                                                _stmt_stack[-1].append(value_531)
                                                                                                                value_532 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_530, value_531)
                                                                                                                _stmt_stack[-1].append(value_532)
                                                                                                                value_533 = _Cell(value_532)
                                                                                                                _stmt_stack[-1].append(value_533)
                                                                                                                value_534 = local_t2p_l457_5c93c63624_399.get()
                                                                                                                _stmt_stack[-1].append(value_534)
                                                                                                                value_535 = _Cell(value_534)
                                                                                                                _stmt_stack[-1].append(value_535)
                                                                                                                value_536 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_535)
                                                                                                                _stmt_stack[-1].append(value_536)
                                                                                                                value_537 = _Cell(value_536)
                                                                                                                _stmt_stack[-1].append(value_537)
                                                                                                                value_538 = _roots.keep(_Vector([value_533, value_537], 2))
                                                                                                                local_t2p_l467_77efe3b9a4_538 = _roots.bind(_Cell(value_538))
                                                                                                            value_540 = _roots.keep(local_t2p_l467_77efe3b9a4_538)
                                                                                                            value_541 = value_540
                                                                                                        value_542 = _Cell(value_541)
                                                                                                        _stmt_stack[-1].append(value_542)
                                                                                                        value_543 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_522, value_524, value_526, value_542)
                                                                                                        _stmt_stack[-1].append(value_543)
                                                                                                        value_544 = value_543
                                                                                                    value_545 = _Cell(value_544)
                                                                                                    _stmt_stack[-1].append(value_545)
                                                                                                    value_546 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_545)
                                                                                                    value_547 = not (value_546)
                                                                                                    value_548 = value_547
                                                                                                    value_549 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_548,))
                                                                                                    _stmt_stack[-1].append(value_549)
                                                                                                    value_550 = _Cell(value_549)
                                                                                                    _stmt_stack[-1].append(value_550)
                                                                                                    value_551 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_550)
                                                                                                    if value_551:
                                                                                                        with _roots.heap.statement_context:
                                                                                                            with _roots.heap.scope_context:
                                                                                                                with _roots.heap.statement_context:
                                                                                                                    value_552 = _Cell("Object")
                                                                                                                    _stmt_stack[-1].append(value_552)
                                                                                                                    value_553 = _Cell(True)
                                                                                                                    _stmt_stack[-1].append(value_553)
                                                                                                                    value_554 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_552, value_553)
                                                                                                                    _stmt_stack[-1].append(value_554)
                                                                                                                    local_t2p_l468_2160f67ed6_554 = value_554
                                                                                                                    _roots.scopes[-1].append(local_t2p_l468_2160f67ed6_554)
                                                                                                                with _roots.heap.statement_context:
                                                                                                                    value_556 = local_t2p_l468_2160f67ed6_554
                                                                                                                    value_557 = _Cell(value_556)
                                                                                                                    _stmt_stack[-1].append(value_557)
                                                                                                                    value_558 = "defineProperty"
                                                                                                                    value_559 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_558,))
                                                                                                                    _stmt_stack[-1].append(value_559)
                                                                                                                    value_560 = _Cell(value_559)
                                                                                                                    _stmt_stack[-1].append(value_560)
                                                                                                                    value_561 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_557, value_560)
                                                                                                                    _stmt_stack[-1].append(value_561)
                                                                                                                    local_t2p_l469_aa49a37ac2_561 = value_561
                                                                                                                    _roots.scopes[-1].append(local_t2p_l469_aa49a37ac2_561)
                                                                                                                with _roots.heap.statement_context:
                                                                                                                    value_563 = local_t2p_l468_2160f67ed6_554
                                                                                                                    value_564 = _Cell(value_563)
                                                                                                                    _stmt_stack[-1].append(value_564)
                                                                                                                    value_565 = local_t2p_l469_aa49a37ac2_561
                                                                                                                    value_566 = _Cell(value_565)
                                                                                                                    _stmt_stack[-1].append(value_566)
                                                                                                                    value_567 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_564, value_566)
                                                                                                                    _stmt_stack[-1].append(value_567)
                                                                                                                    local_t2p_l470_0dc2b312c2_567 = value_567
                                                                                                                    _roots.scopes[-1].append(local_t2p_l470_0dc2b312c2_567)
                                                                                                                value_569 = local_t2p_l470_0dc2b312c2_567
                                                                                                                value_570 = _Cell(value_569)
                                                                                                                _stmt_stack[-1].append(value_570)
                                                                                                                value_571 = local_t2p_l468_2160f67ed6_554
                                                                                                                value_572 = _Cell(value_571)
                                                                                                                _stmt_stack[-1].append(value_572)
                                                                                                                value_573 = local_t2p_l469_aa49a37ac2_561
                                                                                                                value_574 = _Cell(value_573)
                                                                                                                _stmt_stack[-1].append(value_574)
                                                                                                                with _roots.heap.scope_context:
                                                                                                                    with _roots.heap.statement_context:
                                                                                                                        value_575 = local_t2p_l449_a4336b834a_272.get()
                                                                                                                        _stmt_stack[-1].append(value_575)
                                                                                                                        value_576 = _Cell(value_575)
                                                                                                                        _stmt_stack[-1].append(value_576)
                                                                                                                        value_577 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_576)
                                                                                                                        _stmt_stack[-1].append(value_577)
                                                                                                                        value_578 = _Cell(value_577)
                                                                                                                        _stmt_stack[-1].append(value_578)
                                                                                                                        value_579 = _Cell("properties")
                                                                                                                        _stmt_stack[-1].append(value_579)
                                                                                                                        value_580 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_578, value_579)
                                                                                                                        _stmt_stack[-1].append(value_580)
                                                                                                                        value_581 = _Cell(value_580)
                                                                                                                        _stmt_stack[-1].append(value_581)
                                                                                                                        value_582 = local_t2p_l457_5c93c63624_399.get()
                                                                                                                        _stmt_stack[-1].append(value_582)
                                                                                                                        value_583 = _Cell(value_582)
                                                                                                                        _stmt_stack[-1].append(value_583)
                                                                                                                        value_584 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_583)
                                                                                                                        _stmt_stack[-1].append(value_584)
                                                                                                                        value_585 = _Cell(value_584)
                                                                                                                        _stmt_stack[-1].append(value_585)
                                                                                                                        with _roots.heap.scope_context:
                                                                                                                            with _roots.heap.statement_context:
                                                                                                                                value_586 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                                                                                                                _stmt_stack[-1].append(value_586)
                                                                                                                                local_t2p_l471_c83676c4ec_586 = value_586
                                                                                                                                _roots.scopes[-1].append(local_t2p_l471_c83676c4ec_586)
                                                                                                                            with _roots.heap.statement_context:
                                                                                                                                value_588 = local_t2p_l471_c83676c4ec_586
                                                                                                                                value_589 = _Cell(value_588)
                                                                                                                                _stmt_stack[-1].append(value_589)
                                                                                                                                value_590 = _Cell("value")
                                                                                                                                _stmt_stack[-1].append(value_590)
                                                                                                                                with _roots.heap.scope_context:
                                                                                                                                    with _roots.heap.statement_context:
                                                                                                                                        value_591 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                                                                                                                        _stmt_stack[-1].append(value_591)
                                                                                                                                        local_t2p_l472_0e053d156a_591 = value_591
                                                                                                                                        _roots.scopes[-1].append(local_t2p_l472_0e053d156a_591)
                                                                                                                                    with _roots.heap.statement_context:
                                                                                                                                        value_593 = local_t2p_l472_0e053d156a_591
                                                                                                                                        value_594 = _Cell(value_593)
                                                                                                                                        _stmt_stack[-1].append(value_594)
                                                                                                                                        value_595 = _Cell("errors")
                                                                                                                                        _stmt_stack[-1].append(value_595)
                                                                                                                                        def value_596():
                                                                                                                                            nonlocal local_t2p_l434_82ee72bd7a_43, local_t2p_l436_f9299e6a57_56
                                                                                                                                            with _roots.heap.scope_context:
                                                                                                                                                try:
                                                                                                                                                    value_597 = _Vector([], 0)
                                                                                                                                                    local_t2p_l473_c953517ffb_597 = _roots.bind(_Cell(value_597))
                                                                                                                                                finally:
                                                                                                                                                    if _stmt_heap.tables:
                                                                                                                                                        _stmt_heap.work += 1
                                                                                                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                                                                            _stmt_heap.collect()
                                                                                                                                                value_599 = _roots.keep(local_t2p_l473_c953517ffb_597)
                                                                                                                                                value_600 = value_599
                                                                                                                                            return value_600
                                                                                                                                        value_601 = _roots.keep(value_596())
                                                                                                                                        value_602 = _Cell(value_601)
                                                                                                                                        _stmt_stack[-1].append(value_602)
                                                                                                                                        value_603 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_602)
                                                                                                                                        _stmt_stack[-1].append(value_603)
                                                                                                                                        value_604 = _Cell(value_603)
                                                                                                                                        _stmt_stack[-1].append(value_604)
                                                                                                                                        value_605 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_594, value_595, value_604)
                                                                                                                                    value_606 = local_t2p_l472_0e053d156a_591
                                                                                                                                    value_607 = value_606
                                                                                                                                value_608 = _Cell(value_607)
                                                                                                                                _stmt_stack[-1].append(value_608)
                                                                                                                                value_609 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_589, value_590, value_608)
                                                                                                                            with _roots.heap.statement_context:
                                                                                                                                value_610 = local_t2p_l471_c83676c4ec_586
                                                                                                                                value_611 = _Cell(value_610)
                                                                                                                                _stmt_stack[-1].append(value_611)
                                                                                                                                value_612 = _Cell("enumerable")
                                                                                                                                _stmt_stack[-1].append(value_612)
                                                                                                                                value_613 = True
                                                                                                                                value_614 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_613,))
                                                                                                                                _stmt_stack[-1].append(value_614)
                                                                                                                                value_615 = _Cell(value_614)
                                                                                                                                _stmt_stack[-1].append(value_615)
                                                                                                                                value_616 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_611, value_612, value_615)
                                                                                                                            with _roots.heap.statement_context:
                                                                                                                                value_617 = local_t2p_l471_c83676c4ec_586
                                                                                                                                value_618 = _Cell(value_617)
                                                                                                                                _stmt_stack[-1].append(value_618)
                                                                                                                                value_619 = _Cell("writable")
                                                                                                                                _stmt_stack[-1].append(value_619)
                                                                                                                                value_620 = True
                                                                                                                                value_621 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_620,))
                                                                                                                                _stmt_stack[-1].append(value_621)
                                                                                                                                value_622 = _Cell(value_621)
                                                                                                                                _stmt_stack[-1].append(value_622)
                                                                                                                                value_623 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_618, value_619, value_622)
                                                                                                                            with _roots.heap.statement_context:
                                                                                                                                value_624 = local_t2p_l471_c83676c4ec_586
                                                                                                                                value_625 = _Cell(value_624)
                                                                                                                                _stmt_stack[-1].append(value_625)
                                                                                                                                value_626 = _Cell("configurable")
                                                                                                                                _stmt_stack[-1].append(value_626)
                                                                                                                                value_627 = True
                                                                                                                                value_628 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_627,))
                                                                                                                                _stmt_stack[-1].append(value_628)
                                                                                                                                value_629 = _Cell(value_628)
                                                                                                                                _stmt_stack[-1].append(value_629)
                                                                                                                                value_630 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_625, value_626, value_629)
                                                                                                                            value_631 = local_t2p_l471_c83676c4ec_586
                                                                                                                            value_632 = value_631
                                                                                                                        value_633 = _Cell(value_632)
                                                                                                                        _stmt_stack[-1].append(value_633)
                                                                                                                        value_634 = _roots.keep(_Vector([value_581, value_585, value_633], 3))
                                                                                                                        local_t2p_l474_1c07885d0b_634 = _roots.bind(_Cell(value_634))
                                                                                                                    value_636 = _roots.keep(local_t2p_l474_1c07885d0b_634)
                                                                                                                    value_637 = value_636
                                                                                                                value_638 = _Cell(value_637)
                                                                                                                _stmt_stack[-1].append(value_638)
                                                                                                                value_639 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_570, value_572, value_574, value_638)
                                                                                                                _stmt_stack[-1].append(value_639)
                                                                                                                value_640 = value_639
                                                                                                    else:
                                                                                                        pass
                                                                                                with _roots.heap.statement_context:
                                                                                                    with _roots.heap.scope_context:
                                                                                                        with _roots.heap.scope_context:
                                                                                                            with _roots.heap.statement_context:
                                                                                                                value_641 = local_t2p_l449_a4336b834a_272.get()
                                                                                                                _stmt_stack[-1].append(value_641)
                                                                                                                value_642 = _Cell(value_641)
                                                                                                                _stmt_stack[-1].append(value_642)
                                                                                                                value_643 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_642)
                                                                                                                _stmt_stack[-1].append(value_643)
                                                                                                                value_644 = _Cell(value_643)
                                                                                                                _stmt_stack[-1].append(value_644)
                                                                                                                value_645 = _Cell("properties")
                                                                                                                _stmt_stack[-1].append(value_645)
                                                                                                                value_646 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_644, value_645)
                                                                                                                _stmt_stack[-1].append(value_646)
                                                                                                                value_647 = _Cell(value_646)
                                                                                                                _stmt_stack[-1].append(value_647)
                                                                                                                value_648 = local_t2p_l457_5c93c63624_399.get()
                                                                                                                _stmt_stack[-1].append(value_648)
                                                                                                                value_649 = _Cell(value_648)
                                                                                                                _stmt_stack[-1].append(value_649)
                                                                                                                value_650 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_649)
                                                                                                                _stmt_stack[-1].append(value_650)
                                                                                                                value_651 = _Cell(value_650)
                                                                                                                _stmt_stack[-1].append(value_651)
                                                                                                                value_652 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_647, value_651)
                                                                                                                _stmt_stack[-1].append(value_652)
                                                                                                                local_t2p_l475_7e914a0058_652 = value_652
                                                                                                                _roots.scopes[-1].append(local_t2p_l475_7e914a0058_652)
                                                                                                            with _roots.heap.statement_context:
                                                                                                                value_654 = local_t2p_l449_a4336b834a_272.get()
                                                                                                                _stmt_stack[-1].append(value_654)
                                                                                                                value_655 = _Cell(value_654)
                                                                                                                _stmt_stack[-1].append(value_655)
                                                                                                                value_656 = local_t2p_l475_7e914a0058_652
                                                                                                                value_657 = _Cell(value_656)
                                                                                                                _stmt_stack[-1].append(value_657)
                                                                                                                value_658 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_655, value_657)
                                                                                                            value_659 = local_t2p_l475_7e914a0058_652
                                                                                                            value_660 = value_659
                                                                                                        value_661 = _roots.keep(value_660)
                                                                                            value_457()
                                                                                        else:
                                                                                            def value_662():
                                                                                                nonlocal local_t2p_l434_82ee72bd7a_43, local_t2p_l436_f9299e6a57_56
                                                                                                with _roots.heap.statement_context:
                                                                                                    with _roots.heap.scope_context:
                                                                                                        with _roots.heap.statement_context:
                                                                                                            value_663 = local_t2p_l449_a4336b834a_272.get()
                                                                                                            _stmt_stack[-1].append(value_663)
                                                                                                            value_664 = _Cell(value_663)
                                                                                                            _stmt_stack[-1].append(value_664)
                                                                                                            value_665 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_664)
                                                                                                            _stmt_stack[-1].append(value_665)
                                                                                                            value_666 = _Cell(value_665)
                                                                                                            _stmt_stack[-1].append(value_666)
                                                                                                            value_667 = _Cell("items")
                                                                                                            _stmt_stack[-1].append(value_667)
                                                                                                            value_668 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_666, value_667)
                                                                                                            _stmt_stack[-1].append(value_668)
                                                                                                            local_t2p_l476_ffeb3cef7b_668 = value_668
                                                                                                            _roots.scopes[-1].append(local_t2p_l476_ffeb3cef7b_668)
                                                                                                        value_670 = local_t2p_l476_ffeb3cef7b_668
                                                                                                        value_671 = value_670.tag
                                                                                                        value_672 = value_671 == 0
                                                                                                        value_673 = value_672
                                                                                                        if not value_672:
                                                                                                            value_674 = local_t2p_l476_ffeb3cef7b_668
                                                                                                            value_675 = value_674.tag
                                                                                                            value_676 = value_675 == 1
                                                                                                            value_673 = value_676
                                                                                                        if value_673:
                                                                                                            with _roots.heap.scope_context:
                                                                                                                with _roots.heap.statement_context:
                                                                                                                    value_678 = local_t2p_l449_a4336b834a_272.get()
                                                                                                                    _stmt_stack[-1].append(value_678)
                                                                                                                    value_679 = _Cell(value_678)
                                                                                                                    _stmt_stack[-1].append(value_679)
                                                                                                                    value_680 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_679)
                                                                                                                    _stmt_stack[-1].append(value_680)
                                                                                                                    local_t2p_l477_c38470c0d3_680 = value_680
                                                                                                                    _roots.scopes[-1].append(local_t2p_l477_c38470c0d3_680)
                                                                                                                try:
                                                                                                                    value_682 = "items"
                                                                                                                    value_683 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_682,))
                                                                                                                    local_t2p_l478_ae37251f97_683 = value_683
                                                                                                                    _roots.scopes[-1].append(local_t2p_l478_ae37251f97_683)
                                                                                                                finally:
                                                                                                                    if _stmt_heap.tables:
                                                                                                                        _stmt_heap.work += 1
                                                                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                                            _stmt_heap.collect()
                                                                                                                with _roots.heap.scope_context:
                                                                                                                    with _roots.heap.statement_context:
                                                                                                                        with _roots.heap.scope_context:
                                                                                                                            try:
                                                                                                                                value_685 = _Vector([], 0)
                                                                                                                                local_t2p_l479_05409d6a8c_685 = _roots.bind(_Cell(value_685))
                                                                                                                            finally:
                                                                                                                                if _stmt_heap.tables:
                                                                                                                                    _stmt_heap.work += 1
                                                                                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                                                        _stmt_heap.collect()
                                                                                                                            value_687 = _roots.keep(local_t2p_l479_05409d6a8c_685)
                                                                                                                            value_688 = value_687
                                                                                                                        value_689 = _Cell(value_688)
                                                                                                                        _stmt_stack[-1].append(value_689)
                                                                                                                        value_690 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_689)
                                                                                                                        _stmt_stack[-1].append(value_690)
                                                                                                                        local_t2p_l480_3616a0eccc_690 = value_690
                                                                                                                        _roots.scopes[-1].append(local_t2p_l480_3616a0eccc_690)
                                                                                                                    with _roots.heap.statement_context:
                                                                                                                        value_692 = local_t2p_l477_c38470c0d3_680
                                                                                                                        value_693 = _Cell(value_692)
                                                                                                                        _stmt_stack[-1].append(value_693)
                                                                                                                        value_694 = local_t2p_l478_ae37251f97_683
                                                                                                                        value_695 = _Cell(value_694)
                                                                                                                        _stmt_stack[-1].append(value_695)
                                                                                                                        value_696 = local_t2p_l480_3616a0eccc_690
                                                                                                                        value_697 = _Cell(value_696)
                                                                                                                        _stmt_stack[-1].append(value_697)
                                                                                                                        value_698 = _Cell(True)
                                                                                                                        _stmt_stack[-1].append(value_698)
                                                                                                                        value_699 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_693, value_695, value_697, value_698)
                                                                                                                    value_700 = local_t2p_l480_3616a0eccc_690
                                                                                                                    value_701 = value_700
                                                                                                                value_702 = _roots.keep(value_701)
                                                                                                            value_677 = value_702
                                                                                                        else:
                                                                                                            value_703 = local_t2p_l476_ffeb3cef7b_668
                                                                                                            value_677 = value_703
                                                                                                        value_704 = _roots.keep(value_677)
                                                                                                with _roots.heap.statement_context:
                                                                                                    with _roots.heap.scope_context:
                                                                                                        with _roots.heap.statement_context:
                                                                                                            with _roots.heap.scope_context:
                                                                                                                with _roots.heap.scope_context:
                                                                                                                    with _roots.heap.statement_context:
                                                                                                                        value_705 = local_t2p_l449_a4336b834a_272.get()
                                                                                                                        _stmt_stack[-1].append(value_705)
                                                                                                                        value_706 = _Cell(value_705)
                                                                                                                        _stmt_stack[-1].append(value_706)
                                                                                                                        value_707 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_706)
                                                                                                                        _stmt_stack[-1].append(value_707)
                                                                                                                        value_708 = _Cell(value_707)
                                                                                                                        _stmt_stack[-1].append(value_708)
                                                                                                                        value_709 = _Cell("items")
                                                                                                                        _stmt_stack[-1].append(value_709)
                                                                                                                        value_710 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_708, value_709)
                                                                                                                        _stmt_stack[-1].append(value_710)
                                                                                                                        local_t2p_l481_b96326ab50_710 = value_710
                                                                                                                        _roots.scopes[-1].append(local_t2p_l481_b96326ab50_710)
                                                                                                                    with _roots.heap.statement_context:
                                                                                                                        value_712 = local_t2p_l432_a407c87dff_26.get()
                                                                                                                        _stmt_stack[-1].append(value_712)
                                                                                                                        value_713 = _Cell(value_712)
                                                                                                                        _stmt_stack[-1].append(value_713)
                                                                                                                        value_714 = local_t2p_l481_b96326ab50_710
                                                                                                                        value_715 = _Cell(value_714)
                                                                                                                        _stmt_stack[-1].append(value_715)
                                                                                                                        value_716 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_713, value_715)
                                                                                                                    value_717 = local_t2p_l481_b96326ab50_710
                                                                                                                    value_718 = value_717
                                                                                                                value_719 = _roots.keep(value_718)
                                                                                                            value_720 = _Cell(value_719)
                                                                                                            _stmt_stack[-1].append(value_720)
                                                                                                            value_721 = local_t2p_l457_5c93c63624_399.get()
                                                                                                            _stmt_stack[-1].append(value_721)
                                                                                                            value_722 = _Cell(value_721)
                                                                                                            _stmt_stack[-1].append(value_722)
                                                                                                            value_723 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_722)
                                                                                                            _stmt_stack[-1].append(value_723)
                                                                                                            value_724 = _Cell(value_723)
                                                                                                            _stmt_stack[-1].append(value_724)
                                                                                                            value_725 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_720, value_724)
                                                                                                            _stmt_stack[-1].append(value_725)
                                                                                                            local_t2p_l482_951451dd01_725 = value_725
                                                                                                            _roots.scopes[-1].append(local_t2p_l482_951451dd01_725)
                                                                                                        value_727 = local_t2p_l482_951451dd01_725
                                                                                                        value_728 = value_727.tag
                                                                                                        value_729 = value_728 == 0
                                                                                                        value_730 = value_729
                                                                                                        if not value_729:
                                                                                                            value_731 = local_t2p_l482_951451dd01_725
                                                                                                            value_732 = value_731.tag
                                                                                                            value_733 = value_732 == 1
                                                                                                            value_730 = value_733
                                                                                                        if value_730:
                                                                                                            with _roots.heap.scope_context:
                                                                                                                with _roots.heap.statement_context:
                                                                                                                    value_735 = local_t2p_l432_a407c87dff_26.get()
                                                                                                                    _stmt_stack[-1].append(value_735)
                                                                                                                    value_736 = _Cell(value_735)
                                                                                                                    _stmt_stack[-1].append(value_736)
                                                                                                                    value_737 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_736)
                                                                                                                    _stmt_stack[-1].append(value_737)
                                                                                                                    local_t2p_l483_22f2ebc3d5_737 = value_737
                                                                                                                    _roots.scopes[-1].append(local_t2p_l483_22f2ebc3d5_737)
                                                                                                                with _roots.heap.statement_context:
                                                                                                                    value_739 = local_t2p_l457_5c93c63624_399.get()
                                                                                                                    _stmt_stack[-1].append(value_739)
                                                                                                                    value_740 = _Cell(value_739)
                                                                                                                    _stmt_stack[-1].append(value_740)
                                                                                                                    value_741 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_740)
                                                                                                                    _stmt_stack[-1].append(value_741)
                                                                                                                    local_t2p_l484_6f79ce13b2_741 = value_741
                                                                                                                    _roots.scopes[-1].append(local_t2p_l484_6f79ce13b2_741)
                                                                                                                with _roots.heap.scope_context:
                                                                                                                    with _roots.heap.statement_context:
                                                                                                                        with _roots.heap.scope_context:
                                                                                                                            with _roots.heap.statement_context:
                                                                                                                                value_743 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                                                                                                                _stmt_stack[-1].append(value_743)
                                                                                                                                local_t2p_l485_5c45851d91_743 = value_743
                                                                                                                                _roots.scopes[-1].append(local_t2p_l485_5c45851d91_743)
                                                                                                                            with _roots.heap.statement_context:
                                                                                                                                value_745 = local_t2p_l485_5c45851d91_743
                                                                                                                                value_746 = _Cell(value_745)
                                                                                                                                _stmt_stack[-1].append(value_746)
                                                                                                                                value_747 = _Cell("errors")
                                                                                                                                _stmt_stack[-1].append(value_747)
                                                                                                                                with _roots.heap.scope_context:
                                                                                                                                    try:
                                                                                                                                        value_748 = _Vector([], 0)
                                                                                                                                        local_t2p_l486_cac44bebe9_748 = _roots.bind(_Cell(value_748))
                                                                                                                                    finally:
                                                                                                                                        if _stmt_heap.tables:
                                                                                                                                            _stmt_heap.work += 1
                                                                                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                                                                _stmt_heap.collect()
                                                                                                                                    value_750 = _roots.keep(local_t2p_l486_cac44bebe9_748)
                                                                                                                                    value_751 = value_750
                                                                                                                                value_752 = _Cell(value_751)
                                                                                                                                _stmt_stack[-1].append(value_752)
                                                                                                                                value_753 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_752)
                                                                                                                                _stmt_stack[-1].append(value_753)
                                                                                                                                value_754 = _Cell(value_753)
                                                                                                                                _stmt_stack[-1].append(value_754)
                                                                                                                                value_755 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_746, value_747, value_754)
                                                                                                                            value_756 = local_t2p_l485_5c45851d91_743
                                                                                                                            value_757 = value_756
                                                                                                                        local_t2p_l487_b0a398fc1c_757 = value_757
                                                                                                                        _roots.scopes[-1].append(local_t2p_l487_b0a398fc1c_757)
                                                                                                                    with _roots.heap.statement_context:
                                                                                                                        value_759 = local_t2p_l483_22f2ebc3d5_737
                                                                                                                        value_760 = _Cell(value_759)
                                                                                                                        _stmt_stack[-1].append(value_760)
                                                                                                                        value_761 = local_t2p_l484_6f79ce13b2_741
                                                                                                                        value_762 = _Cell(value_761)
                                                                                                                        _stmt_stack[-1].append(value_762)
                                                                                                                        value_763 = local_t2p_l487_b0a398fc1c_757
                                                                                                                        value_764 = _Cell(value_763)
                                                                                                                        _stmt_stack[-1].append(value_764)
                                                                                                                        value_765 = _Cell(True)
                                                                                                                        _stmt_stack[-1].append(value_765)
                                                                                                                        value_766 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_760, value_762, value_764, value_765)
                                                                                                                    value_767 = local_t2p_l487_b0a398fc1c_757
                                                                                                                    value_768 = value_767
                                                                                                                value_769 = _roots.keep(value_768)
                                                                                                            value_734 = value_769
                                                                                                        else:
                                                                                                            value_770 = local_t2p_l482_951451dd01_725
                                                                                                            value_734 = value_770
                                                                                                        value_771 = _roots.keep(value_734)
                                                                                                with _roots.heap.statement_context:
                                                                                                    with _roots.heap.scope_context:
                                                                                                        with _roots.heap.scope_context:
                                                                                                            with _roots.heap.statement_context:
                                                                                                                value_772 = local_t2p_l449_a4336b834a_272.get()
                                                                                                                _stmt_stack[-1].append(value_772)
                                                                                                                value_773 = _Cell(value_772)
                                                                                                                _stmt_stack[-1].append(value_773)
                                                                                                                value_774 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_773)
                                                                                                                _stmt_stack[-1].append(value_774)
                                                                                                                value_775 = _Cell(value_774)
                                                                                                                _stmt_stack[-1].append(value_775)
                                                                                                                value_776 = _Cell("items")
                                                                                                                _stmt_stack[-1].append(value_776)
                                                                                                                value_777 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_775, value_776)
                                                                                                                _stmt_stack[-1].append(value_777)
                                                                                                                value_778 = _Cell(value_777)
                                                                                                                _stmt_stack[-1].append(value_778)
                                                                                                                value_779 = local_t2p_l457_5c93c63624_399.get()
                                                                                                                _stmt_stack[-1].append(value_779)
                                                                                                                value_780 = _Cell(value_779)
                                                                                                                _stmt_stack[-1].append(value_780)
                                                                                                                value_781 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_780)
                                                                                                                _stmt_stack[-1].append(value_781)
                                                                                                                value_782 = _Cell(value_781)
                                                                                                                _stmt_stack[-1].append(value_782)
                                                                                                                value_783 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_778, value_782)
                                                                                                                _stmt_stack[-1].append(value_783)
                                                                                                                local_t2p_l488_78b76163f2_783 = value_783
                                                                                                                _roots.scopes[-1].append(local_t2p_l488_78b76163f2_783)
                                                                                                            with _roots.heap.statement_context:
                                                                                                                value_785 = local_t2p_l449_a4336b834a_272.get()
                                                                                                                _stmt_stack[-1].append(value_785)
                                                                                                                value_786 = _Cell(value_785)
                                                                                                                _stmt_stack[-1].append(value_786)
                                                                                                                value_787 = local_t2p_l488_78b76163f2_783
                                                                                                                value_788 = _Cell(value_787)
                                                                                                                _stmt_stack[-1].append(value_788)
                                                                                                                value_789 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_786, value_788)
                                                                                                            value_790 = local_t2p_l488_78b76163f2_783
                                                                                                            value_791 = value_790
                                                                                                        value_792 = _roots.keep(value_791)
                                                                                            value_662()
                                                                                    with _roots.heap.statement_context:
                                                                                        value_793 = local_t2p_l458_738c2d6f83_403
                                                                                        value_794 = _Cell(value_793)
                                                                                        _stmt_stack[-1].append(value_794)
                                                                                        value_795 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_794)
                                                                                        _stmt_stack[-1].append(value_795)
                                                                                        value_796 = _Cell(value_795)
                                                                                        _stmt_stack[-1].append(value_796)
                                                                                        value_797 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_796)
                                                                                        if value_797:
                                                                                            def value_798():
                                                                                                nonlocal local_t2p_l434_82ee72bd7a_43, local_t2p_l436_f9299e6a57_56
                                                                                                with _roots.heap.statement_context:
                                                                                                    with _roots.heap.scope_context:
                                                                                                        with _roots.heap.statement_context:
                                                                                                            value_799 = local_t2p_l449_a4336b834a_272.get()
                                                                                                            _stmt_stack[-1].append(value_799)
                                                                                                            value_800 = _Cell(value_799)
                                                                                                            _stmt_stack[-1].append(value_800)
                                                                                                            value_801 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_800)
                                                                                                            _stmt_stack[-1].append(value_801)
                                                                                                            value_802 = _Cell(value_801)
                                                                                                            _stmt_stack[-1].append(value_802)
                                                                                                            value_803 = _Cell("errors")
                                                                                                            _stmt_stack[-1].append(value_803)
                                                                                                            value_804 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_802, value_803)
                                                                                                            _stmt_stack[-1].append(value_804)
                                                                                                            local_t2p_l489_42336b02b8_804 = value_804
                                                                                                            _roots.scopes[-1].append(local_t2p_l489_42336b02b8_804)
                                                                                                        with _roots.heap.statement_context:
                                                                                                            value_806 = local_t2p_l489_42336b02b8_804
                                                                                                            value_807 = _Cell(value_806)
                                                                                                            _stmt_stack[-1].append(value_807)
                                                                                                            value_808 = "push"
                                                                                                            value_809 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_808,))
                                                                                                            _stmt_stack[-1].append(value_809)
                                                                                                            value_810 = _Cell(value_809)
                                                                                                            _stmt_stack[-1].append(value_810)
                                                                                                            value_811 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_807, value_810)
                                                                                                            _stmt_stack[-1].append(value_811)
                                                                                                            local_t2p_l490_58e23165ad_811 = value_811
                                                                                                            _roots.scopes[-1].append(local_t2p_l490_58e23165ad_811)
                                                                                                        with _roots.heap.statement_context:
                                                                                                            value_813 = local_t2p_l489_42336b02b8_804
                                                                                                            value_814 = _Cell(value_813)
                                                                                                            _stmt_stack[-1].append(value_814)
                                                                                                            value_815 = local_t2p_l490_58e23165ad_811
                                                                                                            value_816 = _Cell(value_815)
                                                                                                            _stmt_stack[-1].append(value_816)
                                                                                                            value_817 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_814, value_816)
                                                                                                            _stmt_stack[-1].append(value_817)
                                                                                                            local_t2p_l491_126243e8fb_817 = value_817
                                                                                                            _roots.scopes[-1].append(local_t2p_l491_126243e8fb_817)
                                                                                                        value_819 = local_t2p_l491_126243e8fb_817
                                                                                                        value_820 = _Cell(value_819)
                                                                                                        _stmt_stack[-1].append(value_820)
                                                                                                        value_821 = local_t2p_l489_42336b02b8_804
                                                                                                        value_822 = _Cell(value_821)
                                                                                                        _stmt_stack[-1].append(value_822)
                                                                                                        value_823 = local_t2p_l490_58e23165ad_811
                                                                                                        value_824 = _Cell(value_823)
                                                                                                        _stmt_stack[-1].append(value_824)
                                                                                                        with _roots.heap.scope_context:
                                                                                                            with _roots.heap.statement_context:
                                                                                                                value_825 = local_t2p_l421_8683cd7679_0.get()
                                                                                                                _stmt_stack[-1].append(value_825)
                                                                                                                value_826 = _Cell(value_825)
                                                                                                                _stmt_stack[-1].append(value_826)
                                                                                                                value_827 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                                                                                _stmt_stack[-1].append(value_827)
                                                                                                                value_828 = _Cell(value_827)
                                                                                                                _stmt_stack[-1].append(value_828)
                                                                                                                with _roots.heap.scope_context:
                                                                                                                    try:
                                                                                                                        value_829 = local_t2p_l435_db9aa165d2_55.get()
                                                                                                                        value_830 = _Cell(value_829)
                                                                                                                        value_831 = _Vector([value_830], 1)
                                                                                                                        local_t2p_l492_e3178678e3_831 = _roots.bind(_Cell(value_831))
                                                                                                                    finally:
                                                                                                                        if _stmt_heap.tables:
                                                                                                                            _stmt_heap.work += 1
                                                                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                                                _stmt_heap.collect()
                                                                                                                    value_833 = _roots.keep(local_t2p_l492_e3178678e3_831)
                                                                                                                    value_834 = value_833
                                                                                                                value_835 = _Cell(value_834)
                                                                                                                _stmt_stack[-1].append(value_835)
                                                                                                                value_836 = _Cell("mapper")
                                                                                                                _stmt_stack[-1].append(value_836)
                                                                                                                value_837 = _Cell(True)
                                                                                                                _stmt_stack[-1].append(value_837)
                                                                                                                value_838 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_826, value_828, value_835, value_836, value_837)
                                                                                                                _stmt_stack[-1].append(value_838)
                                                                                                                value_839 = _Cell(value_838)
                                                                                                                _stmt_stack[-1].append(value_839)
                                                                                                                value_840 = _roots.keep(_Vector([value_839], 1))
                                                                                                                local_t2p_l493_fa8f39ed4f_840 = _roots.bind(_Cell(value_840))
                                                                                                            value_842 = _roots.keep(local_t2p_l493_fa8f39ed4f_840)
                                                                                                            value_843 = value_842
                                                                                                        value_844 = _Cell(value_843)
                                                                                                        _stmt_stack[-1].append(value_844)
                                                                                                        value_845 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_820, value_822, value_824, value_844)
                                                                                                        _stmt_stack[-1].append(value_845)
                                                                                                        value_846 = value_845
                                                                                            value_798()
                                                                                        else:
                                                                                            pass
                                                                                    with _roots.heap.statement_context:
                                                                                        def value_847():
                                                                                            nonlocal local_t2p_l434_82ee72bd7a_43, local_t2p_l436_f9299e6a57_56
                                                                                            with _roots.heap.scope_context:
                                                                                                with _roots.heap.statement_context:
                                                                                                    value_848 = local_t2p_l450_ac16e4845a_276.get()
                                                                                                    _stmt_stack[-1].append(value_848)
                                                                                                    value_849 = _Cell(value_848)
                                                                                                    _stmt_stack[-1].append(value_849)
                                                                                                    value_850 = _Cell("i")
                                                                                                    _stmt_stack[-1].append(value_850)
                                                                                                    value_851 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_849, value_850)
                                                                                                    _stmt_stack[-1].append(value_851)
                                                                                                    value_852 = _Cell(value_851)
                                                                                                    _stmt_stack[-1].append(value_852)
                                                                                                    value_853 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsToNumeric_155641____364f041e44(state, value_852)
                                                                                                    _stmt_stack[-1].append(value_853)
                                                                                                    local_t2p_l494_ab787e6efb_853 = value_853
                                                                                                    _roots.scopes[-1].append(local_t2p_l494_ab787e6efb_853)
                                                                                                with _roots.heap.statement_context:
                                                                                                    value_855 = local_t2p_l494_ab787e6efb_853
                                                                                                    value_856 = _Cell(value_855)
                                                                                                    _stmt_stack[-1].append(value_856)
                                                                                                    value_857 = _Cell(1.0)
                                                                                                    _stmt_stack[-1].append(value_857)
                                                                                                    value_858 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsNumericStep_156836____94fb08fec5(state, value_856, value_857)
                                                                                                    _stmt_stack[-1].append(value_858)
                                                                                                    local_t2p_l495_67f356c5ec_858 = value_858
                                                                                                    _roots.scopes[-1].append(local_t2p_l495_67f356c5ec_858)
                                                                                                with _roots.heap.statement_context:
                                                                                                    value_860 = local_t2p_l450_ac16e4845a_276.get()
                                                                                                    _stmt_stack[-1].append(value_860)
                                                                                                    value_861 = _Cell(value_860)
                                                                                                    _stmt_stack[-1].append(value_861)
                                                                                                    value_862 = local_t2p_l495_67f356c5ec_858
                                                                                                    value_863 = _Cell(value_862)
                                                                                                    _stmt_stack[-1].append(value_863)
                                                                                                    value_864 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_861, value_863)
                                                                                                value_865 = local_t2p_l494_ab787e6efb_853
                                                                                                value_866 = value_865
                                                                                            return value_866
                                                                                        value_867 = _roots.keep(value_847())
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
                                                            else:
                                                                pass
                                            value_50()
                                        except _Continue:
                                            pass
                                        except _Break:
                                            break
                                        try:
                                            def value_868():
                                                nonlocal local_t2p_l434_82ee72bd7a_43
                                                _stmt_stack.append([])
                                                try:
                                                    value_869 = local_t2p_l433_9754cc4ce1_38.get()
                                                    _stmt_stack[-1].append(value_869)
                                                    value_870 = _Cell(value_869)
                                                    _stmt_stack[-1].append(value_870)
                                                    value_871 = local_t2p_l434_82ee72bd7a_43
                                                    value_872 = value_871 + 1.0
                                                    value_873 = _Cell(value_872)
                                                    _stmt_stack[-1].append(value_873)
                                                    value_874 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_870, value_873)
                                                    local_t2p_l434_82ee72bd7a_43 = value_874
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
                                            value_868()
                                        except _Continue:
                                            continue
                                        except _Break:
                                            break
                            except _Thrown as value_46:
                                if value_46.type_key == "_exception_e18b50ad06c684":
                                    with _roots.heap.scope_context:
                                        local_t2p_l496_5b2a6fdfe1_874 = _roots.bind(_Cell(value_46.value))
                                        with _roots.heap.statement_context:
                                            value_876 = None
                                            try:
                                                try:
                                                    def value_878():
                                                        nonlocal local_t2p_l434_82ee72bd7a_43
                                                        with _roots.heap.statement_context:
                                                            value_879 = local_t2p_l433_9754cc4ce1_38.get()
                                                            _stmt_stack[-1].append(value_879)
                                                            value_880 = _Cell(value_879)
                                                            _stmt_stack[-1].append(value_880)
                                                            value_881 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForOfClose_285116____88fcd48c70(state, value_880)
                                                    value_878()
                                                except _Thrown as value_877:
                                                    if value_877.type_key == "_exception_e18b50ad06c684":
                                                        with _roots.heap.scope_context:
                                                            local_t2p_l497_ae6655a79d_881 = _roots.bind(_Cell(value_877.value))
                                                    else:
                                                        raise
                                            except BaseException as value_877:
                                                value_876 = value_877
                                            if not isinstance(value_876, (_Exit, _Abort)):
                                                try:
                                                    with _Unwinding(state, value_876):
                                                        pass
                                                except BaseException as value_877:
                                                    value_876 = value_877
                                            if value_876 is not None:
                                                raise value_876
                                        _stmt_stack.append([])
                                        try:
                                            value_883 = local_t2p_l496_5b2a6fdfe1_874.get()
                                            _stmt_stack[-1].append(value_883)
                                            raise _Thrown("_exception_e18b50ad06c684", value_883, True)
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
                                    raise
                        except BaseException as value_46:
                            value_45 = value_46
                        if not isinstance(value_45, (_Exit, _Abort)):
                            try:
                                with _Unwinding(state, value_45):
                                    _stmt_stack.append([])
                                    try:
                                        value_884 = local_t2p_l433_9754cc4ce1_38.get()
                                        _stmt_stack[-1].append(value_884)
                                        value_885 = _Cell(value_884)
                                        _stmt_stack[-1].append(value_885)
                                        value_886 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForOfClose_285116____88fcd48c70(state, value_885)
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
                            except BaseException as value_46:
                                value_45 = value_46
                        if value_45 is not None:
                            raise value_45
            _stmt_stack.append([])
            try:
                value_887 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_887)
                raise _Return(value_887)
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
