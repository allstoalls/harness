# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zod._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zod import _values as _storage
_linked_fn____npm_cache_packages_e149b34141797f1bdf_386b3e3de5 = False
def fn____npm_cache_packages_e149b34141797f1bdf_386b3e3de5(state, local_t2p_l1_135d58562b_0, local_t2p_l2_2f5406a576_1):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_386b3e3de5"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_386b3e3de5, unit_a28d0c353178, unit_c5fed1039dd5, unit_ed7ded5195a6
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_386b3e3de5:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_4 as unit_ed7ded5195a6
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_386b3e3de5 = True
    with state._heap.frame(state, (local_t2p_l1_135d58562b_0, local_t2p_l2_2f5406a576_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1_135d58562b_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l2_2f5406a576_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncCreateCall_4046___db38678a25(state, value_4, value_6)
                _stmt_stack[-1].append(value_7)
                local_t2p_l3_4724bf89c3_7 = value_7
                _roots.scopes[-1].append(local_t2p_l3_4724bf89c3_7)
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
                value_9 = None
                try:
                    try:
                        _stmt_stack.append([])
                        try:
                            value_11 = local_t2p_l3_4724bf89c3_7
                            value_12 = _Cell(value_11)
                            _stmt_stack[-1].append(value_12)
                            value_13 = _Cell("@t2:async:5592:5596:parameterInput")
                            _stmt_stack[-1].append(value_13)
                            value_14 = local_t2p_l2_2f5406a576_1.get()
                            _stmt_stack[-1].append(value_14)
                            value_15 = _Cell(value_14)
                            _stmt_stack[-1].append(value_15)
                            value_16 = _Cell(0.0)
                            _stmt_stack[-1].append(value_16)
                            value_17 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_15, value_16)
                            _stmt_stack[-1].append(value_17)
                            value_18 = _Cell(value_17)
                            _stmt_stack[-1].append(value_18)
                            value_19 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncTemp_7517____62f75387a0(state, value_12, value_13, value_18)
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
                            value_20 = local_t2p_l3_4724bf89c3_7
                            value_21 = _Cell(value_20)
                            _stmt_stack[-1].append(value_21)
                            value_22 = _Cell("@t2:async:5598:5603:parameterInput")
                            _stmt_stack[-1].append(value_22)
                            value_23 = local_t2p_l2_2f5406a576_1.get()
                            _stmt_stack[-1].append(value_23)
                            value_24 = _Cell(value_23)
                            _stmt_stack[-1].append(value_24)
                            value_25 = _Cell(1.0)
                            _stmt_stack[-1].append(value_25)
                            value_26 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_24, value_25)
                            _stmt_stack[-1].append(value_26)
                            value_27 = _Cell(value_26)
                            _stmt_stack[-1].append(value_27)
                            value_28 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncTemp_7517____62f75387a0(state, value_21, value_22, value_27)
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
                            value_29 = local_t2p_l3_4724bf89c3_7
                            value_30 = _Cell(value_29)
                            _stmt_stack[-1].append(value_30)
                            value_31 = _Cell("inst_5592")
                            _stmt_stack[-1].append(value_31)
                            value_32 = _Cell("inst")
                            _stmt_stack[-1].append(value_32)
                            value_33 = _Cell(True)
                            _stmt_stack[-1].append(value_33)
                            value_34 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_30, value_31, value_32, value_33)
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
                            value_35 = local_t2p_l3_4724bf89c3_7
                            value_36 = _Cell(value_35)
                            _stmt_stack[-1].append(value_36)
                            value_37 = _Cell("value_5598")
                            _stmt_stack[-1].append(value_37)
                            value_38 = _Cell("value")
                            _stmt_stack[-1].append(value_38)
                            value_39 = _Cell(True)
                            _stmt_stack[-1].append(value_39)
                            value_40 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_36, value_37, value_38, value_39)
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
                            value_41 = local_t2p_l3_4724bf89c3_7
                            value_42 = _Cell(value_41)
                            _stmt_stack[-1].append(value_42)
                            def value_43():
                                def invoke(argument0):
                                    return unit_ed7ded5195a6.fn____npm_cache_packages_e149b34141797f1bdf_f5f00a8b34(state, _Cell(argument0))
                                def clone():
                                    return value_43()
                                return _Function(unit_ed7ded5195a6.fn____npm_cache_packages_e149b34141797f1bdf_f5f00a8b34, invoke, clone, state._function_code(unit_ed7ded5195a6.fn____npm_cache_packages_e149b34141797f1bdf_f5f00a8b34), (state, ))
                            value_44 = _roots.keep(value_43())
                            value_45 = _Cell(value_44)
                            _stmt_stack[-1].append(value_45)
                            value_46 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncStart_22679____71b9adcd91(state, value_42, value_45)
                            _stmt_stack[-1].append(value_46)
                            raise _Return(value_46)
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
                    except _Thrown as value_10:
                        if value_10.type_key == "_exception_e18b50ad06c684":
                            with _roots.heap.scope_context:
                                local_t2p_l4_683efe3e44_46 = _roots.bind(_Cell(value_10.value))
                                _stmt_stack.append([])
                                try:
                                    value_48 = local_t2p_l3_4724bf89c3_7
                                    value_49 = _Cell(value_48)
                                    _stmt_stack[-1].append(value_49)
                                    value_50 = local_t2p_l4_683efe3e44_46.get()
                                    _stmt_stack[-1].append(value_50)
                                    value_51 = _Cell(value_50)
                                    _stmt_stack[-1].append(value_51)
                                    value_52 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncThrow_13919____035f3d4f67(state, value_49, value_51)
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
                                    value_53 = local_t2p_l3_4724bf89c3_7
                                    value_54 = _Cell(value_53)
                                    _stmt_stack[-1].append(value_54)
                                    value_55 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncResult_8779____c593356314(state, value_54)
                                    _stmt_stack[-1].append(value_55)
                                    raise _Return(value_55)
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
                except BaseException as value_10:
                    value_9 = value_10
                if not isinstance(value_9, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_9):
                            pass
                    except BaseException as value_10:
                        value_9 = value_10
                if value_9 is not None:
                    raise value_9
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_55cceda32b = False
def fn____npm_cache_packages_e149b34141797f1bdf_55cceda32b(state, local_t2p_l98_fb80d8a83a_0, local_t2p_l99_92f082e013_1, local_t2p_l100_b145b592de_2, local_t2p_l101_11840e347f_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_55cceda32b"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_55cceda32b, unit_232313f05355, unit_3d0c4d3b503e, unit_6b0841f9b1e1, unit_8bbb157562b1, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_55cceda32b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_1 as unit_6b0841f9b1e1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_55cceda32b = True
    with state._heap.frame(state, (local_t2p_l98_fb80d8a83a_0, local_t2p_l99_92f082e013_1, local_t2p_l100_b145b592de_2, local_t2p_l101_11840e347f_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = _Cell("parts")
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(False)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_5, value_6)
                _stmt_stack[-1].append(value_7)
                local_t2p_l102_cfdbf1cea5_7 = value_7
                _roots.scopes[-1].append(local_t2p_l102_cfdbf1cea5_7)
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
                value_9 = _Cell("address")
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(False)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                local_t2p_l103_c6600a5705_11 = value_11
                _roots.scopes[-1].append(local_t2p_l103_c6600a5705_11)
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
                value_13 = _Cell("prefix")
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(False)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_13, value_14)
                _stmt_stack[-1].append(value_15)
                local_t2p_l104_7e36effbcb_15 = value_15
                _roots.scopes[-1].append(local_t2p_l104_7e36effbcb_15)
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
                value_17 = _Cell("prefixNum")
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(False)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                local_t2p_l105_94afa48e74_19 = value_19
                _roots.scopes[-1].append(local_t2p_l105_94afa48e74_19)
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
                value_21 = local_t2p_l102_cfdbf1cea5_7
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                with _roots.heap.scope_context:
                    try:
                        value_23 = local_t2p_l101_11840e347f_3.get()
                        local_t2p_l106_ce297db04e_23 = value_23
                        _roots.scopes[-1].append(local_t2p_l106_ce297db04e_23)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_25 = local_t2p_l106_ce297db04e_23
                        value_26 = _Cell(value_25)
                        _stmt_stack[-1].append(value_26)
                        value_27 = "split"
                        value_28 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_27,))
                        _stmt_stack[-1].append(value_28)
                        value_29 = _Cell(value_28)
                        _stmt_stack[-1].append(value_29)
                        value_30 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_26, value_29)
                        _stmt_stack[-1].append(value_30)
                        local_t2p_l107_4e12ac27c8_30 = value_30
                        _roots.scopes[-1].append(local_t2p_l107_4e12ac27c8_30)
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
                        value_32 = local_t2p_l106_ce297db04e_23
                        value_33 = _Cell(value_32)
                        _stmt_stack[-1].append(value_33)
                        value_34 = local_t2p_l107_4e12ac27c8_30
                        value_35 = _Cell(value_34)
                        _stmt_stack[-1].append(value_35)
                        value_36 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_33, value_35)
                        _stmt_stack[-1].append(value_36)
                        local_t2p_l108_d9cd7b3475_36 = value_36
                        _roots.scopes[-1].append(local_t2p_l108_d9cd7b3475_36)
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
                    value_38 = local_t2p_l108_d9cd7b3475_36
                    value_39 = _Cell(value_38)
                    _stmt_stack[-1].append(value_39)
                    value_40 = local_t2p_l106_ce297db04e_23
                    value_41 = _Cell(value_40)
                    _stmt_stack[-1].append(value_41)
                    value_42 = local_t2p_l107_4e12ac27c8_30
                    value_43 = _Cell(value_42)
                    _stmt_stack[-1].append(value_43)
                    with _roots.heap.scope_context:
                        try:
                            value_44 = "/"
                            value_45 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_44,))
                            value_46 = _Cell(value_45)
                            value_47 = _Vector([value_46], 1)
                            local_t2p_l109_9cb708f1bd_47 = _roots.bind(_Cell(value_47))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_49 = _roots.keep(local_t2p_l109_9cb708f1bd_47)
                        value_50 = value_49
                    value_51 = _Cell(value_50)
                    _stmt_stack[-1].append(value_51)
                    value_52 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_39, value_41, value_43, value_51)
                    _stmt_stack[-1].append(value_52)
                    value_53 = value_52
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_22, value_54)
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
                value_56 = local_t2p_l102_cfdbf1cea5_7
                value_57 = _Cell(value_56)
                _stmt_stack[-1].append(value_57)
                value_58 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_57)
                _stmt_stack[-1].append(value_58)
                value_59 = _Cell(value_58)
                _stmt_stack[-1].append(value_59)
                value_60 = _Cell("length")
                _stmt_stack[-1].append(value_60)
                value_61 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_59, value_60)
                _stmt_stack[-1].append(value_61)
                value_62 = _Cell(value_61)
                _stmt_stack[-1].append(value_62)
                value_63 = 2.0
                value_64 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_63,))
                _stmt_stack[-1].append(value_64)
                value_65 = _Cell(value_64)
                _stmt_stack[-1].append(value_65)
                value_66 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_62, value_65)
                value_67 = not (value_66)
                value_68 = value_67
                value_69 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_68,))
                _stmt_stack[-1].append(value_69)
                value_70 = _Cell(value_69)
                _stmt_stack[-1].append(value_70)
                value_71 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_70)
                if value_71:
                    _stmt_stack.append([])
                    try:
                        value_72 = False
                        value_73 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_72,))
                        _stmt_stack[-1].append(value_73)
                        raise _Return(value_73)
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
                value_74 = local_t2p_l102_cfdbf1cea5_7
                value_75 = _Cell(value_74)
                _stmt_stack[-1].append(value_75)
                value_76 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_75)
                _stmt_stack[-1].append(value_76)
                value_77 = _Cell(value_76)
                _stmt_stack[-1].append(value_77)
                value_78 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArrayOf_397482____28538d40eb(state, value_77)
                _stmt_stack[-1].append(value_78)
                local_t2p_l110_ea352cdc7a_78 = _roots.bind(_Cell(value_78))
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
                value_80 = local_t2p_l103_c6600a5705_11
                value_81 = _Cell(value_80)
                _stmt_stack[-1].append(value_81)
                with _roots.heap.scope_context:
                    try:
                        local_t2p_l111_90fcc95819_81 = _roots.bind(_Cell(None, False))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.statement_context:
                        value_83 = None
                        try:
                            try:
                                _stmt_stack.append([])
                                try:
                                    value_85 = local_t2p_l110_ea352cdc7a_78.get()
                                    _stmt_stack[-1].append(value_85)
                                    value_86 = _Cell(value_85)
                                    _stmt_stack[-1].append(value_86)
                                    value_87 = _Cell(0.0)
                                    _stmt_stack[-1].append(value_87)
                                    value_88 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsDestructureGet_398312___519dd5382c(state, value_86, value_87)
                                    _stmt_stack[-1].append(value_88)
                                    local_t2p_l111_90fcc95819_81.value = value_88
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
                            except _Thrown as value_84:
                                if value_84.type_key == "_exception_e18b50ad06c684":
                                    with _roots.heap.scope_context:
                                        local_t2p_l112_d2555c70f0_88 = _roots.bind(_Cell(value_84.value))
                                        with _roots.heap.statement_context:
                                            value_90 = None
                                            try:
                                                try:
                                                    def value_92():
                                                        with _roots.heap.statement_context:
                                                            value_93 = None
                                                            try:
                                                                try:
                                                                    with _roots.heap.statement_context:
                                                                        value_95 = local_t2p_l110_ea352cdc7a_78.get()
                                                                        _stmt_stack[-1].append(value_95)
                                                                        value_96 = _Cell(value_95)
                                                                        _stmt_stack[-1].append(value_96)
                                                                        value_97 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDestructureClose_399571_2cfc2a0c8b(state, value_96)
                                                                except _Thrown as value_94:
                                                                    if value_94.type_key == "_exception_e18b50ad06c684":
                                                                        with _roots.heap.scope_context:
                                                                            local_t2p_l113_2af19f2002_97 = _roots.bind(_Cell(value_94.value))
                                                                    else:
                                                                        raise
                                                            except BaseException as value_94:
                                                                value_93 = value_94
                                                            if not isinstance(value_93, (_Exit, _Abort)):
                                                                try:
                                                                    with _Unwinding(state, value_93):
                                                                        pass
                                                                except BaseException as value_94:
                                                                    value_93 = value_94
                                                            if value_93 is not None:
                                                                raise value_93
                                                    value_92()
                                                except _Thrown as value_91:
                                                    if value_91.type_key == "_exception_e18b50ad06c684":
                                                        with _roots.heap.scope_context:
                                                            local_t2p_l114_c1b047f1d0_98 = _roots.bind(_Cell(value_91.value))
                                                    else:
                                                        raise
                                            except BaseException as value_91:
                                                value_90 = value_91
                                            if not isinstance(value_90, (_Exit, _Abort)):
                                                try:
                                                    with _Unwinding(state, value_90):
                                                        pass
                                                except BaseException as value_91:
                                                    value_90 = value_91
                                            if value_90 is not None:
                                                raise value_90
                                        _stmt_stack.append([])
                                        try:
                                            value_100 = local_t2p_l112_d2555c70f0_88.get()
                                            _stmt_stack[-1].append(value_100)
                                            raise _Thrown("_exception_e18b50ad06c684", value_100, True)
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
                        except BaseException as value_84:
                            value_83 = value_84
                        if not isinstance(value_83, (_Exit, _Abort)):
                            try:
                                with _Unwinding(state, value_83):
                                    pass
                            except BaseException as value_84:
                                value_83 = value_84
                        if value_83 is not None:
                            raise value_83
                    value_101 = local_t2p_l111_90fcc95819_81.get()
                    _stmt_stack[-1].append(value_101)
                    value_102 = value_101
                value_103 = _Cell(value_102)
                _stmt_stack[-1].append(value_103)
                value_104 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_81, value_103)
            with _roots.heap.statement_context:
                value_105 = local_t2p_l104_7e36effbcb_15
                value_106 = _Cell(value_105)
                _stmt_stack[-1].append(value_106)
                with _roots.heap.scope_context:
                    try:
                        local_t2p_l115_7d3eede67d_106 = _roots.bind(_Cell(None, False))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.statement_context:
                        value_108 = None
                        try:
                            try:
                                _stmt_stack.append([])
                                try:
                                    value_110 = local_t2p_l110_ea352cdc7a_78.get()
                                    _stmt_stack[-1].append(value_110)
                                    value_111 = _Cell(value_110)
                                    _stmt_stack[-1].append(value_111)
                                    value_112 = _Cell(1.0)
                                    _stmt_stack[-1].append(value_112)
                                    value_113 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsDestructureGet_398312___519dd5382c(state, value_111, value_112)
                                    _stmt_stack[-1].append(value_113)
                                    local_t2p_l115_7d3eede67d_106.value = value_113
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
                            except _Thrown as value_109:
                                if value_109.type_key == "_exception_e18b50ad06c684":
                                    with _roots.heap.scope_context:
                                        local_t2p_l116_1b5eaeac14_113 = _roots.bind(_Cell(value_109.value))
                                        with _roots.heap.statement_context:
                                            value_115 = None
                                            try:
                                                try:
                                                    def value_117():
                                                        with _roots.heap.statement_context:
                                                            value_118 = None
                                                            try:
                                                                try:
                                                                    with _roots.heap.statement_context:
                                                                        value_120 = local_t2p_l110_ea352cdc7a_78.get()
                                                                        _stmt_stack[-1].append(value_120)
                                                                        value_121 = _Cell(value_120)
                                                                        _stmt_stack[-1].append(value_121)
                                                                        value_122 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDestructureClose_399571_2cfc2a0c8b(state, value_121)
                                                                except _Thrown as value_119:
                                                                    if value_119.type_key == "_exception_e18b50ad06c684":
                                                                        with _roots.heap.scope_context:
                                                                            local_t2p_l117_eddef7ff3e_122 = _roots.bind(_Cell(value_119.value))
                                                                    else:
                                                                        raise
                                                            except BaseException as value_119:
                                                                value_118 = value_119
                                                            if not isinstance(value_118, (_Exit, _Abort)):
                                                                try:
                                                                    with _Unwinding(state, value_118):
                                                                        pass
                                                                except BaseException as value_119:
                                                                    value_118 = value_119
                                                            if value_118 is not None:
                                                                raise value_118
                                                    value_117()
                                                except _Thrown as value_116:
                                                    if value_116.type_key == "_exception_e18b50ad06c684":
                                                        with _roots.heap.scope_context:
                                                            local_t2p_l118_0f6ac37989_123 = _roots.bind(_Cell(value_116.value))
                                                    else:
                                                        raise
                                            except BaseException as value_116:
                                                value_115 = value_116
                                            if not isinstance(value_115, (_Exit, _Abort)):
                                                try:
                                                    with _Unwinding(state, value_115):
                                                        pass
                                                except BaseException as value_116:
                                                    value_115 = value_116
                                            if value_115 is not None:
                                                raise value_115
                                        _stmt_stack.append([])
                                        try:
                                            value_125 = local_t2p_l116_1b5eaeac14_113.get()
                                            _stmt_stack[-1].append(value_125)
                                            raise _Thrown("_exception_e18b50ad06c684", value_125, True)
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
                        except BaseException as value_109:
                            value_108 = value_109
                        if not isinstance(value_108, (_Exit, _Abort)):
                            try:
                                with _Unwinding(state, value_108):
                                    pass
                            except BaseException as value_109:
                                value_108 = value_109
                        if value_108 is not None:
                            raise value_108
                    value_126 = local_t2p_l115_7d3eede67d_106.get()
                    _stmt_stack[-1].append(value_126)
                    value_127 = value_126
                value_128 = _Cell(value_127)
                _stmt_stack[-1].append(value_128)
                value_129 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_106, value_128)
            _stmt_stack.append([])
            try:
                value_130 = local_t2p_l110_ea352cdc7a_78.get()
                _stmt_stack[-1].append(value_130)
                value_131 = _Cell(value_130)
                _stmt_stack[-1].append(value_131)
                value_132 = _Cell(2.0)
                _stmt_stack[-1].append(value_132)
                value_133 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDestructureFinish_39923_6ae9ec326d(state, value_131, value_132)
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
                value_134 = local_t2p_l104_7e36effbcb_15
                value_135 = _Cell(value_134)
                _stmt_stack[-1].append(value_135)
                value_136 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_135)
                _stmt_stack[-1].append(value_136)
                value_137 = _Cell(value_136)
                _stmt_stack[-1].append(value_137)
                value_138 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_137)
                value_139 = not (value_138)
                value_140 = value_139
                value_141 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_140,))
                _stmt_stack[-1].append(value_141)
                value_142 = _Cell(value_141)
                _stmt_stack[-1].append(value_142)
                value_143 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_142)
                if value_143:
                    _stmt_stack.append([])
                    try:
                        value_144 = False
                        value_145 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_144,))
                        _stmt_stack[-1].append(value_145)
                        raise _Return(value_145)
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
                value_146 = local_t2p_l105_94afa48e74_19
                value_147 = _Cell(value_146)
                _stmt_stack[-1].append(value_147)
                value_148 = _Cell("Number")
                _stmt_stack[-1].append(value_148)
                value_149 = _Cell(True)
                _stmt_stack[-1].append(value_149)
                value_150 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_148, value_149)
                _stmt_stack[-1].append(value_150)
                value_151 = _Cell(value_150)
                _stmt_stack[-1].append(value_151)
                value_152 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_152)
                value_153 = _Cell(value_152)
                _stmt_stack[-1].append(value_153)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_154 = local_t2p_l104_7e36effbcb_15
                        value_155 = _Cell(value_154)
                        _stmt_stack[-1].append(value_155)
                        value_156 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_155)
                        _stmt_stack[-1].append(value_156)
                        value_157 = _Cell(value_156)
                        _stmt_stack[-1].append(value_157)
                        value_158 = _roots.keep(_Vector([value_157], 1))
                        local_t2p_l119_ee62bc8e3f_158 = _roots.bind(_Cell(value_158))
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
                    value_160 = _roots.keep(local_t2p_l119_ee62bc8e3f_158)
                    value_161 = value_160
                value_162 = _Cell(value_161)
                _stmt_stack[-1].append(value_162)
                value_163 = _Cell("Number")
                _stmt_stack[-1].append(value_163)
                value_164 = _Cell(True)
                _stmt_stack[-1].append(value_164)
                value_165 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_151, value_153, value_162, value_163, value_164)
                _stmt_stack[-1].append(value_165)
                value_166 = _Cell(value_165)
                _stmt_stack[-1].append(value_166)
                value_167 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_147, value_166)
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
                value_168 = ""
                value_169 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_168,))
                _stmt_stack[-1].append(value_169)
                value_170 = _Cell(value_169)
                _stmt_stack[-1].append(value_170)
                value_171 = local_t2p_l105_94afa48e74_19
                value_172 = _Cell(value_171)
                _stmt_stack[-1].append(value_172)
                value_173 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_172)
                _stmt_stack[-1].append(value_173)
                value_174 = _Cell(value_173)
                _stmt_stack[-1].append(value_174)
                value_175 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_174)
                _stmt_stack[-1].append(value_175)
                value_176 = _Cell(value_175)
                _stmt_stack[-1].append(value_176)
                value_177 = ""
                value_178 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_177,))
                _stmt_stack[-1].append(value_178)
                value_179 = _Cell(value_178)
                _stmt_stack[-1].append(value_179)
                value_180 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_176, value_179)
                _stmt_stack[-1].append(value_180)
                value_181 = _Cell(value_180)
                _stmt_stack[-1].append(value_181)
                value_182 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_170, value_181)
                _stmt_stack[-1].append(value_182)
                value_183 = _Cell(value_182)
                _stmt_stack[-1].append(value_183)
                value_184 = local_t2p_l104_7e36effbcb_15
                value_185 = _Cell(value_184)
                _stmt_stack[-1].append(value_185)
                value_186 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_185)
                _stmt_stack[-1].append(value_186)
                value_187 = _Cell(value_186)
                _stmt_stack[-1].append(value_187)
                value_188 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_183, value_187)
                value_189 = not (value_188)
                value_190 = value_189
                value_191 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_190,))
                _stmt_stack[-1].append(value_191)
                value_192 = _Cell(value_191)
                _stmt_stack[-1].append(value_192)
                value_193 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_192)
                if value_193:
                    _stmt_stack.append([])
                    try:
                        value_194 = False
                        value_195 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_194,))
                        _stmt_stack[-1].append(value_195)
                        raise _Return(value_195)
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
                        value_196 = local_t2p_l105_94afa48e74_19
                        value_197 = _Cell(value_196)
                        _stmt_stack[-1].append(value_197)
                        value_198 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_197)
                        _stmt_stack[-1].append(value_198)
                        value_199 = _Cell(value_198)
                        _stmt_stack[-1].append(value_199)
                        value_200 = 0.0
                        value_201 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_200,))
                        _stmt_stack[-1].append(value_201)
                        value_202 = _Cell(value_201)
                        _stmt_stack[-1].append(value_202)
                        value_203 = _Cell("Lt")
                        _stmt_stack[-1].append(value_203)
                        value_204 = unit_232313f05355.fn_t2p_rt_core_ts_jsRelational_367694____976b4adf7a(state, value_199, value_202, value_203)
                        value_205 = value_204
                        value_206 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_205,))
                        _stmt_stack[-1].append(value_206)
                        local_t2p_l120_83e9545801_206 = value_206
                        _roots.scopes[-1].append(local_t2p_l120_83e9545801_206)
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
                    value_208 = local_t2p_l120_83e9545801_206
                    value_209 = _Cell(value_208)
                    _stmt_stack[-1].append(value_209)
                    value_210 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_209)
                    if value_210:
                        value_212 = local_t2p_l120_83e9545801_206
                        value_211 = value_212
                    else:
                        value_213 = local_t2p_l105_94afa48e74_19
                        value_214 = _Cell(value_213)
                        _stmt_stack[-1].append(value_214)
                        value_215 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_214)
                        _stmt_stack[-1].append(value_215)
                        value_216 = _Cell(value_215)
                        _stmt_stack[-1].append(value_216)
                        value_217 = 128.0
                        value_218 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_217,))
                        _stmt_stack[-1].append(value_218)
                        value_219 = _Cell(value_218)
                        _stmt_stack[-1].append(value_219)
                        value_220 = _Cell("Gt")
                        _stmt_stack[-1].append(value_220)
                        value_221 = unit_232313f05355.fn_t2p_rt_core_ts_jsRelational_367694____976b4adf7a(state, value_216, value_219, value_220)
                        value_222 = value_221
                        value_223 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_222,))
                        _stmt_stack[-1].append(value_223)
                        value_211 = value_223
                    value_224 = _roots.keep(value_211)
                value_225 = _Cell(value_224)
                _stmt_stack[-1].append(value_225)
                value_226 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_225)
                if value_226:
                    _stmt_stack.append([])
                    try:
                        value_227 = False
                        value_228 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_227,))
                        _stmt_stack[-1].append(value_228)
                        raise _Return(value_228)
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
                value_229 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_schemas_js:15927")
                _stmt_stack[-1].append(value_229)
                value_230 = _Cell("isValidIPv6")
                _stmt_stack[-1].append(value_230)
                value_231 = _Cell(1.0)
                _stmt_stack[-1].append(value_231)
                value_232 = _Cell("function isValidIPv6(value) {\n    if (!ipv6Alphabet.test(value))\n        return false;\n    return canParseURL(`http://[${value}]`);\n}")
                _stmt_stack[-1].append(value_232)
                value_233 = _Cell(True)
                _stmt_stack[-1].append(value_233)
                value_234 = _Cell(True)
                _stmt_stack[-1].append(value_234)
                def value_235():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_6b0841f9b1e1.fn____npm_cache_packages_e149b34141797f1bdf_44feb3f968(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_235()
                    return _Function(unit_6b0841f9b1e1.fn____npm_cache_packages_e149b34141797f1bdf_44feb3f968, invoke, clone, state._function_code(unit_6b0841f9b1e1.fn____npm_cache_packages_e149b34141797f1bdf_44feb3f968), (state, ))
                value_236 = _roots.keep(value_235())
                value_237 = _Cell(value_236)
                _stmt_stack[-1].append(value_237)
                value_238 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_229, value_230, value_231, value_232, value_233, value_234, value_237)
                _stmt_stack[-1].append(value_238)
                value_239 = _Cell(value_238)
                _stmt_stack[-1].append(value_239)
                value_240 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_240)
                value_241 = _Cell(value_240)
                _stmt_stack[-1].append(value_241)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_242 = local_t2p_l103_c6600a5705_11
                        value_243 = _Cell(value_242)
                        _stmt_stack[-1].append(value_243)
                        value_244 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_243)
                        _stmt_stack[-1].append(value_244)
                        value_245 = _Cell(value_244)
                        _stmt_stack[-1].append(value_245)
                        value_246 = _roots.keep(_Vector([value_245], 1))
                        local_t2p_l121_e79894b9e9_246 = _roots.bind(_Cell(value_246))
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
                    value_248 = _roots.keep(local_t2p_l121_e79894b9e9_246)
                    value_249 = value_248
                value_250 = _Cell(value_249)
                _stmt_stack[-1].append(value_250)
                value_251 = _Cell("isValidIPv6")
                _stmt_stack[-1].append(value_251)
                value_252 = _Cell(True)
                _stmt_stack[-1].append(value_252)
                value_253 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_239, value_241, value_250, value_251, value_252)
                _stmt_stack[-1].append(value_253)
                raise _Return(value_253)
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
                value_254 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_254)
                raise _Return(value_254)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_0b777f33f7 = False
def fn____npm_cache_packages_e149b34141797f1bdf_0b777f33f7(state, local_t2p_l132_5f21fb8a24_0, local_t2p_l133_93c8fd8dd5_1, local_t2p_l134_a802cd0be7_2, local_t2p_l135_096085a258_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_0b777f33f7"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_0b777f33f7, unit_2128f912f635, unit_232313f05355, unit_4d89f1d7a209, unit_8bbb157562b1, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_cf4162918c00, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563, unit_fa6d08b650da
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_0b777f33f7:
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_c as unit_2128f912f635
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_npm_zod.units.v4.core import schemas_204971f2e2 as unit_cf4162918c00
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_5 as unit_fa6d08b650da
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_0b777f33f7 = True
    with state._heap.frame(state, (local_t2p_l132_5f21fb8a24_0, local_t2p_l133_93c8fd8dd5_1, local_t2p_l134_a802cd0be7_2, local_t2p_l135_096085a258_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = _Cell("base64")
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(False)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_5, value_6)
                _stmt_stack[-1].append(value_7)
                local_t2p_l136_ae846fa7aa_7 = value_7
                _roots.scopes[-1].append(local_t2p_l136_ae846fa7aa_7)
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
                value_9 = _Cell("padded")
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(False)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                local_t2p_l137_81d478ef98_11 = value_11
                _roots.scopes[-1].append(local_t2p_l137_81d478ef98_11)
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
                        value_13 = state.global____npm_cache_packages_e149b34141797f1bdf_9d35bff559.get()
                        _stmt_stack[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = _Cell("base64urlCharset")
                        _stmt_stack[-1].append(value_15)
                        value_16 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_14, value_15)
                        _stmt_stack[-1].append(value_16)
                        local_t2p_l138_ca7e7b6362_16 = value_16
                        _roots.scopes[-1].append(local_t2p_l138_ca7e7b6362_16)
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
                        value_18 = local_t2p_l138_ca7e7b6362_16
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = "test"
                        value_21 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_20,))
                        _stmt_stack[-1].append(value_21)
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_19, value_22)
                        _stmt_stack[-1].append(value_23)
                        local_t2p_l139_5521bc3a57_23 = value_23
                        _roots.scopes[-1].append(local_t2p_l139_5521bc3a57_23)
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
                        value_25 = local_t2p_l138_ca7e7b6362_16
                        value_26 = _Cell(value_25)
                        _stmt_stack[-1].append(value_26)
                        value_27 = local_t2p_l139_5521bc3a57_23
                        value_28 = _Cell(value_27)
                        _stmt_stack[-1].append(value_28)
                        value_29 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_26, value_28)
                        _stmt_stack[-1].append(value_29)
                        local_t2p_l140_e536a2cffc_29 = value_29
                        _roots.scopes[-1].append(local_t2p_l140_e536a2cffc_29)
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
                    value_31 = local_t2p_l140_e536a2cffc_29
                    value_32 = _Cell(value_31)
                    _stmt_stack[-1].append(value_32)
                    value_33 = local_t2p_l138_ca7e7b6362_16
                    value_34 = _Cell(value_33)
                    _stmt_stack[-1].append(value_34)
                    value_35 = local_t2p_l139_5521bc3a57_23
                    value_36 = _Cell(value_35)
                    _stmt_stack[-1].append(value_36)
                    with _roots.heap.scope_context:
                        try:
                            value_37 = local_t2p_l135_096085a258_3.get()
                            value_38 = _Cell(value_37)
                            value_39 = _Vector([value_38], 1)
                            local_t2p_l141_870182163f_39 = _roots.bind(_Cell(value_39))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_41 = _roots.keep(local_t2p_l141_870182163f_39)
                        value_42 = value_41
                    value_43 = _Cell(value_42)
                    _stmt_stack[-1].append(value_43)
                    value_44 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_32, value_34, value_36, value_43)
                    _stmt_stack[-1].append(value_44)
                    value_45 = value_44
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_46)
                value_48 = not (value_47)
                value_49 = value_48
                value_50 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_49,))
                _stmt_stack[-1].append(value_50)
                value_51 = _Cell(value_50)
                _stmt_stack[-1].append(value_51)
                value_52 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_51)
                if value_52:
                    try:
                        value_53 = False
                        value_54 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_53,))
                        _roots.operands[0].append(value_54)
                        return value_54
                    finally:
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
                value_55 = local_t2p_l136_ae846fa7aa_7
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                with _roots.heap.scope_context:
                    try:
                        value_57 = local_t2p_l135_096085a258_3.get()
                        local_t2p_l142_7614050236_57 = value_57
                        _roots.scopes[-1].append(local_t2p_l142_7614050236_57)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_59 = local_t2p_l142_7614050236_57
                        value_60 = _Cell(value_59)
                        _stmt_stack[-1].append(value_60)
                        value_61 = "replace"
                        value_62 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_61,))
                        _stmt_stack[-1].append(value_62)
                        value_63 = _Cell(value_62)
                        _stmt_stack[-1].append(value_63)
                        value_64 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_60, value_63)
                        _stmt_stack[-1].append(value_64)
                        local_t2p_l143_6d81c35155_64 = value_64
                        _roots.scopes[-1].append(local_t2p_l143_6d81c35155_64)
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
                        value_66 = local_t2p_l142_7614050236_57
                        value_67 = _Cell(value_66)
                        _stmt_stack[-1].append(value_67)
                        value_68 = local_t2p_l143_6d81c35155_64
                        value_69 = _Cell(value_68)
                        _stmt_stack[-1].append(value_69)
                        value_70 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_67, value_69)
                        _stmt_stack[-1].append(value_70)
                        local_t2p_l144_afba9a0f90_70 = value_70
                        _roots.scopes[-1].append(local_t2p_l144_afba9a0f90_70)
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
                    value_72 = local_t2p_l144_afba9a0f90_70
                    value_73 = _Cell(value_72)
                    _stmt_stack[-1].append(value_73)
                    value_74 = local_t2p_l142_7614050236_57
                    value_75 = _Cell(value_74)
                    _stmt_stack[-1].append(value_75)
                    value_76 = local_t2p_l143_6d81c35155_64
                    value_77 = _Cell(value_76)
                    _stmt_stack[-1].append(value_77)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_78 = _Cell("/[-_]/g")
                            _stmt_stack[-1].append(value_78)
                            value_79 = unit_fa6d08b650da.fn_t2p_rt_regexp_ts_jsRegExpLiteral_46709___a2263e0b68(state, value_78)
                            _stmt_stack[-1].append(value_79)
                            value_80 = _Cell(value_79)
                            _stmt_stack[-1].append(value_80)
                            value_81 = _Cell("")
                            _stmt_stack[-1].append(value_81)
                            value_82 = _Cell(1.0)
                            _stmt_stack[-1].append(value_82)
                            value_83 = _Cell("(c) => (c === \"-\" ? \"+\" : \"/\")")
                            _stmt_stack[-1].append(value_83)
                            value_84 = _Cell(False)
                            _stmt_stack[-1].append(value_84)
                            value_85 = _Cell(True)
                            _stmt_stack[-1].append(value_85)
                            def value_86():
                                def invoke(argument0, argument1, argument2, argument3):
                                    return unit_2128f912f635.fn____npm_cache_packages_e149b34141797f1bdf_30e6948263(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                def clone():
                                    return value_86()
                                return _Function(unit_2128f912f635.fn____npm_cache_packages_e149b34141797f1bdf_30e6948263, invoke, clone, state._function_code(unit_2128f912f635.fn____npm_cache_packages_e149b34141797f1bdf_30e6948263), (state, ))
                            value_87 = _roots.keep(value_86())
                            value_88 = _Cell(value_87)
                            _stmt_stack[-1].append(value_88)
                            value_89 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_81, value_82, value_83, value_84, value_85, value_88)
                            _stmt_stack[-1].append(value_89)
                            value_90 = _Cell(value_89)
                            _stmt_stack[-1].append(value_90)
                            value_91 = _roots.keep(_Vector([value_80, value_90], 2))
                            local_t2p_l145_0cd52f4c23_91 = _roots.bind(_Cell(value_91))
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
                        value_93 = _roots.keep(local_t2p_l145_0cd52f4c23_91)
                        value_94 = value_93
                    value_95 = _Cell(value_94)
                    _stmt_stack[-1].append(value_95)
                    value_96 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_73, value_75, value_77, value_95)
                    _stmt_stack[-1].append(value_96)
                    value_97 = value_96
                value_98 = _Cell(value_97)
                _stmt_stack[-1].append(value_98)
                value_99 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_56, value_98)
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
                value_100 = local_t2p_l137_81d478ef98_11
                value_101 = _Cell(value_100)
                _stmt_stack[-1].append(value_101)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_102 = local_t2p_l136_ae846fa7aa_7
                        value_103 = _Cell(value_102)
                        _stmt_stack[-1].append(value_103)
                        value_104 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_103)
                        _stmt_stack[-1].append(value_104)
                        local_t2p_l146_e0c98ecf34_104 = value_104
                        _roots.scopes[-1].append(local_t2p_l146_e0c98ecf34_104)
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
                        value_106 = local_t2p_l146_e0c98ecf34_104
                        value_107 = _Cell(value_106)
                        _stmt_stack[-1].append(value_107)
                        value_108 = "padEnd"
                        value_109 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_108,))
                        _stmt_stack[-1].append(value_109)
                        value_110 = _Cell(value_109)
                        _stmt_stack[-1].append(value_110)
                        value_111 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_107, value_110)
                        _stmt_stack[-1].append(value_111)
                        local_t2p_l147_f90dc91665_111 = value_111
                        _roots.scopes[-1].append(local_t2p_l147_f90dc91665_111)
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
                        value_113 = local_t2p_l146_e0c98ecf34_104
                        value_114 = _Cell(value_113)
                        _stmt_stack[-1].append(value_114)
                        value_115 = local_t2p_l147_f90dc91665_111
                        value_116 = _Cell(value_115)
                        _stmt_stack[-1].append(value_116)
                        value_117 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_114, value_116)
                        _stmt_stack[-1].append(value_117)
                        local_t2p_l148_6d4368a803_117 = value_117
                        _roots.scopes[-1].append(local_t2p_l148_6d4368a803_117)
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
                    value_119 = local_t2p_l148_6d4368a803_117
                    value_120 = _Cell(value_119)
                    _stmt_stack[-1].append(value_120)
                    value_121 = local_t2p_l146_e0c98ecf34_104
                    value_122 = _Cell(value_121)
                    _stmt_stack[-1].append(value_122)
                    value_123 = local_t2p_l147_f90dc91665_111
                    value_124 = _Cell(value_123)
                    _stmt_stack[-1].append(value_124)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_125 = _Cell("Math")
                                    _stmt_stack[-1].append(value_125)
                                    value_126 = _Cell(True)
                                    _stmt_stack[-1].append(value_126)
                                    value_127 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_125, value_126)
                                    _stmt_stack[-1].append(value_127)
                                    local_t2p_l149_a3697c3e83_127 = value_127
                                    _roots.scopes[-1].append(local_t2p_l149_a3697c3e83_127)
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
                                    value_129 = local_t2p_l149_a3697c3e83_127
                                    value_130 = _Cell(value_129)
                                    _stmt_stack[-1].append(value_130)
                                    value_131 = "ceil"
                                    value_132 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_131,))
                                    _stmt_stack[-1].append(value_132)
                                    value_133 = _Cell(value_132)
                                    _stmt_stack[-1].append(value_133)
                                    value_134 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_130, value_133)
                                    _stmt_stack[-1].append(value_134)
                                    local_t2p_l150_e87f8ce08f_134 = value_134
                                    _roots.scopes[-1].append(local_t2p_l150_e87f8ce08f_134)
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
                                    value_136 = local_t2p_l149_a3697c3e83_127
                                    value_137 = _Cell(value_136)
                                    _stmt_stack[-1].append(value_137)
                                    value_138 = local_t2p_l150_e87f8ce08f_134
                                    value_139 = _Cell(value_138)
                                    _stmt_stack[-1].append(value_139)
                                    value_140 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_137, value_139)
                                    _stmt_stack[-1].append(value_140)
                                    local_t2p_l151_9fc4f6207a_140 = value_140
                                    _roots.scopes[-1].append(local_t2p_l151_9fc4f6207a_140)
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
                                value_142 = local_t2p_l151_9fc4f6207a_140
                                value_143 = _Cell(value_142)
                                _stmt_stack[-1].append(value_143)
                                value_144 = local_t2p_l149_a3697c3e83_127
                                value_145 = _Cell(value_144)
                                _stmt_stack[-1].append(value_145)
                                value_146 = local_t2p_l150_e87f8ce08f_134
                                value_147 = _Cell(value_146)
                                _stmt_stack[-1].append(value_147)
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_148 = local_t2p_l136_ae846fa7aa_7
                                        value_149 = _Cell(value_148)
                                        _stmt_stack[-1].append(value_149)
                                        value_150 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_149)
                                        _stmt_stack[-1].append(value_150)
                                        value_151 = _Cell(value_150)
                                        _stmt_stack[-1].append(value_151)
                                        value_152 = _Cell("length")
                                        _stmt_stack[-1].append(value_152)
                                        value_153 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_151, value_152)
                                        _stmt_stack[-1].append(value_153)
                                        value_154 = _Cell(value_153)
                                        _stmt_stack[-1].append(value_154)
                                        value_155 = 4.0
                                        value_156 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_155,))
                                        _stmt_stack[-1].append(value_156)
                                        value_157 = _Cell(value_156)
                                        _stmt_stack[-1].append(value_157)
                                        value_158 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsDivide_367079____e851cd8053(state, value_154, value_157)
                                        _stmt_stack[-1].append(value_158)
                                        value_159 = _Cell(value_158)
                                        _stmt_stack[-1].append(value_159)
                                        value_160 = _roots.keep(_Vector([value_159], 1))
                                        local_t2p_l152_3241db987f_160 = _roots.bind(_Cell(value_160))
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
                                    value_162 = _roots.keep(local_t2p_l152_3241db987f_160)
                                    value_163 = value_162
                                value_164 = _Cell(value_163)
                                _stmt_stack[-1].append(value_164)
                                value_165 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_143, value_145, value_147, value_164)
                                _stmt_stack[-1].append(value_165)
                                value_166 = value_165
                            value_167 = _Cell(value_166)
                            _stmt_stack[-1].append(value_167)
                            value_168 = 4.0
                            value_169 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_168,))
                            _stmt_stack[-1].append(value_169)
                            value_170 = _Cell(value_169)
                            _stmt_stack[-1].append(value_170)
                            value_171 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsMultiply_366843____9f5c9ce456(state, value_167, value_170)
                            _stmt_stack[-1].append(value_171)
                            value_172 = _Cell(value_171)
                            _stmt_stack[-1].append(value_172)
                            value_173 = "="
                            value_174 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_173,))
                            _stmt_stack[-1].append(value_174)
                            value_175 = _Cell(value_174)
                            _stmt_stack[-1].append(value_175)
                            value_176 = _roots.keep(_Vector([value_172, value_175], 2))
                            local_t2p_l153_32630c5be0_176 = _roots.bind(_Cell(value_176))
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
                        value_178 = _roots.keep(local_t2p_l153_32630c5be0_176)
                        value_179 = value_178
                    value_180 = _Cell(value_179)
                    _stmt_stack[-1].append(value_180)
                    value_181 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_120, value_122, value_124, value_180)
                    _stmt_stack[-1].append(value_181)
                    value_182 = value_181
                value_183 = _Cell(value_182)
                _stmt_stack[-1].append(value_183)
                value_184 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_101, value_183)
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
                value_185 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_schemas_js:17932")
                _stmt_stack[-1].append(value_185)
                value_186 = _Cell("isValidBase64")
                _stmt_stack[-1].append(value_186)
                value_187 = _Cell(1.0)
                _stmt_stack[-1].append(value_187)
                value_188 = _Cell("function isValidBase64(data) {\n    if (data === \"\")\n        return true;\n    // atob ignores whitespace, so reject it up front.\n    if (/\\s/.test(data))\n        return false;\n    if (data.length % 4 !== 0)\n        return false;\n    try {\n        // @ts-ignore\n        atob(data);\n        return true;\n    }\n    catch {\n        return false;\n    }\n}")
                _stmt_stack[-1].append(value_188)
                value_189 = _Cell(True)
                _stmt_stack[-1].append(value_189)
                value_190 = _Cell(True)
                _stmt_stack[-1].append(value_190)
                def value_191():
                    def invoke(argument0, argument1, argument2, argument3):
                        return fn____npm_cache_packages_e149b34141797f1bdf_15cb874eba(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_191()
                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_15cb874eba, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_15cb874eba), (state, ))
                value_192 = _roots.keep(value_191())
                value_193 = _Cell(value_192)
                _stmt_stack[-1].append(value_193)
                value_194 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_185, value_186, value_187, value_188, value_189, value_190, value_193)
                _stmt_stack[-1].append(value_194)
                value_195 = _Cell(value_194)
                _stmt_stack[-1].append(value_195)
                value_196 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_196)
                value_197 = _Cell(value_196)
                _stmt_stack[-1].append(value_197)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_198 = local_t2p_l137_81d478ef98_11
                        value_199 = _Cell(value_198)
                        _stmt_stack[-1].append(value_199)
                        value_200 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_199)
                        _stmt_stack[-1].append(value_200)
                        value_201 = _Cell(value_200)
                        _stmt_stack[-1].append(value_201)
                        value_202 = _roots.keep(_Vector([value_201], 1))
                        local_t2p_l154_d6377fcd0c_202 = _roots.bind(_Cell(value_202))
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
                    value_204 = _roots.keep(local_t2p_l154_d6377fcd0c_202)
                    value_205 = value_204
                value_206 = _Cell(value_205)
                _stmt_stack[-1].append(value_206)
                value_207 = _Cell("isValidBase64")
                _stmt_stack[-1].append(value_207)
                value_208 = _Cell(True)
                _stmt_stack[-1].append(value_208)
                value_209 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_195, value_197, value_206, value_207, value_208)
                _stmt_stack[-1].append(value_209)
                _roots.operands[0].append(value_209)
                return value_209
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
                value_210 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_210)
                return value_210
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_929d927bb5 = False
def fn____npm_cache_packages_e149b34141797f1bdf_929d927bb5(state, local_t2p_l465_674f3ec0aa_0, local_t2p_l466_b2a921a891_1, local_t2p_l467_77efe3b9a4_2, local_t2p_l468_2160f67ed6_3, local_t2p_l469_aa49a37ac2_4, local_t2p_l470_0dc2b312c2_5, local_t2p_l471_c83676c4ec_6):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_929d927bb5"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_929d927bb5, unit_232313f05355, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_571c9e1ba29a, unit_73e301235121, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_929d927bb5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_2 as unit_571c9e1ba29a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_929d927bb5 = True
    with state._heap.frame(state, (local_t2p_l465_674f3ec0aa_0, local_t2p_l466_b2a921a891_1, local_t2p_l467_77efe3b9a4_2, local_t2p_l468_2160f67ed6_3, local_t2p_l469_aa49a37ac2_4, local_t2p_l470_0dc2b312c2_5, local_t2p_l471_c83676c4ec_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = _Cell("matches")
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(False)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_8, value_9)
                _stmt_stack[-1].append(value_10)
                local_t2p_l472_0e053d156a_10 = _roots.bind(_Cell(value_10))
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
                value_12 = local_t2p_l472_0e053d156a_10.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                with _roots.heap.scope_context:
                    try:
                        value_14 = _Vector([], 0)
                        local_t2p_l473_c953517ffb_14 = _roots.bind(_Cell(value_14))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_16 = _roots.keep(local_t2p_l473_c953517ffb_14)
                    value_17 = value_16
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_13, value_20)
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
                        value_22 = _Cell("i")
                        _stmt_stack[-1].append(value_22)
                        value_23 = _Cell(True)
                        _stmt_stack[-1].append(value_23)
                        value_24 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_22, value_23)
                        _stmt_stack[-1].append(value_24)
                        local_t2p_l474_1c07885d0b_24 = _roots.bind(_Cell(value_24))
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
                        value_26 = local_t2p_l474_1c07885d0b_24.get()
                        _stmt_stack[-1].append(value_26)
                        value_27 = _Cell(value_26)
                        _stmt_stack[-1].append(value_27)
                        value_28 = 0.0
                        value_29 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_28,))
                        _stmt_stack[-1].append(value_29)
                        value_30 = _Cell(value_29)
                        _stmt_stack[-1].append(value_30)
                        value_31 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_27, value_30)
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
                        value_32 = local_t2p_l474_1c07885d0b_24.get()
                        _stmt_stack[-1].append(value_32)
                        value_33 = _Cell(value_32)
                        _stmt_stack[-1].append(value_33)
                        value_34 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncNextIterationCell_f1a781de00(state, value_33)
                        _stmt_stack[-1].append(value_34)
                        local_t2p_l474_1c07885d0b_24.value = value_34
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
                        while True:
                            _stmt_stack.append([])
                            try:
                                value_35 = local_t2p_l474_1c07885d0b_24.get()
                                _stmt_stack[-1].append(value_35)
                                value_36 = _Cell(value_35)
                                _stmt_stack[-1].append(value_36)
                                value_37 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_36)
                                _stmt_stack[-1].append(value_37)
                                value_38 = _Cell(value_37)
                                _stmt_stack[-1].append(value_38)
                                value_39 = local_t2p_l468_2160f67ed6_3.get()
                                _stmt_stack[-1].append(value_39)
                                value_40 = _Cell(value_39)
                                _stmt_stack[-1].append(value_40)
                                value_41 = _Cell("length")
                                _stmt_stack[-1].append(value_41)
                                value_42 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_40, value_41)
                                _stmt_stack[-1].append(value_42)
                                value_43 = _Cell(value_42)
                                _stmt_stack[-1].append(value_43)
                                value_44 = _Cell("Lt")
                                _stmt_stack[-1].append(value_44)
                                value_45 = unit_232313f05355.fn_t2p_rt_core_ts_jsRelational_367694____976b4adf7a(state, value_38, value_43, value_44)
                                value_46 = value_45
                                value_47 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_46,))
                                _stmt_stack[-1].append(value_47)
                                value_48 = _Cell(value_47)
                                _stmt_stack[-1].append(value_48)
                                value_49 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_48)
                                value_50 = value_49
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
                            if not value_50:
                                break
                            try:
                                with _roots.heap.statement_context:
                                    value_51 = local_t2p_l468_2160f67ed6_3.get()
                                    _stmt_stack[-1].append(value_51)
                                    value_52 = _Cell(value_51)
                                    _stmt_stack[-1].append(value_52)
                                    value_53 = local_t2p_l474_1c07885d0b_24.get()
                                    _stmt_stack[-1].append(value_53)
                                    value_54 = _Cell(value_53)
                                    _stmt_stack[-1].append(value_54)
                                    value_55 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_54)
                                    _stmt_stack[-1].append(value_55)
                                    value_56 = _Cell(value_55)
                                    _stmt_stack[-1].append(value_56)
                                    value_57 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_52, value_56)
                                    _stmt_stack[-1].append(value_57)
                                    value_58 = _Cell(value_57)
                                    _stmt_stack[-1].append(value_58)
                                    value_59 = _Cell("issues")
                                    _stmt_stack[-1].append(value_59)
                                    value_60 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_58, value_59)
                                    _stmt_stack[-1].append(value_60)
                                    value_61 = _Cell(value_60)
                                    _stmt_stack[-1].append(value_61)
                                    value_62 = _Cell("length")
                                    _stmt_stack[-1].append(value_62)
                                    value_63 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_61, value_62)
                                    _stmt_stack[-1].append(value_63)
                                    value_64 = _Cell(value_63)
                                    _stmt_stack[-1].append(value_64)
                                    value_65 = 0.0
                                    value_66 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_65,))
                                    _stmt_stack[-1].append(value_66)
                                    value_67 = _Cell(value_66)
                                    _stmt_stack[-1].append(value_67)
                                    value_68 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_64, value_67)
                                    value_69 = value_68
                                    value_70 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_69,))
                                    _stmt_stack[-1].append(value_70)
                                    value_71 = _Cell(value_70)
                                    _stmt_stack[-1].append(value_71)
                                    value_72 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_71)
                                    if value_72:
                                        def value_73():
                                            with _roots.heap.statement_context:
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_74 = local_t2p_l472_0e053d156a_10.get()
                                                        _stmt_stack[-1].append(value_74)
                                                        value_75 = _Cell(value_74)
                                                        _stmt_stack[-1].append(value_75)
                                                        value_76 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_75)
                                                        _stmt_stack[-1].append(value_76)
                                                        local_t2p_l475_7e914a0058_76 = value_76
                                                        _roots.scopes[-1].append(local_t2p_l475_7e914a0058_76)
                                                    with _roots.heap.statement_context:
                                                        value_78 = local_t2p_l475_7e914a0058_76
                                                        value_79 = _Cell(value_78)
                                                        _stmt_stack[-1].append(value_79)
                                                        value_80 = "push"
                                                        value_81 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_80,))
                                                        _stmt_stack[-1].append(value_81)
                                                        value_82 = _Cell(value_81)
                                                        _stmt_stack[-1].append(value_82)
                                                        value_83 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_79, value_82)
                                                        _stmt_stack[-1].append(value_83)
                                                        local_t2p_l476_ffeb3cef7b_83 = value_83
                                                        _roots.scopes[-1].append(local_t2p_l476_ffeb3cef7b_83)
                                                    with _roots.heap.statement_context:
                                                        value_85 = local_t2p_l475_7e914a0058_76
                                                        value_86 = _Cell(value_85)
                                                        _stmt_stack[-1].append(value_86)
                                                        value_87 = local_t2p_l476_ffeb3cef7b_83
                                                        value_88 = _Cell(value_87)
                                                        _stmt_stack[-1].append(value_88)
                                                        value_89 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_86, value_88)
                                                        _stmt_stack[-1].append(value_89)
                                                        local_t2p_l477_c38470c0d3_89 = value_89
                                                        _roots.scopes[-1].append(local_t2p_l477_c38470c0d3_89)
                                                    value_91 = local_t2p_l477_c38470c0d3_89
                                                    value_92 = _Cell(value_91)
                                                    _stmt_stack[-1].append(value_92)
                                                    value_93 = local_t2p_l475_7e914a0058_76
                                                    value_94 = _Cell(value_93)
                                                    _stmt_stack[-1].append(value_94)
                                                    value_95 = local_t2p_l476_ffeb3cef7b_83
                                                    value_96 = _Cell(value_95)
                                                    _stmt_stack[-1].append(value_96)
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            value_97 = local_t2p_l474_1c07885d0b_24.get()
                                                            _stmt_stack[-1].append(value_97)
                                                            value_98 = _Cell(value_97)
                                                            _stmt_stack[-1].append(value_98)
                                                            value_99 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_98)
                                                            _stmt_stack[-1].append(value_99)
                                                            value_100 = _Cell(value_99)
                                                            _stmt_stack[-1].append(value_100)
                                                            value_101 = _roots.keep(_Vector([value_100], 1))
                                                            local_t2p_l478_ae37251f97_101 = _roots.bind(_Cell(value_101))
                                                        value_103 = _roots.keep(local_t2p_l478_ae37251f97_101)
                                                        value_104 = value_103
                                                    value_105 = _Cell(value_104)
                                                    _stmt_stack[-1].append(value_105)
                                                    value_106 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_92, value_94, value_96, value_105)
                                                    _stmt_stack[-1].append(value_106)
                                                    value_107 = value_106
                                        value_73()
                                    else:
                                        pass
                            except _Continue:
                                pass
                            except _Break:
                                break
                            try:
                                _stmt_stack.append([])
                                try:
                                    value_108 = local_t2p_l474_1c07885d0b_24.get()
                                    _stmt_stack[-1].append(value_108)
                                    value_109 = _Cell(value_108)
                                    _stmt_stack[-1].append(value_109)
                                    value_110 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncNextIterationCell_f1a781de00(state, value_109)
                                    _stmt_stack[-1].append(value_110)
                                    local_t2p_l474_1c07885d0b_24.value = value_110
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
                                            value_111 = local_t2p_l474_1c07885d0b_24.get()
                                            _stmt_stack[-1].append(value_111)
                                            value_112 = _Cell(value_111)
                                            _stmt_stack[-1].append(value_112)
                                            value_113 = _Cell("i")
                                            _stmt_stack[-1].append(value_113)
                                            value_114 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_112, value_113)
                                            _stmt_stack[-1].append(value_114)
                                            value_115 = _Cell(value_114)
                                            _stmt_stack[-1].append(value_115)
                                            value_116 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsToNumeric_155641____364f041e44(state, value_115)
                                            _stmt_stack[-1].append(value_116)
                                            local_t2p_l479_05409d6a8c_116 = value_116
                                            _roots.scopes[-1].append(local_t2p_l479_05409d6a8c_116)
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
                                            value_118 = local_t2p_l479_05409d6a8c_116
                                            value_119 = _Cell(value_118)
                                            _stmt_stack[-1].append(value_119)
                                            value_120 = _Cell(1.0)
                                            _stmt_stack[-1].append(value_120)
                                            value_121 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsNumericStep_156836____94fb08fec5(state, value_119, value_120)
                                            _stmt_stack[-1].append(value_121)
                                            local_t2p_l480_3616a0eccc_121 = value_121
                                            _roots.scopes[-1].append(local_t2p_l480_3616a0eccc_121)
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
                                            value_123 = local_t2p_l474_1c07885d0b_24.get()
                                            _stmt_stack[-1].append(value_123)
                                            value_124 = _Cell(value_123)
                                            _stmt_stack[-1].append(value_124)
                                            value_125 = local_t2p_l480_3616a0eccc_121
                                            value_126 = _Cell(value_125)
                                            _stmt_stack[-1].append(value_126)
                                            value_127 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_124, value_126)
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
                                        value_128 = local_t2p_l479_05409d6a8c_116
                                        value_129 = value_128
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
                                continue
                            except _Break:
                                break
            _stmt_stack.append([])
            try:
                value_130 = local_t2p_l472_0e053d156a_10.get()
                _stmt_stack[-1].append(value_130)
                value_131 = _Cell(value_130)
                _stmt_stack[-1].append(value_131)
                value_132 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_131)
                _stmt_stack[-1].append(value_132)
                value_133 = _Cell(value_132)
                _stmt_stack[-1].append(value_133)
                value_134 = _Cell("length")
                _stmt_stack[-1].append(value_134)
                value_135 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_133, value_134)
                _stmt_stack[-1].append(value_135)
                value_136 = _Cell(value_135)
                _stmt_stack[-1].append(value_136)
                value_137 = 1.0
                value_138 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_137,))
                _stmt_stack[-1].append(value_138)
                value_139 = _Cell(value_138)
                _stmt_stack[-1].append(value_139)
                value_140 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_136, value_139)
                value_141 = value_140
                value_142 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_141,))
                _stmt_stack[-1].append(value_142)
                value_143 = _Cell(value_142)
                _stmt_stack[-1].append(value_143)
                value_144 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_143)
                if value_144:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_145 = local_t2p_l469_aa49a37ac2_4.get()
                                local_t2p_l481_b96326ab50_145 = value_145
                                _roots.scopes[-1].append(local_t2p_l481_b96326ab50_145)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            try:
                                value_147 = "value"
                                value_148 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_147,))
                                local_t2p_l482_951451dd01_148 = value_148
                                _roots.scopes[-1].append(local_t2p_l482_951451dd01_148)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_150 = local_t2p_l468_2160f67ed6_3.get()
                                    _stmt_stack[-1].append(value_150)
                                    value_151 = _Cell(value_150)
                                    _stmt_stack[-1].append(value_151)
                                    value_152 = local_t2p_l472_0e053d156a_10.get()
                                    _stmt_stack[-1].append(value_152)
                                    value_153 = _Cell(value_152)
                                    _stmt_stack[-1].append(value_153)
                                    value_154 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_153)
                                    _stmt_stack[-1].append(value_154)
                                    value_155 = _Cell(value_154)
                                    _stmt_stack[-1].append(value_155)
                                    value_156 = 0.0
                                    value_157 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_156,))
                                    _stmt_stack[-1].append(value_157)
                                    value_158 = _Cell(value_157)
                                    _stmt_stack[-1].append(value_158)
                                    value_159 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_155, value_158)
                                    _stmt_stack[-1].append(value_159)
                                    value_160 = _Cell(value_159)
                                    _stmt_stack[-1].append(value_160)
                                    value_161 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_151, value_160)
                                    _stmt_stack[-1].append(value_161)
                                    value_162 = _Cell(value_161)
                                    _stmt_stack[-1].append(value_162)
                                    value_163 = _Cell("value")
                                    _stmt_stack[-1].append(value_163)
                                    value_164 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_162, value_163)
                                    _stmt_stack[-1].append(value_164)
                                    local_t2p_l483_22f2ebc3d5_164 = value_164
                                    _roots.scopes[-1].append(local_t2p_l483_22f2ebc3d5_164)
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
                                    value_166 = local_t2p_l481_b96326ab50_145
                                    value_167 = _Cell(value_166)
                                    _stmt_stack[-1].append(value_167)
                                    value_168 = local_t2p_l482_951451dd01_148
                                    value_169 = _Cell(value_168)
                                    _stmt_stack[-1].append(value_169)
                                    value_170 = local_t2p_l483_22f2ebc3d5_164
                                    value_171 = _Cell(value_170)
                                    _stmt_stack[-1].append(value_171)
                                    value_172 = _Cell(True)
                                    _stmt_stack[-1].append(value_172)
                                    value_173 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_167, value_169, value_171, value_172)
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
                                value_174 = local_t2p_l483_22f2ebc3d5_164
                                value_175 = value_174
                            value_176 = _roots.keep(value_175)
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
                        value_177 = local_t2p_l469_aa49a37ac2_4.get()
                        _roots.operands[0].append(value_177)
                        return value_177
                    finally:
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
            with _roots.heap.statement_context:
                value_178 = local_t2p_l472_0e053d156a_10.get()
                _stmt_stack[-1].append(value_178)
                value_179 = _Cell(value_178)
                _stmt_stack[-1].append(value_179)
                value_180 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_179)
                _stmt_stack[-1].append(value_180)
                value_181 = _Cell(value_180)
                _stmt_stack[-1].append(value_181)
                value_182 = _Cell("length")
                _stmt_stack[-1].append(value_182)
                value_183 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_181, value_182)
                _stmt_stack[-1].append(value_183)
                value_184 = _Cell(value_183)
                _stmt_stack[-1].append(value_184)
                value_185 = 0.0
                value_186 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_185,))
                _stmt_stack[-1].append(value_186)
                value_187 = _Cell(value_186)
                _stmt_stack[-1].append(value_187)
                value_188 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_184, value_187)
                value_189 = value_188
                value_190 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_189,))
                _stmt_stack[-1].append(value_190)
                value_191 = _Cell(value_190)
                _stmt_stack[-1].append(value_191)
                value_192 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_191)
                if value_192:
                    with _roots.heap.statement_context:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_193 = local_t2p_l469_aa49a37ac2_4.get()
                                _stmt_stack[-1].append(value_193)
                                value_194 = _Cell(value_193)
                                _stmt_stack[-1].append(value_194)
                                value_195 = _Cell("issues")
                                _stmt_stack[-1].append(value_195)
                                value_196 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_194, value_195)
                                _stmt_stack[-1].append(value_196)
                                local_t2p_l484_6f79ce13b2_196 = value_196
                                _roots.scopes[-1].append(local_t2p_l484_6f79ce13b2_196)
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
                                value_198 = local_t2p_l484_6f79ce13b2_196
                                value_199 = _Cell(value_198)
                                _stmt_stack[-1].append(value_199)
                                value_200 = "push"
                                value_201 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_200,))
                                _stmt_stack[-1].append(value_201)
                                value_202 = _Cell(value_201)
                                _stmt_stack[-1].append(value_202)
                                value_203 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_199, value_202)
                                _stmt_stack[-1].append(value_203)
                                local_t2p_l485_5c45851d91_203 = value_203
                                _roots.scopes[-1].append(local_t2p_l485_5c45851d91_203)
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
                                value_205 = local_t2p_l484_6f79ce13b2_196
                                value_206 = _Cell(value_205)
                                _stmt_stack[-1].append(value_206)
                                value_207 = local_t2p_l485_5c45851d91_203
                                value_208 = _Cell(value_207)
                                _stmt_stack[-1].append(value_208)
                                value_209 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_206, value_208)
                                _stmt_stack[-1].append(value_209)
                                local_t2p_l486_cac44bebe9_209 = value_209
                                _roots.scopes[-1].append(local_t2p_l486_cac44bebe9_209)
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
                            value_211 = local_t2p_l486_cac44bebe9_209
                            value_212 = _Cell(value_211)
                            _stmt_stack[-1].append(value_212)
                            value_213 = local_t2p_l484_6f79ce13b2_196
                            value_214 = _Cell(value_213)
                            _stmt_stack[-1].append(value_214)
                            value_215 = local_t2p_l485_5c45851d91_203
                            value_216 = _Cell(value_215)
                            _stmt_stack[-1].append(value_216)
                            with _roots.heap.scope_context:
                                with _roots.heap.statement_context:
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_217 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                            _stmt_stack[-1].append(value_217)
                                            local_t2p_l487_b0a398fc1c_217 = value_217
                                            _roots.scopes[-1].append(local_t2p_l487_b0a398fc1c_217)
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
                                            value_219 = local_t2p_l487_b0a398fc1c_217
                                            value_220 = _Cell(value_219)
                                            _stmt_stack[-1].append(value_220)
                                            value_221 = _Cell("code")
                                            _stmt_stack[-1].append(value_221)
                                            value_222 = "invalid_union"
                                            value_223 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_222,))
                                            _stmt_stack[-1].append(value_223)
                                            value_224 = _Cell(value_223)
                                            _stmt_stack[-1].append(value_224)
                                            value_225 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_220, value_221, value_224)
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
                                            value_226 = local_t2p_l487_b0a398fc1c_217
                                            value_227 = _Cell(value_226)
                                            _stmt_stack[-1].append(value_227)
                                            value_228 = _Cell("input")
                                            _stmt_stack[-1].append(value_228)
                                            value_229 = local_t2p_l469_aa49a37ac2_4.get()
                                            _stmt_stack[-1].append(value_229)
                                            value_230 = _Cell(value_229)
                                            _stmt_stack[-1].append(value_230)
                                            value_231 = _Cell("value")
                                            _stmt_stack[-1].append(value_231)
                                            value_232 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_230, value_231)
                                            _stmt_stack[-1].append(value_232)
                                            value_233 = _Cell(value_232)
                                            _stmt_stack[-1].append(value_233)
                                            value_234 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_227, value_228, value_233)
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
                                            value_235 = local_t2p_l487_b0a398fc1c_217
                                            value_236 = _Cell(value_235)
                                            _stmt_stack[-1].append(value_236)
                                            value_237 = _Cell("inst")
                                            _stmt_stack[-1].append(value_237)
                                            value_238 = local_t2p_l470_0dc2b312c2_5.get()
                                            _stmt_stack[-1].append(value_238)
                                            value_239 = _Cell(value_238)
                                            _stmt_stack[-1].append(value_239)
                                            value_240 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_236, value_237, value_239)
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
                                            value_241 = local_t2p_l487_b0a398fc1c_217
                                            value_242 = _Cell(value_241)
                                            _stmt_stack[-1].append(value_242)
                                            value_243 = _Cell("errors")
                                            _stmt_stack[-1].append(value_243)
                                            def value_244():
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_245 = local_t2p_l468_2160f67ed6_3.get()
                                                        local_t2p_l488_78b76163f2_245 = value_245
                                                        _roots.scopes[-1].append(local_t2p_l488_78b76163f2_245)
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    with _roots.heap.statement_context:
                                                        value_247 = local_t2p_l488_78b76163f2_245
                                                        value_248 = _Cell(value_247)
                                                        _stmt_stack[-1].append(value_248)
                                                        value_249 = "map"
                                                        value_250 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_249,))
                                                        _stmt_stack[-1].append(value_250)
                                                        value_251 = _Cell(value_250)
                                                        _stmt_stack[-1].append(value_251)
                                                        value_252 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_248, value_251)
                                                        _stmt_stack[-1].append(value_252)
                                                        local_t2p_l489_42336b02b8_252 = value_252
                                                        _roots.scopes[-1].append(local_t2p_l489_42336b02b8_252)
                                                    with _roots.heap.statement_context:
                                                        value_254 = local_t2p_l488_78b76163f2_245
                                                        value_255 = _Cell(value_254)
                                                        _stmt_stack[-1].append(value_255)
                                                        value_256 = local_t2p_l489_42336b02b8_252
                                                        value_257 = _Cell(value_256)
                                                        _stmt_stack[-1].append(value_257)
                                                        value_258 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_255, value_257)
                                                        _stmt_stack[-1].append(value_258)
                                                        local_t2p_l490_58e23165ad_258 = value_258
                                                        _roots.scopes[-1].append(local_t2p_l490_58e23165ad_258)
                                                    value_260 = local_t2p_l490_58e23165ad_258
                                                    value_261 = _Cell(value_260)
                                                    _stmt_stack[-1].append(value_261)
                                                    value_262 = local_t2p_l488_78b76163f2_245
                                                    value_263 = _Cell(value_262)
                                                    _stmt_stack[-1].append(value_263)
                                                    value_264 = local_t2p_l489_42336b02b8_252
                                                    value_265 = _Cell(value_264)
                                                    _stmt_stack[-1].append(value_265)
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            value_266 = _Cell("")
                                                            _stmt_stack[-1].append(value_266)
                                                            value_267 = _Cell(1.0)
                                                            _stmt_stack[-1].append(value_267)
                                                            value_268 = _Cell("(result) => result.issues.map((iss) => util.finalizeIssue(iss, ctx, core.config()))")
                                                            _stmt_stack[-1].append(value_268)
                                                            value_269 = _Cell(False)
                                                            _stmt_stack[-1].append(value_269)
                                                            value_270 = _Cell(True)
                                                            _stmt_stack[-1].append(value_270)
                                                            value_271 = local_t2p_l471_c83676c4ec_6.get()
                                                            _stmt_stack[-1].append(value_271)
                                                            value_272 = _Cell(value_271)
                                                            _stmt_stack[-1].append(value_272)
                                                            def value_273(capture0):
                                                                def invoke(argument1, argument2, argument3, argument4):
                                                                    return unit_571c9e1ba29a.fn____npm_cache_packages_e149b34141797f1bdf_90397a65ad(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                                                def clone():
                                                                    value_274 = capture0.get()
                                                                    value_275 = _storage._copy_e18b50ad06c684(value_274, True)
                                                                    value_276 = _Cell(value_275)
                                                                    return value_273(value_276)
                                                                return _Function(unit_571c9e1ba29a.fn____npm_cache_packages_e149b34141797f1bdf_90397a65ad, invoke, clone, state._function_code(unit_571c9e1ba29a.fn____npm_cache_packages_e149b34141797f1bdf_90397a65ad), (state, capture0,))
                                                            value_277 = _roots.keep(value_273(value_272))
                                                            value_278 = _Cell(value_277)
                                                            _stmt_stack[-1].append(value_278)
                                                            value_279 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_266, value_267, value_268, value_269, value_270, value_278)
                                                            _stmt_stack[-1].append(value_279)
                                                            value_280 = _Cell(value_279)
                                                            _stmt_stack[-1].append(value_280)
                                                            value_281 = _roots.keep(_Vector([value_280], 1))
                                                            local_t2p_l491_126243e8fb_281 = _roots.bind(_Cell(value_281))
                                                        value_283 = _roots.keep(local_t2p_l491_126243e8fb_281)
                                                        value_284 = value_283
                                                    value_285 = _Cell(value_284)
                                                    _stmt_stack[-1].append(value_285)
                                                    value_286 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_261, value_263, value_265, value_285)
                                                    _stmt_stack[-1].append(value_286)
                                                    value_287 = value_286
                                                return value_287
                                            value_288 = _roots.keep(value_244())
                                            value_289 = _Cell(value_288)
                                            _stmt_stack[-1].append(value_289)
                                            value_290 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_242, value_243, value_289)
                                        value_291 = local_t2p_l487_b0a398fc1c_217
                                        value_292 = value_291
                                    value_293 = _Cell(value_292)
                                    _stmt_stack[-1].append(value_293)
                                    value_294 = _roots.keep(_Vector([value_293], 1))
                                    local_t2p_l492_e3178678e3_294 = _roots.bind(_Cell(value_294))
                                value_296 = _roots.keep(local_t2p_l492_e3178678e3_294)
                                value_297 = value_296
                            value_298 = _Cell(value_297)
                            _stmt_stack[-1].append(value_298)
                            value_299 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_212, value_214, value_216, value_298)
                            _stmt_stack[-1].append(value_299)
                            value_300 = value_299
                else:
                    with _roots.heap.statement_context:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_301 = local_t2p_l469_aa49a37ac2_4.get()
                                _stmt_stack[-1].append(value_301)
                                value_302 = _Cell(value_301)
                                _stmt_stack[-1].append(value_302)
                                value_303 = _Cell("issues")
                                _stmt_stack[-1].append(value_303)
                                value_304 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_302, value_303)
                                _stmt_stack[-1].append(value_304)
                                local_t2p_l493_fa8f39ed4f_304 = value_304
                                _roots.scopes[-1].append(local_t2p_l493_fa8f39ed4f_304)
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
                                value_306 = local_t2p_l493_fa8f39ed4f_304
                                value_307 = _Cell(value_306)
                                _stmt_stack[-1].append(value_307)
                                value_308 = "push"
                                value_309 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_308,))
                                _stmt_stack[-1].append(value_309)
                                value_310 = _Cell(value_309)
                                _stmt_stack[-1].append(value_310)
                                value_311 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_307, value_310)
                                _stmt_stack[-1].append(value_311)
                                local_t2p_l494_ab787e6efb_311 = value_311
                                _roots.scopes[-1].append(local_t2p_l494_ab787e6efb_311)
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
                                value_313 = local_t2p_l493_fa8f39ed4f_304
                                value_314 = _Cell(value_313)
                                _stmt_stack[-1].append(value_314)
                                value_315 = local_t2p_l494_ab787e6efb_311
                                value_316 = _Cell(value_315)
                                _stmt_stack[-1].append(value_316)
                                value_317 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_314, value_316)
                                _stmt_stack[-1].append(value_317)
                                local_t2p_l495_67f356c5ec_317 = value_317
                                _roots.scopes[-1].append(local_t2p_l495_67f356c5ec_317)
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
                            value_319 = local_t2p_l495_67f356c5ec_317
                            value_320 = _Cell(value_319)
                            _stmt_stack[-1].append(value_320)
                            value_321 = local_t2p_l493_fa8f39ed4f_304
                            value_322 = _Cell(value_321)
                            _stmt_stack[-1].append(value_322)
                            value_323 = local_t2p_l494_ab787e6efb_311
                            value_324 = _Cell(value_323)
                            _stmt_stack[-1].append(value_324)
                            with _roots.heap.scope_context:
                                with _roots.heap.statement_context:
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_325 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                            _stmt_stack[-1].append(value_325)
                                            local_t2p_l496_5b2a6fdfe1_325 = value_325
                                            _roots.scopes[-1].append(local_t2p_l496_5b2a6fdfe1_325)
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
                                            value_327 = local_t2p_l496_5b2a6fdfe1_325
                                            value_328 = _Cell(value_327)
                                            _stmt_stack[-1].append(value_328)
                                            value_329 = _Cell("code")
                                            _stmt_stack[-1].append(value_329)
                                            value_330 = "invalid_union"
                                            value_331 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_330,))
                                            _stmt_stack[-1].append(value_331)
                                            value_332 = _Cell(value_331)
                                            _stmt_stack[-1].append(value_332)
                                            value_333 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_328, value_329, value_332)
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
                                            value_334 = local_t2p_l496_5b2a6fdfe1_325
                                            value_335 = _Cell(value_334)
                                            _stmt_stack[-1].append(value_335)
                                            value_336 = _Cell("input")
                                            _stmt_stack[-1].append(value_336)
                                            value_337 = local_t2p_l469_aa49a37ac2_4.get()
                                            _stmt_stack[-1].append(value_337)
                                            value_338 = _Cell(value_337)
                                            _stmt_stack[-1].append(value_338)
                                            value_339 = _Cell("value")
                                            _stmt_stack[-1].append(value_339)
                                            value_340 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_338, value_339)
                                            _stmt_stack[-1].append(value_340)
                                            value_341 = _Cell(value_340)
                                            _stmt_stack[-1].append(value_341)
                                            value_342 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_335, value_336, value_341)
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
                                            value_343 = local_t2p_l496_5b2a6fdfe1_325
                                            value_344 = _Cell(value_343)
                                            _stmt_stack[-1].append(value_344)
                                            value_345 = _Cell("inst")
                                            _stmt_stack[-1].append(value_345)
                                            value_346 = local_t2p_l470_0dc2b312c2_5.get()
                                            _stmt_stack[-1].append(value_346)
                                            value_347 = _Cell(value_346)
                                            _stmt_stack[-1].append(value_347)
                                            value_348 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_344, value_345, value_347)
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
                                            value_349 = local_t2p_l496_5b2a6fdfe1_325
                                            value_350 = _Cell(value_349)
                                            _stmt_stack[-1].append(value_350)
                                            value_351 = _Cell("errors")
                                            _stmt_stack[-1].append(value_351)
                                            def value_352():
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_353 = _Vector([], 0)
                                                        local_t2p_l497_ae6655a79d_353 = _roots.bind(_Cell(value_353))
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    value_355 = _roots.keep(local_t2p_l497_ae6655a79d_353)
                                                    value_356 = value_355
                                                return value_356
                                            value_357 = _roots.keep(value_352())
                                            value_358 = _Cell(value_357)
                                            _stmt_stack[-1].append(value_358)
                                            value_359 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_358)
                                            _stmt_stack[-1].append(value_359)
                                            value_360 = _Cell(value_359)
                                            _stmt_stack[-1].append(value_360)
                                            value_361 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_350, value_351, value_360)
                                        _stmt_stack.append([])
                                        try:
                                            value_362 = local_t2p_l496_5b2a6fdfe1_325
                                            value_363 = _Cell(value_362)
                                            _stmt_stack[-1].append(value_363)
                                            value_364 = _Cell("inclusive")
                                            _stmt_stack[-1].append(value_364)
                                            value_365 = False
                                            value_366 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_365,))
                                            _stmt_stack[-1].append(value_366)
                                            value_367 = _Cell(value_366)
                                            _stmt_stack[-1].append(value_367)
                                            value_368 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_363, value_364, value_367)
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
                                            value_369 = local_t2p_l496_5b2a6fdfe1_325
                                            value_370 = _Cell(value_369)
                                            _stmt_stack[-1].append(value_370)
                                            value_371 = _Cell("matches")
                                            _stmt_stack[-1].append(value_371)
                                            value_372 = local_t2p_l472_0e053d156a_10.get()
                                            _stmt_stack[-1].append(value_372)
                                            value_373 = _Cell(value_372)
                                            _stmt_stack[-1].append(value_373)
                                            value_374 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_373)
                                            _stmt_stack[-1].append(value_374)
                                            value_375 = _Cell(value_374)
                                            _stmt_stack[-1].append(value_375)
                                            value_376 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_370, value_371, value_375)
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
                                        value_377 = local_t2p_l496_5b2a6fdfe1_325
                                        value_378 = value_377
                                    value_379 = _Cell(value_378)
                                    _stmt_stack[-1].append(value_379)
                                    value_380 = _roots.keep(_Vector([value_379], 1))
                                    local_t2p_l498_469f77a78e_380 = _roots.bind(_Cell(value_380))
                                value_382 = _roots.keep(local_t2p_l498_469f77a78e_380)
                                value_383 = value_382
                            value_384 = _Cell(value_383)
                            _stmt_stack[-1].append(value_384)
                            value_385 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_320, value_322, value_324, value_384)
                            _stmt_stack[-1].append(value_385)
                            value_386 = value_385
            try:
                value_387 = local_t2p_l469_aa49a37ac2_4.get()
                _roots.operands[0].append(value_387)
                return value_387
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_388 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_388)
                return value_388
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_8b069dc20c = False
def fn____npm_cache_packages_e149b34141797f1bdf_8b069dc20c(state, local_t2p_l975_343ca477a0_0, local_t2p_l976_f1addb610b_1, local_t2p_l977_5ddcbbd744_2, local_t2p_l978_83591d0c96_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_8b069dc20c"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_8b069dc20c, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_8b069dc20c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_8b069dc20c = True
    with state._heap.frame(state, (local_t2p_l975_343ca477a0_0, local_t2p_l976_f1addb610b_1, local_t2p_l977_5ddcbbd744_2, local_t2p_l978_83591d0c96_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l978_83591d0c96_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell("memo")
                _stmt_stack[-1].append(value_7)
                value_8 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_6, value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_9)
                value_11 = not (value_10)
                value_12 = value_11
                value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_12,))
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_14)
                if value_15:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_16 = local_t2p_l978_83591d0c96_3.get()
                                local_t2p_l979_34bd622c05_16 = value_16
                                _roots.scopes[-1].append(local_t2p_l979_34bd622c05_16)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            try:
                                value_18 = "value"
                                value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_18,))
                                local_t2p_l980_a8ab78fe8b_19 = value_19
                                _roots.scopes[-1].append(local_t2p_l980_a8ab78fe8b_19)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_21 = _Cell("Object")
                                            _stmt_stack[-1].append(value_21)
                                            value_22 = _Cell(True)
                                            _stmt_stack[-1].append(value_22)
                                            value_23 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_21, value_22)
                                            _stmt_stack[-1].append(value_23)
                                            local_t2p_l981_fdcc19d9fb_23 = value_23
                                            _roots.scopes[-1].append(local_t2p_l981_fdcc19d9fb_23)
                                        with _roots.heap.statement_context:
                                            value_25 = local_t2p_l981_fdcc19d9fb_23
                                            value_26 = _Cell(value_25)
                                            _stmt_stack[-1].append(value_26)
                                            value_27 = "freeze"
                                            value_28 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_27,))
                                            _stmt_stack[-1].append(value_28)
                                            value_29 = _Cell(value_28)
                                            _stmt_stack[-1].append(value_29)
                                            value_30 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_26, value_29)
                                            _stmt_stack[-1].append(value_30)
                                            local_t2p_l982_9f3ce3e41f_30 = value_30
                                            _roots.scopes[-1].append(local_t2p_l982_9f3ce3e41f_30)
                                        with _roots.heap.statement_context:
                                            value_32 = local_t2p_l981_fdcc19d9fb_23
                                            value_33 = _Cell(value_32)
                                            _stmt_stack[-1].append(value_33)
                                            value_34 = local_t2p_l982_9f3ce3e41f_30
                                            value_35 = _Cell(value_34)
                                            _stmt_stack[-1].append(value_35)
                                            value_36 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_33, value_35)
                                            _stmt_stack[-1].append(value_36)
                                            local_t2p_l983_a39571ced0_36 = value_36
                                            _roots.scopes[-1].append(local_t2p_l983_a39571ced0_36)
                                        value_38 = local_t2p_l983_a39571ced0_36
                                        value_39 = _Cell(value_38)
                                        _stmt_stack[-1].append(value_39)
                                        value_40 = local_t2p_l981_fdcc19d9fb_23
                                        value_41 = _Cell(value_40)
                                        _stmt_stack[-1].append(value_41)
                                        value_42 = local_t2p_l982_9f3ce3e41f_30
                                        value_43 = _Cell(value_42)
                                        _stmt_stack[-1].append(value_43)
                                        def value_44():
                                            with _roots.heap.scope_context:
                                                with _roots.heap.statement_context:
                                                    value_45 = local_t2p_l978_83591d0c96_3.get()
                                                    _stmt_stack[-1].append(value_45)
                                                    value_46 = _Cell(value_45)
                                                    _stmt_stack[-1].append(value_46)
                                                    value_47 = _Cell("value")
                                                    _stmt_stack[-1].append(value_47)
                                                    value_48 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_46, value_47)
                                                    _stmt_stack[-1].append(value_48)
                                                    value_49 = _Cell(value_48)
                                                    _stmt_stack[-1].append(value_49)
                                                    value_50 = _roots.keep(_Vector([value_49], 1))
                                                    local_t2p_l984_4cbc439eff_50 = _roots.bind(_Cell(value_50))
                                                value_52 = _roots.keep(local_t2p_l984_4cbc439eff_50)
                                                value_53 = value_52
                                            return value_53
                                        value_54 = _roots.keep(value_44())
                                        value_55 = _Cell(value_54)
                                        _stmt_stack[-1].append(value_55)
                                        value_56 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_39, value_41, value_43, value_55)
                                        _stmt_stack[-1].append(value_56)
                                        value_57 = value_56
                                    local_t2p_l985_b7ab385b8e_57 = value_57
                                    _roots.scopes[-1].append(local_t2p_l985_b7ab385b8e_57)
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
                                    value_59 = local_t2p_l979_34bd622c05_16
                                    value_60 = _Cell(value_59)
                                    _stmt_stack[-1].append(value_60)
                                    value_61 = local_t2p_l980_a8ab78fe8b_19
                                    value_62 = _Cell(value_61)
                                    _stmt_stack[-1].append(value_62)
                                    value_63 = local_t2p_l985_b7ab385b8e_57
                                    value_64 = _Cell(value_63)
                                    _stmt_stack[-1].append(value_64)
                                    value_65 = _Cell(True)
                                    _stmt_stack[-1].append(value_65)
                                    value_66 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_60, value_62, value_64, value_65)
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
                                value_67 = local_t2p_l985_b7ab385b8e_57
                                value_68 = value_67
                            value_69 = _roots.keep(value_68)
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
                value_70 = local_t2p_l978_83591d0c96_3.get()
                _roots.operands[0].append(value_70)
                return value_70
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_71 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_71)
                return value_71
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_3a425d3e79 = False
def fn____npm_cache_packages_e149b34141797f1bdf_3a425d3e79(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_3a425d3e79"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_3a425d3e79, unit_53c7f5009b29
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_3a425d3e79:
        from pcc_npm_zod.units.v4.core import versions_39423045f3 as unit_53c7f5009b29
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_3a425d3e79 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_6b839e4cc7.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn____npm_cache_packages_e149b34141797f1bdf_c4373effa3 = False
def fn____npm_cache_packages_e149b34141797f1bdf_c4373effa3(state, local_t2p_l1525_6ce5f32d6a_0, local_t2p_l1526_ae5860fdbb_1, local_t2p_l1527_b5c3df7bb0_2, local_t2p_l1528_573427bb05_3, local_t2p_l1529_2cdfe32e2a_4, local_t2p_l1530_bff00b1b89_5, local_t2p_l1531_b5bcb4915c_6):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_c4373effa3"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_c4373effa3, unit_05c5b9600a1d, unit_232313f05355, unit_27fa1200fdb8, unit_31a6101285ef, unit_4d89f1d7a209, unit_51fda80c043a, unit_5f1acd6a945c, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_b2f09dbb9d56, unit_d79bc5f7d0bd, unit_de618a50001c, unit_eb829ee37b31, unit_f27a6b9cd6f7, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_c4373effa3:
        from pcc_npm_zod.units.v4.core import core_16267fbb1d as unit_05c5b9600a1d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_npm_zod.units.v4.core import util_ddfb7f8cc2 as unit_27fa1200fdb8
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_e as unit_31a6101285ef
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_8 as unit_b2f09dbb9d56
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_c4373effa3 = True
    with state._heap.frame(state, (local_t2p_l1525_6ce5f32d6a_0, local_t2p_l1526_ae5860fdbb_1, local_t2p_l1527_b5c3df7bb0_2, local_t2p_l1528_573427bb05_3, local_t2p_l1529_2cdfe32e2a_4, local_t2p_l1530_bff00b1b89_5, local_t2p_l1531_b5bcb4915c_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = _Cell("isAborted")
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(True)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_8, value_9)
                _stmt_stack[-1].append(value_10)
                local_t2p_l1532_3de3f6f628_10 = _roots.bind(_Cell(value_10))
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
                value_12 = _Cell("asyncResult")
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(True)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                local_t2p_l1533_4e7cc570f9_14 = _roots.bind(_Cell(value_14))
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
                value_16 = local_t2p_l1529_2cdfe32e2a_4.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell("memo")
                _stmt_stack[-1].append(value_18)
                value_19 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_20)
                if value_21:
                    _stmt_stack.append([])
                    try:
                        value_22 = local_t2p_l1529_2cdfe32e2a_4.get()
                        _stmt_stack[-1].append(value_22)
                        raise _Return(value_22)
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
                value_23 = local_t2p_l1532_3de3f6f628_10.get()
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_25 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd.get()
                        _stmt_stack[-1].append(value_25)
                        value_26 = _Cell(value_25)
                        _stmt_stack[-1].append(value_26)
                        value_27 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_26)
                        _stmt_stack[-1].append(value_27)
                        local_t2p_l1534_2f0126af09_27 = value_27
                        _roots.scopes[-1].append(local_t2p_l1534_2f0126af09_27)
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
                        value_29 = local_t2p_l1534_2f0126af09_27
                        value_30 = _Cell(value_29)
                        _stmt_stack[-1].append(value_30)
                        value_31 = "aborted"
                        value_32 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_31,))
                        _stmt_stack[-1].append(value_32)
                        value_33 = _Cell(value_32)
                        _stmt_stack[-1].append(value_33)
                        value_34 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_30, value_33)
                        _stmt_stack[-1].append(value_34)
                        local_t2p_l1535_5856fc5108_34 = value_34
                        _roots.scopes[-1].append(local_t2p_l1535_5856fc5108_34)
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
                        value_36 = local_t2p_l1534_2f0126af09_27
                        value_37 = _Cell(value_36)
                        _stmt_stack[-1].append(value_37)
                        value_38 = local_t2p_l1535_5856fc5108_34
                        value_39 = _Cell(value_38)
                        _stmt_stack[-1].append(value_39)
                        value_40 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_37, value_39)
                        _stmt_stack[-1].append(value_40)
                        local_t2p_l1536_d8bb7059b9_40 = value_40
                        _roots.scopes[-1].append(local_t2p_l1536_d8bb7059b9_40)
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
                    value_42 = local_t2p_l1536_d8bb7059b9_40
                    value_43 = _Cell(value_42)
                    _stmt_stack[-1].append(value_43)
                    value_44 = local_t2p_l1534_2f0126af09_27
                    value_45 = _Cell(value_44)
                    _stmt_stack[-1].append(value_45)
                    value_46 = local_t2p_l1535_5856fc5108_34
                    value_47 = _Cell(value_46)
                    _stmt_stack[-1].append(value_47)
                    with _roots.heap.scope_context:
                        try:
                            value_48 = local_t2p_l1529_2cdfe32e2a_4.get()
                            value_49 = _Cell(value_48)
                            value_50 = _Vector([value_49], 1)
                            local_t2p_l1537_806582c30e_50 = _roots.bind(_Cell(value_50))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_52 = _roots.keep(local_t2p_l1537_806582c30e_50)
                        value_53 = value_52
                    value_54 = _Cell(value_53)
                    _stmt_stack[-1].append(value_54)
                    value_55 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_43, value_45, value_47, value_54)
                    _stmt_stack[-1].append(value_55)
                    value_56 = value_55
                value_57 = _Cell(value_56)
                _stmt_stack[-1].append(value_57)
                value_58 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_24, value_57)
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
                value_59 = local_t2p_l1533_4e7cc570f9_14.get()
                _stmt_stack[-1].append(value_59)
                value_60 = _Cell(value_59)
                _stmt_stack[-1].append(value_60)
                value_61 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_61)
                value_62 = _Cell(value_61)
                _stmt_stack[-1].append(value_62)
                value_63 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_60, value_62)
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
                        value_64 = local_t2p_l1530_bff00b1b89_5.get()
                        _stmt_stack[-1].append(value_64)
                        value_65 = _Cell(value_64)
                        _stmt_stack[-1].append(value_65)
                        value_66 = unit_de618a50001c.fn_t2p_rt_core_ts_jsForOfStart_282654____0e673d8674(state, value_65)
                        _stmt_stack[-1].append(value_66)
                        local_t2p_l1538_ad9b9c5e2f_66 = _roots.bind(_Cell(value_66))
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
                        value_68 = local_t2p_l1538_ad9b9c5e2f_66.get()
                        _stmt_stack[-1].append(value_68)
                        value_69 = _Cell(value_68)
                        _stmt_stack[-1].append(value_69)
                        value_70 = _Cell(0.0)
                        _stmt_stack[-1].append(value_70)
                        value_71 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_69, value_70)
                        local_t2p_l1539_13f4ece946_71 = value_71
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
                        value_73 = None
                        try:
                            try:
                                with _roots.heap.statement_context:
                                    while True:
                                        try:
                                            value_75 = local_t2p_l1539_13f4ece946_71
                                            value_76 = value_75 >= 0.0
                                            value_77 = value_76
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        if not value_77:
                                            break
                                        try:
                                            def value_78():
                                                nonlocal local_t2p_l1539_13f4ece946_71
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_79 = local_t2p_l1538_ad9b9c5e2f_66.get()
                                                        _stmt_stack[-1].append(value_79)
                                                        value_80 = _Cell(value_79)
                                                        _stmt_stack[-1].append(value_80)
                                                        value_81 = local_t2p_l1539_13f4ece946_71
                                                        value_82 = _Cell(value_81)
                                                        _stmt_stack[-1].append(value_82)
                                                        value_83 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForOfAt_287495____d78341d09b(state, value_80, value_82)
                                                        _stmt_stack[-1].append(value_83)
                                                        local_t2p_l1540_6320537a83_83 = value_83
                                                        _roots.scopes[-1].append(local_t2p_l1540_6320537a83_83)
                                                    with _roots.heap.statement_context:
                                                        value_85 = _Cell("currLen")
                                                        _stmt_stack[-1].append(value_85)
                                                        value_86 = _Cell(False)
                                                        _stmt_stack[-1].append(value_86)
                                                        value_87 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_85, value_86)
                                                        _stmt_stack[-1].append(value_87)
                                                        local_t2p_l1541_ba1e5be0e1_87 = _roots.bind(_Cell(value_87))
                                                    with _roots.heap.statement_context:
                                                        value_89 = _Cell("_")
                                                        _stmt_stack[-1].append(value_89)
                                                        value_90 = _Cell(False)
                                                        _stmt_stack[-1].append(value_90)
                                                        value_91 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_89, value_90)
                                                        _stmt_stack[-1].append(value_91)
                                                        local_t2p_l1542_f50184dca6_91 = value_91
                                                        _roots.scopes[-1].append(local_t2p_l1542_f50184dca6_91)
                                                    with _roots.heap.statement_context:
                                                        value_93 = local_t2p_l1540_6320537a83_83
                                                        value_94 = _Cell(value_93)
                                                        _stmt_stack[-1].append(value_94)
                                                        value_95 = _Cell("_zod")
                                                        _stmt_stack[-1].append(value_95)
                                                        value_96 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_94, value_95)
                                                        _stmt_stack[-1].append(value_96)
                                                        value_97 = _Cell(value_96)
                                                        _stmt_stack[-1].append(value_97)
                                                        value_98 = _Cell("def")
                                                        _stmt_stack[-1].append(value_98)
                                                        value_99 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_97, value_98)
                                                        _stmt_stack[-1].append(value_99)
                                                        value_100 = _Cell(value_99)
                                                        _stmt_stack[-1].append(value_100)
                                                        value_101 = _Cell("when")
                                                        _stmt_stack[-1].append(value_101)
                                                        value_102 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_100, value_101)
                                                        _stmt_stack[-1].append(value_102)
                                                        value_103 = _Cell(value_102)
                                                        _stmt_stack[-1].append(value_103)
                                                        value_104 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_103)
                                                        if value_104:
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.statement_context:
                                                                    value_105 = _Cell("shouldRun")
                                                                    _stmt_stack[-1].append(value_105)
                                                                    value_106 = _Cell(False)
                                                                    _stmt_stack[-1].append(value_106)
                                                                    value_107 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_105, value_106)
                                                                    _stmt_stack[-1].append(value_107)
                                                                    local_t2p_l1543_5841177602_107 = value_107
                                                                    _roots.scopes[-1].append(local_t2p_l1543_5841177602_107)
                                                                with _roots.heap.statement_context:
                                                                    with _roots.heap.scope_context:
                                                                        with _roots.heap.statement_context:
                                                                            value_109 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd.get()
                                                                            _stmt_stack[-1].append(value_109)
                                                                            value_110 = _Cell(value_109)
                                                                            _stmt_stack[-1].append(value_110)
                                                                            value_111 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_110)
                                                                            _stmt_stack[-1].append(value_111)
                                                                            local_t2p_l1544_fd520a9449_111 = value_111
                                                                            _roots.scopes[-1].append(local_t2p_l1544_fd520a9449_111)
                                                                        with _roots.heap.statement_context:
                                                                            value_113 = local_t2p_l1544_fd520a9449_111
                                                                            value_114 = _Cell(value_113)
                                                                            _stmt_stack[-1].append(value_114)
                                                                            value_115 = "explicitlyAborted"
                                                                            value_116 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_115,))
                                                                            _stmt_stack[-1].append(value_116)
                                                                            value_117 = _Cell(value_116)
                                                                            _stmt_stack[-1].append(value_117)
                                                                            value_118 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_114, value_117)
                                                                            _stmt_stack[-1].append(value_118)
                                                                            local_t2p_l1545_5900c977cb_118 = value_118
                                                                            _roots.scopes[-1].append(local_t2p_l1545_5900c977cb_118)
                                                                        with _roots.heap.statement_context:
                                                                            value_120 = local_t2p_l1544_fd520a9449_111
                                                                            value_121 = _Cell(value_120)
                                                                            _stmt_stack[-1].append(value_121)
                                                                            value_122 = local_t2p_l1545_5900c977cb_118
                                                                            value_123 = _Cell(value_122)
                                                                            _stmt_stack[-1].append(value_123)
                                                                            value_124 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_121, value_123)
                                                                            _stmt_stack[-1].append(value_124)
                                                                            local_t2p_l1546_4e29da307b_124 = value_124
                                                                            _roots.scopes[-1].append(local_t2p_l1546_4e29da307b_124)
                                                                        value_126 = local_t2p_l1546_4e29da307b_124
                                                                        value_127 = _Cell(value_126)
                                                                        _stmt_stack[-1].append(value_127)
                                                                        value_128 = local_t2p_l1544_fd520a9449_111
                                                                        value_129 = _Cell(value_128)
                                                                        _stmt_stack[-1].append(value_129)
                                                                        value_130 = local_t2p_l1545_5900c977cb_118
                                                                        value_131 = _Cell(value_130)
                                                                        _stmt_stack[-1].append(value_131)
                                                                        with _roots.heap.scope_context:
                                                                            try:
                                                                                value_132 = local_t2p_l1529_2cdfe32e2a_4.get()
                                                                                value_133 = _Cell(value_132)
                                                                                value_134 = _Vector([value_133], 1)
                                                                                local_t2p_l1547_fc82b9e6d7_134 = _roots.bind(_Cell(value_134))
                                                                            finally:
                                                                                if _stmt_heap.tables:
                                                                                    _stmt_heap.work += 1
                                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                        _stmt_heap.collect()
                                                                            value_136 = _roots.keep(local_t2p_l1547_fc82b9e6d7_134)
                                                                            value_137 = value_136
                                                                        value_138 = _Cell(value_137)
                                                                        _stmt_stack[-1].append(value_138)
                                                                        value_139 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_127, value_129, value_131, value_138)
                                                                        _stmt_stack[-1].append(value_139)
                                                                        value_140 = value_139
                                                                    value_141 = _Cell(value_140)
                                                                    _stmt_stack[-1].append(value_141)
                                                                    value_142 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_141)
                                                                    if value_142:
                                                                        with _roots.heap.statement_context:
                                                                            raise _Continue()
                                                                    else:
                                                                        pass
                                                                with _roots.heap.statement_context:
                                                                    value_143 = local_t2p_l1543_5841177602_107
                                                                    value_144 = _Cell(value_143)
                                                                    _stmt_stack[-1].append(value_144)
                                                                    with _roots.heap.scope_context:
                                                                        with _roots.heap.statement_context:
                                                                            value_145 = local_t2p_l1540_6320537a83_83
                                                                            value_146 = _Cell(value_145)
                                                                            _stmt_stack[-1].append(value_146)
                                                                            value_147 = _Cell("_zod")
                                                                            _stmt_stack[-1].append(value_147)
                                                                            value_148 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_146, value_147)
                                                                            _stmt_stack[-1].append(value_148)
                                                                            value_149 = _Cell(value_148)
                                                                            _stmt_stack[-1].append(value_149)
                                                                            value_150 = _Cell("def")
                                                                            _stmt_stack[-1].append(value_150)
                                                                            value_151 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_149, value_150)
                                                                            _stmt_stack[-1].append(value_151)
                                                                            local_t2p_l1548_6a253081ef_151 = value_151
                                                                            _roots.scopes[-1].append(local_t2p_l1548_6a253081ef_151)
                                                                        with _roots.heap.statement_context:
                                                                            value_153 = local_t2p_l1548_6a253081ef_151
                                                                            value_154 = _Cell(value_153)
                                                                            _stmt_stack[-1].append(value_154)
                                                                            value_155 = "when"
                                                                            value_156 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_155,))
                                                                            _stmt_stack[-1].append(value_156)
                                                                            value_157 = _Cell(value_156)
                                                                            _stmt_stack[-1].append(value_157)
                                                                            value_158 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_154, value_157)
                                                                            _stmt_stack[-1].append(value_158)
                                                                            local_t2p_l1549_3e30524fd5_158 = value_158
                                                                            _roots.scopes[-1].append(local_t2p_l1549_3e30524fd5_158)
                                                                        with _roots.heap.statement_context:
                                                                            value_160 = local_t2p_l1548_6a253081ef_151
                                                                            value_161 = _Cell(value_160)
                                                                            _stmt_stack[-1].append(value_161)
                                                                            value_162 = local_t2p_l1549_3e30524fd5_158
                                                                            value_163 = _Cell(value_162)
                                                                            _stmt_stack[-1].append(value_163)
                                                                            value_164 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_161, value_163)
                                                                            _stmt_stack[-1].append(value_164)
                                                                            local_t2p_l1550_3ce6083f5f_164 = value_164
                                                                            _roots.scopes[-1].append(local_t2p_l1550_3ce6083f5f_164)
                                                                        value_166 = local_t2p_l1550_3ce6083f5f_164
                                                                        value_167 = _Cell(value_166)
                                                                        _stmt_stack[-1].append(value_167)
                                                                        value_168 = local_t2p_l1548_6a253081ef_151
                                                                        value_169 = _Cell(value_168)
                                                                        _stmt_stack[-1].append(value_169)
                                                                        value_170 = local_t2p_l1549_3e30524fd5_158
                                                                        value_171 = _Cell(value_170)
                                                                        _stmt_stack[-1].append(value_171)
                                                                        with _roots.heap.scope_context:
                                                                            try:
                                                                                value_172 = local_t2p_l1529_2cdfe32e2a_4.get()
                                                                                value_173 = _Cell(value_172)
                                                                                value_174 = _Vector([value_173], 1)
                                                                                local_t2p_l1551_ca47dee3aa_174 = _roots.bind(_Cell(value_174))
                                                                            finally:
                                                                                if _stmt_heap.tables:
                                                                                    _stmt_heap.work += 1
                                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                        _stmt_heap.collect()
                                                                            value_176 = _roots.keep(local_t2p_l1551_ca47dee3aa_174)
                                                                            value_177 = value_176
                                                                        value_178 = _Cell(value_177)
                                                                        _stmt_stack[-1].append(value_178)
                                                                        value_179 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_167, value_169, value_171, value_178)
                                                                        _stmt_stack[-1].append(value_179)
                                                                        value_180 = value_179
                                                                    value_181 = _Cell(value_180)
                                                                    _stmt_stack[-1].append(value_181)
                                                                    value_182 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_144, value_181)
                                                                with _roots.heap.statement_context:
                                                                    value_183 = local_t2p_l1543_5841177602_107
                                                                    value_184 = _Cell(value_183)
                                                                    _stmt_stack[-1].append(value_184)
                                                                    value_185 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_184)
                                                                    _stmt_stack[-1].append(value_185)
                                                                    value_186 = _Cell(value_185)
                                                                    _stmt_stack[-1].append(value_186)
                                                                    value_187 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_186)
                                                                    value_188 = not (value_187)
                                                                    value_189 = value_188
                                                                    value_190 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_189,))
                                                                    _stmt_stack[-1].append(value_190)
                                                                    value_191 = _Cell(value_190)
                                                                    _stmt_stack[-1].append(value_191)
                                                                    value_192 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_191)
                                                                    if value_192:
                                                                        with _roots.heap.statement_context:
                                                                            raise _Continue()
                                                                    else:
                                                                        pass
                                                        else:
                                                            with _roots.heap.statement_context:
                                                                value_193 = local_t2p_l1532_3de3f6f628_10.get()
                                                                _stmt_stack[-1].append(value_193)
                                                                value_194 = _Cell(value_193)
                                                                _stmt_stack[-1].append(value_194)
                                                                value_195 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_194)
                                                                _stmt_stack[-1].append(value_195)
                                                                value_196 = _Cell(value_195)
                                                                _stmt_stack[-1].append(value_196)
                                                                value_197 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_196)
                                                                if value_197:
                                                                    with _roots.heap.statement_context:
                                                                        raise _Continue()
                                                                else:
                                                                    pass
                                                    with _roots.heap.statement_context:
                                                        value_198 = local_t2p_l1541_ba1e5be0e1_87.get()
                                                        _stmt_stack[-1].append(value_198)
                                                        value_199 = _Cell(value_198)
                                                        _stmt_stack[-1].append(value_199)
                                                        value_200 = local_t2p_l1529_2cdfe32e2a_4.get()
                                                        _stmt_stack[-1].append(value_200)
                                                        value_201 = _Cell(value_200)
                                                        _stmt_stack[-1].append(value_201)
                                                        value_202 = _Cell("issues")
                                                        _stmt_stack[-1].append(value_202)
                                                        value_203 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_201, value_202)
                                                        _stmt_stack[-1].append(value_203)
                                                        value_204 = _Cell(value_203)
                                                        _stmt_stack[-1].append(value_204)
                                                        value_205 = _Cell("length")
                                                        _stmt_stack[-1].append(value_205)
                                                        value_206 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_204, value_205)
                                                        _stmt_stack[-1].append(value_206)
                                                        value_207 = _Cell(value_206)
                                                        _stmt_stack[-1].append(value_207)
                                                        value_208 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_199, value_207)
                                                    with _roots.heap.statement_context:
                                                        value_209 = local_t2p_l1542_f50184dca6_91
                                                        value_210 = _Cell(value_209)
                                                        _stmt_stack[-1].append(value_210)
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_211 = local_t2p_l1540_6320537a83_83
                                                                value_212 = _Cell(value_211)
                                                                _stmt_stack[-1].append(value_212)
                                                                value_213 = _Cell("_zod")
                                                                _stmt_stack[-1].append(value_213)
                                                                value_214 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_212, value_213)
                                                                _stmt_stack[-1].append(value_214)
                                                                local_t2p_l1552_aea2c7e525_214 = value_214
                                                                _roots.scopes[-1].append(local_t2p_l1552_aea2c7e525_214)
                                                            with _roots.heap.statement_context:
                                                                value_216 = local_t2p_l1552_aea2c7e525_214
                                                                value_217 = _Cell(value_216)
                                                                _stmt_stack[-1].append(value_217)
                                                                value_218 = "check"
                                                                value_219 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_218,))
                                                                _stmt_stack[-1].append(value_219)
                                                                value_220 = _Cell(value_219)
                                                                _stmt_stack[-1].append(value_220)
                                                                value_221 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_217, value_220)
                                                                _stmt_stack[-1].append(value_221)
                                                                local_t2p_l1553_65593a3de1_221 = value_221
                                                                _roots.scopes[-1].append(local_t2p_l1553_65593a3de1_221)
                                                            with _roots.heap.statement_context:
                                                                value_223 = local_t2p_l1552_aea2c7e525_214
                                                                value_224 = _Cell(value_223)
                                                                _stmt_stack[-1].append(value_224)
                                                                value_225 = local_t2p_l1553_65593a3de1_221
                                                                value_226 = _Cell(value_225)
                                                                _stmt_stack[-1].append(value_226)
                                                                value_227 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_224, value_226)
                                                                _stmt_stack[-1].append(value_227)
                                                                local_t2p_l1554_cf2f9aaa97_227 = value_227
                                                                _roots.scopes[-1].append(local_t2p_l1554_cf2f9aaa97_227)
                                                            value_229 = local_t2p_l1554_cf2f9aaa97_227
                                                            value_230 = _Cell(value_229)
                                                            _stmt_stack[-1].append(value_230)
                                                            value_231 = local_t2p_l1552_aea2c7e525_214
                                                            value_232 = _Cell(value_231)
                                                            _stmt_stack[-1].append(value_232)
                                                            value_233 = local_t2p_l1553_65593a3de1_221
                                                            value_234 = _Cell(value_233)
                                                            _stmt_stack[-1].append(value_234)
                                                            with _roots.heap.scope_context:
                                                                try:
                                                                    value_235 = local_t2p_l1529_2cdfe32e2a_4.get()
                                                                    value_236 = _Cell(value_235)
                                                                    value_237 = _Vector([value_236], 1)
                                                                    local_t2p_l1555_c640b6518d_237 = _roots.bind(_Cell(value_237))
                                                                finally:
                                                                    if _stmt_heap.tables:
                                                                        _stmt_heap.work += 1
                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                            _stmt_heap.collect()
                                                                value_239 = _roots.keep(local_t2p_l1555_c640b6518d_237)
                                                                value_240 = value_239
                                                            value_241 = _Cell(value_240)
                                                            _stmt_stack[-1].append(value_241)
                                                            value_242 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_230, value_232, value_234, value_241)
                                                            _stmt_stack[-1].append(value_242)
                                                            value_243 = value_242
                                                        value_244 = _Cell(value_243)
                                                        _stmt_stack[-1].append(value_244)
                                                        value_245 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_210, value_244)
                                                    with _roots.heap.statement_context:
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_246 = local_t2p_l1542_f50184dca6_91
                                                                value_247 = _Cell(value_246)
                                                                _stmt_stack[-1].append(value_247)
                                                                value_248 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_247)
                                                                _stmt_stack[-1].append(value_248)
                                                                value_249 = _Cell(value_248)
                                                                _stmt_stack[-1].append(value_249)
                                                                value_250 = _Cell("Promise")
                                                                _stmt_stack[-1].append(value_250)
                                                                value_251 = _Cell(True)
                                                                _stmt_stack[-1].append(value_251)
                                                                value_252 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_250, value_251)
                                                                _stmt_stack[-1].append(value_252)
                                                                value_253 = _Cell(value_252)
                                                                _stmt_stack[-1].append(value_253)
                                                                value_254 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsInstanceOf_100539____275a957317(state, value_249, value_253)
                                                                value_255 = value_254
                                                                value_256 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_255,))
                                                                _stmt_stack[-1].append(value_256)
                                                                local_t2p_l1556_7a531d00b9_256 = value_256
                                                                _roots.scopes[-1].append(local_t2p_l1556_7a531d00b9_256)
                                                            value_258 = local_t2p_l1556_7a531d00b9_256
                                                            value_259 = _Cell(value_258)
                                                            _stmt_stack[-1].append(value_259)
                                                            value_260 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_259)
                                                            if value_260:
                                                                with _roots.heap.scope_context:
                                                                    try:
                                                                        value_262 = local_t2p_l1531_b5bcb4915c_6.get()
                                                                        local_t2p_l1557_d39b357e03_262 = value_262
                                                                        _roots.scopes[-1].append(local_t2p_l1557_d39b357e03_262)
                                                                    finally:
                                                                        if _stmt_heap.tables:
                                                                            _stmt_heap.work += 1
                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                _stmt_heap.collect()
                                                                    value_264 = local_t2p_l1557_d39b357e03_262
                                                                    value_265 = value_264.tag
                                                                    value_266 = value_265 == 0
                                                                    value_267 = value_266
                                                                    if not value_266:
                                                                        value_268 = local_t2p_l1557_d39b357e03_262
                                                                        value_269 = value_268.tag
                                                                        value_270 = value_269 == 1
                                                                        value_267 = value_270
                                                                    if value_267:
                                                                        value_272 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                                        _stmt_stack[-1].append(value_272)
                                                                        value_271 = value_272
                                                                    else:
                                                                        value_273 = local_t2p_l1557_d39b357e03_262
                                                                        value_274 = _Cell(value_273)
                                                                        _stmt_stack[-1].append(value_274)
                                                                        value_275 = _Cell("async")
                                                                        _stmt_stack[-1].append(value_275)
                                                                        value_276 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_274, value_275)
                                                                        _stmt_stack[-1].append(value_276)
                                                                        value_271 = value_276
                                                                    value_277 = _roots.keep(value_271)
                                                                value_278 = _Cell(value_277)
                                                                _stmt_stack[-1].append(value_278)
                                                                value_279 = False
                                                                value_280 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_279,))
                                                                _stmt_stack[-1].append(value_280)
                                                                value_281 = _Cell(value_280)
                                                                _stmt_stack[-1].append(value_281)
                                                                value_282 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_278, value_281)
                                                                value_283 = value_282
                                                                value_284 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_283,))
                                                                _stmt_stack[-1].append(value_284)
                                                                value_261 = value_284
                                                            else:
                                                                value_285 = local_t2p_l1556_7a531d00b9_256
                                                                value_261 = value_285
                                                            value_286 = _roots.keep(value_261)
                                                        value_287 = _Cell(value_286)
                                                        _stmt_stack[-1].append(value_287)
                                                        value_288 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_287)
                                                        if value_288:
                                                            with _roots.heap.statement_context:
                                                                value_289 = state.global____npm_cache_packages_e149b34141797f1bdf_63a5eda812.get()
                                                                _stmt_stack[-1].append(value_289)
                                                                value_290 = _Cell(value_289)
                                                                _stmt_stack[-1].append(value_290)
                                                                value_291 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_290)
                                                                _stmt_stack[-1].append(value_291)
                                                                value_292 = _Cell(value_291)
                                                                _stmt_stack[-1].append(value_292)
                                                                value_293 = _Cell("$ZodAsyncError")
                                                                _stmt_stack[-1].append(value_293)
                                                                value_294 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_292, value_293)
                                                                _stmt_stack[-1].append(value_294)
                                                                value_295 = _Cell(value_294)
                                                                _stmt_stack[-1].append(value_295)
                                                                with _roots.heap.scope_context:
                                                                    try:
                                                                        value_296 = _Vector([], 0)
                                                                        local_t2p_l1558_54aa10e485_296 = _roots.bind(_Cell(value_296))
                                                                    finally:
                                                                        if _stmt_heap.tables:
                                                                            _stmt_heap.work += 1
                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                _stmt_heap.collect()
                                                                    value_298 = _roots.keep(local_t2p_l1558_54aa10e485_296)
                                                                    value_299 = value_298
                                                                value_300 = _Cell(value_299)
                                                                _stmt_stack[-1].append(value_300)
                                                                value_301 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2(state, value_295, value_300)
                                                                _stmt_stack[-1].append(value_301)
                                                                raise _Thrown("_exception_e18b50ad06c684", value_301, True)
                                                        else:
                                                            pass
                                                    with _roots.heap.statement_context:
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_302 = local_t2p_l1533_4e7cc570f9_14.get()
                                                                _stmt_stack[-1].append(value_302)
                                                                value_303 = _Cell(value_302)
                                                                _stmt_stack[-1].append(value_303)
                                                                value_304 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_303)
                                                                _stmt_stack[-1].append(value_304)
                                                                local_t2p_l1559_4bd30f882e_304 = value_304
                                                                _roots.scopes[-1].append(local_t2p_l1559_4bd30f882e_304)
                                                            value_306 = local_t2p_l1559_4bd30f882e_304
                                                            value_307 = _Cell(value_306)
                                                            _stmt_stack[-1].append(value_307)
                                                            value_308 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_307)
                                                            if value_308:
                                                                value_310 = local_t2p_l1559_4bd30f882e_304
                                                                value_309 = value_310
                                                            else:
                                                                value_311 = local_t2p_l1542_f50184dca6_91
                                                                value_312 = _Cell(value_311)
                                                                _stmt_stack[-1].append(value_312)
                                                                value_313 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_312)
                                                                _stmt_stack[-1].append(value_313)
                                                                value_314 = _Cell(value_313)
                                                                _stmt_stack[-1].append(value_314)
                                                                value_315 = _Cell("Promise")
                                                                _stmt_stack[-1].append(value_315)
                                                                value_316 = _Cell(True)
                                                                _stmt_stack[-1].append(value_316)
                                                                value_317 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_315, value_316)
                                                                _stmt_stack[-1].append(value_317)
                                                                value_318 = _Cell(value_317)
                                                                _stmt_stack[-1].append(value_318)
                                                                value_319 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsInstanceOf_100539____275a957317(state, value_314, value_318)
                                                                value_320 = value_319
                                                                value_321 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_320,))
                                                                _stmt_stack[-1].append(value_321)
                                                                value_309 = value_321
                                                            value_322 = _roots.keep(value_309)
                                                        value_323 = _Cell(value_322)
                                                        _stmt_stack[-1].append(value_323)
                                                        value_324 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_323)
                                                        if value_324:
                                                            with _roots.heap.statement_context:
                                                                with _roots.heap.scope_context:
                                                                    with _roots.heap.scope_context:
                                                                        with _roots.heap.statement_context:
                                                                            with _roots.heap.scope_context:
                                                                                with _roots.heap.statement_context:
                                                                                    with _roots.heap.scope_context:
                                                                                        with _roots.heap.statement_context:
                                                                                            value_325 = local_t2p_l1533_4e7cc570f9_14.get()
                                                                                            _stmt_stack[-1].append(value_325)
                                                                                            value_326 = _Cell(value_325)
                                                                                            _stmt_stack[-1].append(value_326)
                                                                                            value_327 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_326)
                                                                                            _stmt_stack[-1].append(value_327)
                                                                                            local_t2p_l1560_43509ccb20_327 = value_327
                                                                                            _roots.scopes[-1].append(local_t2p_l1560_43509ccb20_327)
                                                                                        value_329 = local_t2p_l1560_43509ccb20_327
                                                                                        value_330 = value_329.tag
                                                                                        value_331 = value_330 == 0
                                                                                        value_332 = value_331
                                                                                        if not value_331:
                                                                                            value_333 = local_t2p_l1560_43509ccb20_327
                                                                                            value_334 = value_333.tag
                                                                                            value_335 = value_334 == 1
                                                                                            value_332 = value_335
                                                                                        if value_332:
                                                                                            def value_337():
                                                                                                nonlocal local_t2p_l1539_13f4ece946_71
                                                                                                with _roots.heap.scope_context:
                                                                                                    with _roots.heap.statement_context:
                                                                                                        value_338 = _Cell("Promise")
                                                                                                        _stmt_stack[-1].append(value_338)
                                                                                                        value_339 = _Cell(True)
                                                                                                        _stmt_stack[-1].append(value_339)
                                                                                                        value_340 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_338, value_339)
                                                                                                        _stmt_stack[-1].append(value_340)
                                                                                                        local_t2p_l1561_edcb7472f4_340 = value_340
                                                                                                        _roots.scopes[-1].append(local_t2p_l1561_edcb7472f4_340)
                                                                                                    with _roots.heap.statement_context:
                                                                                                        value_342 = local_t2p_l1561_edcb7472f4_340
                                                                                                        value_343 = _Cell(value_342)
                                                                                                        _stmt_stack[-1].append(value_343)
                                                                                                        value_344 = "resolve"
                                                                                                        value_345 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_344,))
                                                                                                        _stmt_stack[-1].append(value_345)
                                                                                                        value_346 = _Cell(value_345)
                                                                                                        _stmt_stack[-1].append(value_346)
                                                                                                        value_347 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_343, value_346)
                                                                                                        _stmt_stack[-1].append(value_347)
                                                                                                        local_t2p_l1562_371ed14b4b_347 = value_347
                                                                                                        _roots.scopes[-1].append(local_t2p_l1562_371ed14b4b_347)
                                                                                                    with _roots.heap.statement_context:
                                                                                                        value_349 = local_t2p_l1561_edcb7472f4_340
                                                                                                        value_350 = _Cell(value_349)
                                                                                                        _stmt_stack[-1].append(value_350)
                                                                                                        value_351 = local_t2p_l1562_371ed14b4b_347
                                                                                                        value_352 = _Cell(value_351)
                                                                                                        _stmt_stack[-1].append(value_352)
                                                                                                        value_353 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_350, value_352)
                                                                                                        _stmt_stack[-1].append(value_353)
                                                                                                        local_t2p_l1563_0b31a137e5_353 = value_353
                                                                                                        _roots.scopes[-1].append(local_t2p_l1563_0b31a137e5_353)
                                                                                                    value_355 = local_t2p_l1563_0b31a137e5_353
                                                                                                    value_356 = _Cell(value_355)
                                                                                                    _stmt_stack[-1].append(value_356)
                                                                                                    value_357 = local_t2p_l1561_edcb7472f4_340
                                                                                                    value_358 = _Cell(value_357)
                                                                                                    _stmt_stack[-1].append(value_358)
                                                                                                    value_359 = local_t2p_l1562_371ed14b4b_347
                                                                                                    value_360 = _Cell(value_359)
                                                                                                    _stmt_stack[-1].append(value_360)
                                                                                                    with _roots.heap.scope_context:
                                                                                                        try:
                                                                                                            value_361 = _Vector([], 0)
                                                                                                            local_t2p_l1564_e5776ec7dd_361 = _roots.bind(_Cell(value_361))
                                                                                                        finally:
                                                                                                            if _stmt_heap.tables:
                                                                                                                _stmt_heap.work += 1
                                                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                                    _stmt_heap.collect()
                                                                                                        value_363 = _roots.keep(local_t2p_l1564_e5776ec7dd_361)
                                                                                                        value_364 = value_363
                                                                                                    value_365 = _Cell(value_364)
                                                                                                    _stmt_stack[-1].append(value_365)
                                                                                                    value_366 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_356, value_358, value_360, value_365)
                                                                                                    _stmt_stack[-1].append(value_366)
                                                                                                    value_367 = value_366
                                                                                                return value_367
                                                                                            value_368 = _roots.keep(value_337())
                                                                                            value_336 = value_368
                                                                                        else:
                                                                                            value_369 = local_t2p_l1560_43509ccb20_327
                                                                                            value_336 = value_369
                                                                                        value_370 = _roots.keep(value_336)
                                                                                    local_t2p_l1565_1c867710b4_370 = value_370
                                                                                    _roots.scopes[-1].append(local_t2p_l1565_1c867710b4_370)
                                                                                with _roots.heap.statement_context:
                                                                                    value_372 = local_t2p_l1565_1c867710b4_370
                                                                                    value_373 = _Cell(value_372)
                                                                                    _stmt_stack[-1].append(value_373)
                                                                                    value_374 = "then"
                                                                                    value_375 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_374,))
                                                                                    _stmt_stack[-1].append(value_375)
                                                                                    value_376 = _Cell(value_375)
                                                                                    _stmt_stack[-1].append(value_376)
                                                                                    value_377 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_373, value_376)
                                                                                    _stmt_stack[-1].append(value_377)
                                                                                    local_t2p_l1566_95039040d1_377 = value_377
                                                                                    _roots.scopes[-1].append(local_t2p_l1566_95039040d1_377)
                                                                                with _roots.heap.statement_context:
                                                                                    value_379 = local_t2p_l1565_1c867710b4_370
                                                                                    value_380 = _Cell(value_379)
                                                                                    _stmt_stack[-1].append(value_380)
                                                                                    value_381 = local_t2p_l1566_95039040d1_377
                                                                                    value_382 = _Cell(value_381)
                                                                                    _stmt_stack[-1].append(value_382)
                                                                                    value_383 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_380, value_382)
                                                                                    _stmt_stack[-1].append(value_383)
                                                                                    local_t2p_l1567_78e24b75a8_383 = value_383
                                                                                    _roots.scopes[-1].append(local_t2p_l1567_78e24b75a8_383)
                                                                                value_385 = local_t2p_l1567_78e24b75a8_383
                                                                                value_386 = _Cell(value_385)
                                                                                _stmt_stack[-1].append(value_386)
                                                                                value_387 = local_t2p_l1565_1c867710b4_370
                                                                                value_388 = _Cell(value_387)
                                                                                _stmt_stack[-1].append(value_388)
                                                                                value_389 = local_t2p_l1566_95039040d1_377
                                                                                value_390 = _Cell(value_389)
                                                                                _stmt_stack[-1].append(value_390)
                                                                                with _roots.heap.scope_context:
                                                                                    with _roots.heap.statement_context:
                                                                                        value_391 = _Cell("")
                                                                                        _stmt_stack[-1].append(value_391)
                                                                                        value_392 = _Cell(0.0)
                                                                                        _stmt_stack[-1].append(value_392)
                                                                                        value_393 = local_t2p_l1525_6ce5f32d6a_0.get()
                                                                                        _stmt_stack[-1].append(value_393)
                                                                                        value_394 = _Cell(value_393)
                                                                                        _stmt_stack[-1].append(value_394)
                                                                                        value_395 = local_t2p_l1529_2cdfe32e2a_4.get()
                                                                                        _stmt_stack[-1].append(value_395)
                                                                                        value_396 = _Cell(value_395)
                                                                                        _stmt_stack[-1].append(value_396)
                                                                                        value_397 = local_t2p_l1532_3de3f6f628_10.get()
                                                                                        _stmt_stack[-1].append(value_397)
                                                                                        value_398 = _Cell(value_397)
                                                                                        _stmt_stack[-1].append(value_398)
                                                                                        value_399 = local_t2p_l1541_ba1e5be0e1_87.get()
                                                                                        _stmt_stack[-1].append(value_399)
                                                                                        value_400 = _Cell(value_399)
                                                                                        _stmt_stack[-1].append(value_400)
                                                                                        value_401 = local_t2p_l1542_f50184dca6_91
                                                                                        value_402 = _Cell(value_401)
                                                                                        _stmt_stack[-1].append(value_402)
                                                                                        def value_403(capture0, capture1, capture2, capture3, capture4):
                                                                                            def invoke(argument5, argument6):
                                                                                                return unit_b2f09dbb9d56.fn____npm_cache_packages_e149b34141797f1bdf_00bd458c61(state, capture0, capture1, capture2, capture3, capture4, _Cell(argument5), _Cell(argument6))
                                                                                            def clone():
                                                                                                value_404 = capture0.get()
                                                                                                value_405 = _Cell(value_404)
                                                                                                value_406 = capture1.get()
                                                                                                value_407 = _storage._copy_e18b50ad06c684(value_406, True)
                                                                                                value_408 = _Cell(value_407)
                                                                                                value_409 = capture2.get()
                                                                                                value_410 = _Cell(value_409)
                                                                                                value_411 = capture3.get()
                                                                                                value_412 = _Cell(value_411)
                                                                                                value_413 = capture4.get()
                                                                                                value_414 = _Cell(value_413)
                                                                                                return value_403(value_405, value_408, value_410, value_412, value_414)
                                                                                            return _Function(unit_b2f09dbb9d56.fn____npm_cache_packages_e149b34141797f1bdf_00bd458c61, invoke, clone, state._function_code(unit_b2f09dbb9d56.fn____npm_cache_packages_e149b34141797f1bdf_00bd458c61), (state, capture0, capture1, capture2, capture3, capture4,))
                                                                                        value_415 = _roots.keep(value_403(value_394, value_396, value_398, value_400, value_402))
                                                                                        value_416 = _Cell(value_415)
                                                                                        _stmt_stack[-1].append(value_416)
                                                                                        value_417 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsAsyncFunction_72640____8b2df62c30(state, value_391, value_392, value_416)
                                                                                        _stmt_stack[-1].append(value_417)
                                                                                        value_418 = _Cell(value_417)
                                                                                        _stmt_stack[-1].append(value_418)
                                                                                        value_419 = _roots.keep(_Vector([value_418], 1))
                                                                                        local_t2p_l1568_1f96886123_419 = _roots.bind(_Cell(value_419))
                                                                                    value_421 = _roots.keep(local_t2p_l1568_1f96886123_419)
                                                                                    value_422 = value_421
                                                                                value_423 = _Cell(value_422)
                                                                                _stmt_stack[-1].append(value_423)
                                                                                value_424 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_386, value_388, value_390, value_423)
                                                                                _stmt_stack[-1].append(value_424)
                                                                                value_425 = value_424
                                                                            local_t2p_l1569_796877d639_425 = value_425
                                                                            _roots.scopes[-1].append(local_t2p_l1569_796877d639_425)
                                                                        with _roots.heap.statement_context:
                                                                            value_427 = local_t2p_l1533_4e7cc570f9_14.get()
                                                                            _stmt_stack[-1].append(value_427)
                                                                            value_428 = _Cell(value_427)
                                                                            _stmt_stack[-1].append(value_428)
                                                                            value_429 = local_t2p_l1569_796877d639_425
                                                                            value_430 = _Cell(value_429)
                                                                            _stmt_stack[-1].append(value_430)
                                                                            value_431 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_428, value_430)
                                                                        value_432 = local_t2p_l1569_796877d639_425
                                                                        value_433 = value_432
                                                                    value_434 = _roots.keep(value_433)
                                                        else:
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.statement_context:
                                                                    value_435 = _Cell("nextLen")
                                                                    _stmt_stack[-1].append(value_435)
                                                                    value_436 = _Cell(False)
                                                                    _stmt_stack[-1].append(value_436)
                                                                    value_437 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_435, value_436)
                                                                    _stmt_stack[-1].append(value_437)
                                                                    local_t2p_l1570_7c3e50e5c3_437 = value_437
                                                                    _roots.scopes[-1].append(local_t2p_l1570_7c3e50e5c3_437)
                                                                with _roots.heap.statement_context:
                                                                    value_439 = local_t2p_l1570_7c3e50e5c3_437
                                                                    value_440 = _Cell(value_439)
                                                                    _stmt_stack[-1].append(value_440)
                                                                    value_441 = local_t2p_l1529_2cdfe32e2a_4.get()
                                                                    _stmt_stack[-1].append(value_441)
                                                                    value_442 = _Cell(value_441)
                                                                    _stmt_stack[-1].append(value_442)
                                                                    value_443 = _Cell("issues")
                                                                    _stmt_stack[-1].append(value_443)
                                                                    value_444 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_442, value_443)
                                                                    _stmt_stack[-1].append(value_444)
                                                                    value_445 = _Cell(value_444)
                                                                    _stmt_stack[-1].append(value_445)
                                                                    value_446 = _Cell("length")
                                                                    _stmt_stack[-1].append(value_446)
                                                                    value_447 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_445, value_446)
                                                                    _stmt_stack[-1].append(value_447)
                                                                    value_448 = _Cell(value_447)
                                                                    _stmt_stack[-1].append(value_448)
                                                                    value_449 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_440, value_448)
                                                                with _roots.heap.statement_context:
                                                                    value_450 = local_t2p_l1570_7c3e50e5c3_437
                                                                    value_451 = _Cell(value_450)
                                                                    _stmt_stack[-1].append(value_451)
                                                                    value_452 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_451)
                                                                    _stmt_stack[-1].append(value_452)
                                                                    value_453 = _Cell(value_452)
                                                                    _stmt_stack[-1].append(value_453)
                                                                    value_454 = local_t2p_l1541_ba1e5be0e1_87.get()
                                                                    _stmt_stack[-1].append(value_454)
                                                                    value_455 = _Cell(value_454)
                                                                    _stmt_stack[-1].append(value_455)
                                                                    value_456 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_455)
                                                                    _stmt_stack[-1].append(value_456)
                                                                    value_457 = _Cell(value_456)
                                                                    _stmt_stack[-1].append(value_457)
                                                                    value_458 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_453, value_457)
                                                                    value_459 = value_458
                                                                    value_460 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_459,))
                                                                    _stmt_stack[-1].append(value_460)
                                                                    value_461 = _Cell(value_460)
                                                                    _stmt_stack[-1].append(value_461)
                                                                    value_462 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_461)
                                                                    if value_462:
                                                                        with _roots.heap.statement_context:
                                                                            raise _Continue()
                                                                    else:
                                                                        pass
                                                                with _roots.heap.statement_context:
                                                                    with _roots.heap.scope_context:
                                                                        with _roots.heap.statement_context:
                                                                            value_463 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd.get()
                                                                            _stmt_stack[-1].append(value_463)
                                                                            value_464 = _Cell(value_463)
                                                                            _stmt_stack[-1].append(value_464)
                                                                            value_465 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_464)
                                                                            _stmt_stack[-1].append(value_465)
                                                                            local_t2p_l1571_b53a56d587_465 = value_465
                                                                            _roots.scopes[-1].append(local_t2p_l1571_b53a56d587_465)
                                                                        with _roots.heap.statement_context:
                                                                            value_467 = local_t2p_l1571_b53a56d587_465
                                                                            value_468 = _Cell(value_467)
                                                                            _stmt_stack[-1].append(value_468)
                                                                            value_469 = "attachSchema"
                                                                            value_470 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_469,))
                                                                            _stmt_stack[-1].append(value_470)
                                                                            value_471 = _Cell(value_470)
                                                                            _stmt_stack[-1].append(value_471)
                                                                            value_472 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_468, value_471)
                                                                            _stmt_stack[-1].append(value_472)
                                                                            local_t2p_l1572_4daf635c62_472 = value_472
                                                                            _roots.scopes[-1].append(local_t2p_l1572_4daf635c62_472)
                                                                        with _roots.heap.statement_context:
                                                                            value_474 = local_t2p_l1571_b53a56d587_465
                                                                            value_475 = _Cell(value_474)
                                                                            _stmt_stack[-1].append(value_475)
                                                                            value_476 = local_t2p_l1572_4daf635c62_472
                                                                            value_477 = _Cell(value_476)
                                                                            _stmt_stack[-1].append(value_477)
                                                                            value_478 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_475, value_477)
                                                                            _stmt_stack[-1].append(value_478)
                                                                            local_t2p_l1573_d074ebd4a5_478 = value_478
                                                                            _roots.scopes[-1].append(local_t2p_l1573_d074ebd4a5_478)
                                                                        value_480 = local_t2p_l1573_d074ebd4a5_478
                                                                        value_481 = _Cell(value_480)
                                                                        _stmt_stack[-1].append(value_481)
                                                                        value_482 = local_t2p_l1571_b53a56d587_465
                                                                        value_483 = _Cell(value_482)
                                                                        _stmt_stack[-1].append(value_483)
                                                                        value_484 = local_t2p_l1572_4daf635c62_472
                                                                        value_485 = _Cell(value_484)
                                                                        _stmt_stack[-1].append(value_485)
                                                                        with _roots.heap.scope_context:
                                                                            with _roots.heap.statement_context:
                                                                                value_486 = local_t2p_l1529_2cdfe32e2a_4.get()
                                                                                _stmt_stack[-1].append(value_486)
                                                                                value_487 = _Cell(value_486)
                                                                                _stmt_stack[-1].append(value_487)
                                                                                value_488 = _Cell("issues")
                                                                                _stmt_stack[-1].append(value_488)
                                                                                value_489 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_487, value_488)
                                                                                _stmt_stack[-1].append(value_489)
                                                                                value_490 = _Cell(value_489)
                                                                                _stmt_stack[-1].append(value_490)
                                                                                value_491 = local_t2p_l1541_ba1e5be0e1_87.get()
                                                                                _stmt_stack[-1].append(value_491)
                                                                                value_492 = _Cell(value_491)
                                                                                _stmt_stack[-1].append(value_492)
                                                                                value_493 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_492)
                                                                                _stmt_stack[-1].append(value_493)
                                                                                value_494 = _Cell(value_493)
                                                                                _stmt_stack[-1].append(value_494)
                                                                                value_495 = local_t2p_l1525_6ce5f32d6a_0.get()
                                                                                _stmt_stack[-1].append(value_495)
                                                                                if value_495 is None:
                                                                                    raise PortableFault(1, None)
                                                                                value_496 = value_495.get()
                                                                                _stmt_stack[-1].append(value_496)
                                                                                value_497 = _Cell(value_496)
                                                                                _stmt_stack[-1].append(value_497)
                                                                                value_498 = _roots.keep(_Vector([value_490, value_494, value_497], 3))
                                                                                local_t2p_l1574_538c9becae_498 = _roots.bind(_Cell(value_498))
                                                                            value_500 = _roots.keep(local_t2p_l1574_538c9becae_498)
                                                                            value_501 = value_500
                                                                        value_502 = _Cell(value_501)
                                                                        _stmt_stack[-1].append(value_502)
                                                                        value_503 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_481, value_483, value_485, value_502)
                                                                        _stmt_stack[-1].append(value_503)
                                                                        value_504 = value_503
                                                                with _roots.heap.statement_context:
                                                                    value_505 = local_t2p_l1532_3de3f6f628_10.get()
                                                                    _stmt_stack[-1].append(value_505)
                                                                    value_506 = _Cell(value_505)
                                                                    _stmt_stack[-1].append(value_506)
                                                                    value_507 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_506)
                                                                    _stmt_stack[-1].append(value_507)
                                                                    value_508 = _Cell(value_507)
                                                                    _stmt_stack[-1].append(value_508)
                                                                    value_509 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_508)
                                                                    value_510 = not (value_509)
                                                                    value_511 = value_510
                                                                    value_512 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_511,))
                                                                    _stmt_stack[-1].append(value_512)
                                                                    value_513 = _Cell(value_512)
                                                                    _stmt_stack[-1].append(value_513)
                                                                    value_514 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_513)
                                                                    if value_514:
                                                                        with _roots.heap.statement_context:
                                                                            with _roots.heap.scope_context:
                                                                                with _roots.heap.scope_context:
                                                                                    with _roots.heap.statement_context:
                                                                                        def value_515():
                                                                                            nonlocal local_t2p_l1539_13f4ece946_71
                                                                                            with _roots.heap.scope_context:
                                                                                                with _roots.heap.statement_context:
                                                                                                    value_516 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd.get()
                                                                                                    _stmt_stack[-1].append(value_516)
                                                                                                    value_517 = _Cell(value_516)
                                                                                                    _stmt_stack[-1].append(value_517)
                                                                                                    value_518 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_517)
                                                                                                    _stmt_stack[-1].append(value_518)
                                                                                                    local_t2p_l1575_20a0f2bf0e_518 = value_518
                                                                                                    _roots.scopes[-1].append(local_t2p_l1575_20a0f2bf0e_518)
                                                                                                with _roots.heap.statement_context:
                                                                                                    value_520 = local_t2p_l1575_20a0f2bf0e_518
                                                                                                    value_521 = _Cell(value_520)
                                                                                                    _stmt_stack[-1].append(value_521)
                                                                                                    value_522 = "aborted"
                                                                                                    value_523 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_522,))
                                                                                                    _stmt_stack[-1].append(value_523)
                                                                                                    value_524 = _Cell(value_523)
                                                                                                    _stmt_stack[-1].append(value_524)
                                                                                                    value_525 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_521, value_524)
                                                                                                    _stmt_stack[-1].append(value_525)
                                                                                                    local_t2p_l1576_0335a5efcf_525 = value_525
                                                                                                    _roots.scopes[-1].append(local_t2p_l1576_0335a5efcf_525)
                                                                                                with _roots.heap.statement_context:
                                                                                                    value_527 = local_t2p_l1575_20a0f2bf0e_518
                                                                                                    value_528 = _Cell(value_527)
                                                                                                    _stmt_stack[-1].append(value_528)
                                                                                                    value_529 = local_t2p_l1576_0335a5efcf_525
                                                                                                    value_530 = _Cell(value_529)
                                                                                                    _stmt_stack[-1].append(value_530)
                                                                                                    value_531 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_528, value_530)
                                                                                                    _stmt_stack[-1].append(value_531)
                                                                                                    local_t2p_l1577_59efa7a20f_531 = value_531
                                                                                                    _roots.scopes[-1].append(local_t2p_l1577_59efa7a20f_531)
                                                                                                value_533 = local_t2p_l1577_59efa7a20f_531
                                                                                                value_534 = _Cell(value_533)
                                                                                                _stmt_stack[-1].append(value_534)
                                                                                                value_535 = local_t2p_l1575_20a0f2bf0e_518
                                                                                                value_536 = _Cell(value_535)
                                                                                                _stmt_stack[-1].append(value_536)
                                                                                                value_537 = local_t2p_l1576_0335a5efcf_525
                                                                                                value_538 = _Cell(value_537)
                                                                                                _stmt_stack[-1].append(value_538)
                                                                                                with _roots.heap.scope_context:
                                                                                                    with _roots.heap.statement_context:
                                                                                                        value_539 = local_t2p_l1529_2cdfe32e2a_4.get()
                                                                                                        _stmt_stack[-1].append(value_539)
                                                                                                        value_540 = _Cell(value_539)
                                                                                                        _stmt_stack[-1].append(value_540)
                                                                                                        value_541 = local_t2p_l1541_ba1e5be0e1_87.get()
                                                                                                        _stmt_stack[-1].append(value_541)
                                                                                                        value_542 = _Cell(value_541)
                                                                                                        _stmt_stack[-1].append(value_542)
                                                                                                        value_543 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_542)
                                                                                                        _stmt_stack[-1].append(value_543)
                                                                                                        value_544 = _Cell(value_543)
                                                                                                        _stmt_stack[-1].append(value_544)
                                                                                                        value_545 = _roots.keep(_Vector([value_540, value_544], 2))
                                                                                                        local_t2p_l1578_7ac6d9586f_545 = _roots.bind(_Cell(value_545))
                                                                                                    value_547 = _roots.keep(local_t2p_l1578_7ac6d9586f_545)
                                                                                                    value_548 = value_547
                                                                                                value_549 = _Cell(value_548)
                                                                                                _stmt_stack[-1].append(value_549)
                                                                                                value_550 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_534, value_536, value_538, value_549)
                                                                                                _stmt_stack[-1].append(value_550)
                                                                                                value_551 = value_550
                                                                                            return value_551
                                                                                        value_552 = _roots.keep(value_515())
                                                                                        local_t2p_l1579_8206e46504_552 = value_552
                                                                                        _roots.scopes[-1].append(local_t2p_l1579_8206e46504_552)
                                                                                    with _roots.heap.statement_context:
                                                                                        value_554 = local_t2p_l1532_3de3f6f628_10.get()
                                                                                        _stmt_stack[-1].append(value_554)
                                                                                        value_555 = _Cell(value_554)
                                                                                        _stmt_stack[-1].append(value_555)
                                                                                        value_556 = local_t2p_l1579_8206e46504_552
                                                                                        value_557 = _Cell(value_556)
                                                                                        _stmt_stack[-1].append(value_557)
                                                                                        value_558 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_555, value_557)
                                                                                    value_559 = local_t2p_l1579_8206e46504_552
                                                                                    value_560 = value_559
                                                                                value_561 = _roots.keep(value_560)
                                                                    else:
                                                                        pass
                                            value_78()
                                        except _Continue:
                                            pass
                                        except _Break:
                                            break
                                        try:
                                            def value_562():
                                                nonlocal local_t2p_l1539_13f4ece946_71
                                                _stmt_stack.append([])
                                                try:
                                                    value_563 = local_t2p_l1538_ad9b9c5e2f_66.get()
                                                    _stmt_stack[-1].append(value_563)
                                                    value_564 = _Cell(value_563)
                                                    _stmt_stack[-1].append(value_564)
                                                    value_565 = local_t2p_l1539_13f4ece946_71
                                                    value_566 = value_565 + 1.0
                                                    value_567 = _Cell(value_566)
                                                    _stmt_stack[-1].append(value_567)
                                                    value_568 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_564, value_567)
                                                    local_t2p_l1539_13f4ece946_71 = value_568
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
                                            value_562()
                                        except _Continue:
                                            continue
                                        except _Break:
                                            break
                            except _Thrown as value_74:
                                if value_74.type_key == "_exception_e18b50ad06c684":
                                    with _roots.heap.scope_context:
                                        local_t2p_l1580_1909955480_568 = _roots.bind(_Cell(value_74.value))
                                        with _roots.heap.statement_context:
                                            value_570 = None
                                            try:
                                                try:
                                                    def value_572():
                                                        nonlocal local_t2p_l1539_13f4ece946_71
                                                        with _roots.heap.statement_context:
                                                            value_573 = local_t2p_l1538_ad9b9c5e2f_66.get()
                                                            _stmt_stack[-1].append(value_573)
                                                            value_574 = _Cell(value_573)
                                                            _stmt_stack[-1].append(value_574)
                                                            value_575 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForOfClose_285116____88fcd48c70(state, value_574)
                                                    value_572()
                                                except _Thrown as value_571:
                                                    if value_571.type_key == "_exception_e18b50ad06c684":
                                                        with _roots.heap.scope_context:
                                                            local_t2p_l1581_2d87df055c_575 = _roots.bind(_Cell(value_571.value))
                                                    else:
                                                        raise
                                            except BaseException as value_571:
                                                value_570 = value_571
                                            if not isinstance(value_570, (_Exit, _Abort)):
                                                try:
                                                    with _Unwinding(state, value_570):
                                                        pass
                                                except BaseException as value_571:
                                                    value_570 = value_571
                                            if value_570 is not None:
                                                raise value_570
                                        _stmt_stack.append([])
                                        try:
                                            value_577 = local_t2p_l1580_1909955480_568.get()
                                            _stmt_stack[-1].append(value_577)
                                            raise _Thrown("_exception_e18b50ad06c684", value_577, True)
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
                        except BaseException as value_74:
                            value_73 = value_74
                        if not isinstance(value_73, (_Exit, _Abort)):
                            try:
                                with _Unwinding(state, value_73):
                                    _stmt_stack.append([])
                                    try:
                                        value_578 = local_t2p_l1538_ad9b9c5e2f_66.get()
                                        _stmt_stack[-1].append(value_578)
                                        value_579 = _Cell(value_578)
                                        _stmt_stack[-1].append(value_579)
                                        value_580 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForOfClose_285116____88fcd48c70(state, value_579)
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
                            except BaseException as value_74:
                                value_73 = value_74
                        if value_73 is not None:
                            raise value_73
            _stmt_stack.append([])
            try:
                value_581 = local_t2p_l1533_4e7cc570f9_14.get()
                _stmt_stack[-1].append(value_581)
                value_582 = _Cell(value_581)
                _stmt_stack[-1].append(value_582)
                value_583 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_582)
                _stmt_stack[-1].append(value_583)
                value_584 = _Cell(value_583)
                _stmt_stack[-1].append(value_584)
                value_585 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_584)
                if value_585:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_586 = local_t2p_l1533_4e7cc570f9_14.get()
                                _stmt_stack[-1].append(value_586)
                                value_587 = _Cell(value_586)
                                _stmt_stack[-1].append(value_587)
                                value_588 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_587)
                                _stmt_stack[-1].append(value_588)
                                local_t2p_l1582_c8f5bd2fef_588 = value_588
                                _roots.scopes[-1].append(local_t2p_l1582_c8f5bd2fef_588)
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
                                value_590 = local_t2p_l1582_c8f5bd2fef_588
                                value_591 = _Cell(value_590)
                                _stmt_stack[-1].append(value_591)
                                value_592 = "then"
                                value_593 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_592,))
                                _stmt_stack[-1].append(value_593)
                                value_594 = _Cell(value_593)
                                _stmt_stack[-1].append(value_594)
                                value_595 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_591, value_594)
                                _stmt_stack[-1].append(value_595)
                                local_t2p_l1583_a645ce4491_595 = value_595
                                _roots.scopes[-1].append(local_t2p_l1583_a645ce4491_595)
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
                                value_597 = local_t2p_l1582_c8f5bd2fef_588
                                value_598 = _Cell(value_597)
                                _stmt_stack[-1].append(value_598)
                                value_599 = local_t2p_l1583_a645ce4491_595
                                value_600 = _Cell(value_599)
                                _stmt_stack[-1].append(value_600)
                                value_601 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_598, value_600)
                                _stmt_stack[-1].append(value_601)
                                local_t2p_l1584_dc044e874b_601 = value_601
                                _roots.scopes[-1].append(local_t2p_l1584_dc044e874b_601)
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
                            value_603 = local_t2p_l1584_dc044e874b_601
                            value_604 = _Cell(value_603)
                            _stmt_stack[-1].append(value_604)
                            value_605 = local_t2p_l1582_c8f5bd2fef_588
                            value_606 = _Cell(value_605)
                            _stmt_stack[-1].append(value_606)
                            value_607 = local_t2p_l1583_a645ce4491_595
                            value_608 = _Cell(value_607)
                            _stmt_stack[-1].append(value_608)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_609 = _Cell("")
                                    _stmt_stack[-1].append(value_609)
                                    value_610 = _Cell(0.0)
                                    _stmt_stack[-1].append(value_610)
                                    value_611 = _Cell("() => {\n                    return payload;\n                }")
                                    _stmt_stack[-1].append(value_611)
                                    value_612 = _Cell(False)
                                    _stmt_stack[-1].append(value_612)
                                    value_613 = _Cell(True)
                                    _stmt_stack[-1].append(value_613)
                                    value_614 = local_t2p_l1529_2cdfe32e2a_4.get()
                                    _stmt_stack[-1].append(value_614)
                                    value_615 = _Cell(value_614)
                                    _stmt_stack[-1].append(value_615)
                                    def value_616(capture0):
                                        def invoke(argument1, argument2, argument3, argument4):
                                            return unit_31a6101285ef.fn____npm_cache_packages_e149b34141797f1bdf_e57d2c15f5(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                        def clone():
                                            value_617 = capture0.get()
                                            value_618 = _storage._copy_e18b50ad06c684(value_617, True)
                                            value_619 = _Cell(value_618)
                                            return value_616(value_619)
                                        return _Function(unit_31a6101285ef.fn____npm_cache_packages_e149b34141797f1bdf_e57d2c15f5, invoke, clone, state._function_code(unit_31a6101285ef.fn____npm_cache_packages_e149b34141797f1bdf_e57d2c15f5), (state, capture0,))
                                    value_620 = _roots.keep(value_616(value_615))
                                    value_621 = _Cell(value_620)
                                    _stmt_stack[-1].append(value_621)
                                    value_622 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_609, value_610, value_611, value_612, value_613, value_621)
                                    _stmt_stack[-1].append(value_622)
                                    value_623 = _Cell(value_622)
                                    _stmt_stack[-1].append(value_623)
                                    value_624 = _roots.keep(_Vector([value_623], 1))
                                    local_t2p_l1585_321631bf4c_624 = _roots.bind(_Cell(value_624))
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
                                value_626 = _roots.keep(local_t2p_l1585_321631bf4c_624)
                                value_627 = value_626
                            value_628 = _Cell(value_627)
                            _stmt_stack[-1].append(value_628)
                            value_629 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_604, value_606, value_608, value_628)
                            _stmt_stack[-1].append(value_629)
                            value_630 = value_629
                        raise _Return(value_630)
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
                value_631 = local_t2p_l1529_2cdfe32e2a_4.get()
                _stmt_stack[-1].append(value_631)
                raise _Return(value_631)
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
                value_632 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_632)
                raise _Return(value_632)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_6a9cb2fe7c = False
def fn____npm_cache_packages_e149b34141797f1bdf_6a9cb2fe7c(state, local_t2p_l1601_90253dd017_0, local_t2p_l1602_96c3d7e989_1, local_t2p_l1603_f1dcd035a8_2, local_t2p_l1604_f70011fe1b_3, local_t2p_l1605_60750d9a57_4, local_t2p_l1606_9baef8b129_5):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_6a9cb2fe7c"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_6a9cb2fe7c, unit_2128f912f635, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_6a9cb2fe7c:
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_c as unit_2128f912f635
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_6a9cb2fe7c = True
    with state._heap.frame(state, (local_t2p_l1601_90253dd017_0, local_t2p_l1602_96c3d7e989_1, local_t2p_l1603_f1dcd035a8_2, local_t2p_l1604_f70011fe1b_3, local_t2p_l1605_60750d9a57_4, local_t2p_l1606_9baef8b129_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l1601_90253dd017_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l1602_96c3d7e989_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l1606_9baef8b129_5.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l1603_f1dcd035a8_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l1604_f70011fe1b_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l1606_9baef8b129_5.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(0.0)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_18, value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_2128f912f635.fn____npm_cache_packages_e149b34141797f1bdf_d95d82675a(state, value_8, value_10, value_12, value_14, value_16, value_21)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_a76c6f7848 = False
def fn____npm_cache_packages_e149b34141797f1bdf_a76c6f7848(state, local_t2p_l1850_2aec6ece6e_0) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_a76c6f7848"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_a76c6f7848, unit_3d0c4d3b503e, unit_73e301235121, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d2a563a02b60, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_a76c6f7848:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_9 as unit_d2a563a02b60
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_a76c6f7848 = True
    with state._heap.frame(state, (local_t2p_l1850_2aec6ece6e_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l1850_2aec6ece6e_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_4 = local_t2p_l1850_2aec6ece6e_0.get()
                        _stmt_stack[-1].append(value_4)
                        value_5 = _Cell(value_4)
                        _stmt_stack[-1].append(value_5)
                        value_6 = _Cell("inst_5592")
                        _stmt_stack[-1].append(value_6)
                        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_5, value_6)
                        _stmt_stack[-1].append(value_7)
                        value_8 = _Cell(value_7)
                        _stmt_stack[-1].append(value_8)
                        value_9 = _Cell("_zod")
                        _stmt_stack[-1].append(value_9)
                        value_10 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_8, value_9)
                        _stmt_stack[-1].append(value_10)
                        local_t2p_l1851_a3abf82a2e_10 = value_10
                        _roots.scopes[-1].append(local_t2p_l1851_a3abf82a2e_10)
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
                        value_12 = local_t2p_l1851_a3abf82a2e_10
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = "run"
                        value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_14,))
                        _stmt_stack[-1].append(value_15)
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_13, value_16)
                        _stmt_stack[-1].append(value_17)
                        local_t2p_l1852_16a853ecf2_17 = value_17
                        _roots.scopes[-1].append(local_t2p_l1852_16a853ecf2_17)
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
                        value_19 = local_t2p_l1851_a3abf82a2e_10
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = local_t2p_l1852_16a853ecf2_17
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_20, value_22)
                        _stmt_stack[-1].append(value_23)
                        local_t2p_l1853_8f5ffdd6e7_23 = value_23
                        _roots.scopes[-1].append(local_t2p_l1853_8f5ffdd6e7_23)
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
                    value_25 = local_t2p_l1853_8f5ffdd6e7_23
                    value_26 = _Cell(value_25)
                    _stmt_stack[-1].append(value_26)
                    value_27 = local_t2p_l1851_a3abf82a2e_10
                    value_28 = _Cell(value_27)
                    _stmt_stack[-1].append(value_28)
                    value_29 = local_t2p_l1852_16a853ecf2_17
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
                                    local_t2p_l1854_9627dafb4c_31 = value_31
                                    _roots.scopes[-1].append(local_t2p_l1854_9627dafb4c_31)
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
                                    value_33 = local_t2p_l1854_9627dafb4c_31
                                    value_34 = _Cell(value_33)
                                    _stmt_stack[-1].append(value_34)
                                    value_35 = _Cell("value")
                                    _stmt_stack[-1].append(value_35)
                                    value_36 = local_t2p_l1850_2aec6ece6e_0.get()
                                    _stmt_stack[-1].append(value_36)
                                    value_37 = _Cell(value_36)
                                    _stmt_stack[-1].append(value_37)
                                    value_38 = _Cell("value_5598")
                                    _stmt_stack[-1].append(value_38)
                                    value_39 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_37, value_38)
                                    _stmt_stack[-1].append(value_39)
                                    value_40 = _Cell(value_39)
                                    _stmt_stack[-1].append(value_40)
                                    value_41 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_34, value_35, value_40)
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
                                    value_42 = local_t2p_l1854_9627dafb4c_31
                                    value_43 = _Cell(value_42)
                                    _stmt_stack[-1].append(value_43)
                                    value_44 = _Cell("issues")
                                    _stmt_stack[-1].append(value_44)
                                    with _roots.heap.scope_context:
                                        try:
                                            value_45 = _Vector([], 0)
                                            local_t2p_l1855_109a78123b_45 = _roots.bind(_Cell(value_45))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_47 = _roots.keep(local_t2p_l1855_109a78123b_45)
                                        value_48 = value_47
                                    value_49 = _Cell(value_48)
                                    _stmt_stack[-1].append(value_49)
                                    value_50 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_49)
                                    _stmt_stack[-1].append(value_50)
                                    value_51 = _Cell(value_50)
                                    _stmt_stack[-1].append(value_51)
                                    value_52 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_43, value_44, value_51)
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
                                value_53 = local_t2p_l1854_9627dafb4c_31
                                value_54 = value_53
                            value_55 = _Cell(value_54)
                            _stmt_stack[-1].append(value_55)
                            value_56 = local_t2p_l1850_2aec6ece6e_0.get()
                            _stmt_stack[-1].append(value_56)
                            value_57 = _Cell(value_56)
                            _stmt_stack[-1].append(value_57)
                            value_58 = _Cell("ctx_5617")
                            _stmt_stack[-1].append(value_58)
                            value_59 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_57, value_58)
                            _stmt_stack[-1].append(value_59)
                            value_60 = _Cell(value_59)
                            _stmt_stack[-1].append(value_60)
                            value_61 = _roots.keep(_Vector([value_55, value_60], 2))
                            local_t2p_l1856_7b4f91d086_61 = _roots.bind(_Cell(value_61))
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
                        value_63 = _roots.keep(local_t2p_l1856_7b4f91d086_61)
                        value_64 = value_63
                    value_65 = _Cell(value_64)
                    _stmt_stack[-1].append(value_65)
                    value_66 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_26, value_28, value_30, value_65)
                    _stmt_stack[-1].append(value_66)
                    value_67 = value_66
                value_68 = _Cell(value_67)
                _stmt_stack[-1].append(value_68)
                value_69 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_3, value_68)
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
                value_70 = local_t2p_l1850_2aec6ece6e_0.get()
                _stmt_stack[-1].append(value_70)
                value_71 = _Cell(value_70)
                _stmt_stack[-1].append(value_71)
                def value_72():
                    def invoke(argument0):
                        return unit_d2a563a02b60.fn____npm_cache_packages_e149b34141797f1bdf_309c5bee08(state, _Cell(argument0))
                    def clone():
                        return value_72()
                    return _Function(unit_d2a563a02b60.fn____npm_cache_packages_e149b34141797f1bdf_309c5bee08, invoke, clone, state._function_code(unit_d2a563a02b60.fn____npm_cache_packages_e149b34141797f1bdf_309c5bee08), (state, ))
                value_73 = _roots.keep(value_72())
                value_74 = _Cell(value_73)
                _stmt_stack[-1].append(value_74)
                value_75 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_71, value_74)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_02ac478971 = False
def fn____npm_cache_packages_e149b34141797f1bdf_02ac478971(state, local_t2p_l2016_ca709060e8_0, local_t2p_l2017_f3861869a8_1, local_t2p_l2018_b7ee36701f_2, local_t2p_l2019_15fb981a03_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_02ac478971"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_02ac478971, unit_4232b63ffcb1, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_02ac478971:
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_b as unit_4232b63ffcb1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_02ac478971 = True
    with state._heap.frame(state, (local_t2p_l2016_ca709060e8_0, local_t2p_l2017_f3861869a8_1, local_t2p_l2018_b7ee36701f_2, local_t2p_l2019_15fb981a03_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l2017_f3861869a8_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l2019_15fb981a03_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l2016_ca709060e8_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l2019_15fb981a03_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_4232b63ffcb1.fn____npm_cache_packages_e149b34141797f1bdf_8b544dae47(state, value_6, value_8, value_10, value_15)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_3a441edfeb = False
def fn____npm_cache_packages_e149b34141797f1bdf_3a441edfeb(state, local_t2p_l2175_b072bcca05_0, local_t2p_l2176_62e1e9d264_1, local_t2p_l2177_1529e6bfb8_2, local_t2p_l2178_38b58ab1e0_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_3a441edfeb"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_3a441edfeb, unit_3d8dc11f01f2, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_3a441edfeb:
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_5 as unit_3d8dc11f01f2
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_3a441edfeb = True
    with state._heap.frame(state, (local_t2p_l2175_b072bcca05_0, local_t2p_l2176_62e1e9d264_1, local_t2p_l2177_1529e6bfb8_2, local_t2p_l2178_38b58ab1e0_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l2178_38b58ab1e0_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l2175_b072bcca05_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l2176_62e1e9d264_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l2178_38b58ab1e0_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l2178_38b58ab1e0_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_3d8dc11f01f2.fn____npm_cache_packages_e149b34141797f1bdf_5f6f39eaf5(state, value_6, value_8, value_10, value_15, value_20)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_19e459b715 = False
def fn____npm_cache_packages_e149b34141797f1bdf_19e459b715(state, local_t2p_l2196_3c6419624f_0, local_t2p_l2197_874d0bf6f4_1, local_t2p_l2198_0cc618c779_2, local_t2p_l2199_cf8cf7ed6a_3, local_t2p_l2200_6ccf5f0f22_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_19e459b715"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_19e459b715, unit_0fd696333616, unit_5f1acd6a945c, unit_7b3fe7ddb961, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_cf4162918c00, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_19e459b715:
        from pcc_npm_zod.units.v4.core import regexes_101d5256ec as unit_0fd696333616
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_npm_zod.units.v4.core import schemas_204971f2e2 as unit_cf4162918c00
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_19e459b715 = True
    with state._heap.frame(state, (local_t2p_l2196_3c6419624f_0, local_t2p_l2197_874d0bf6f4_1, local_t2p_l2198_0cc618c779_2, local_t2p_l2199_cf8cf7ed6a_3, local_t2p_l2200_6ccf5f0f22_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_6 = local_t2p_l2200_6ccf5f0f22_4.get()
                        _stmt_stack[-1].append(value_6)
                        value_7 = _Cell(value_6)
                        _stmt_stack[-1].append(value_7)
                        value_8 = _Cell("pattern")
                        _stmt_stack[-1].append(value_8)
                        value_9 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_7, value_8)
                        _stmt_stack[-1].append(value_9)
                        local_t2p_l2201_f1a41e2beb_9 = value_9
                        _roots.scopes[-1].append(local_t2p_l2201_f1a41e2beb_9)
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
                    value_11 = local_t2p_l2201_f1a41e2beb_9
                    value_12 = value_11.tag
                    value_13 = value_12 == 0
                    value_14 = value_13
                    if not value_13:
                        value_15 = local_t2p_l2201_f1a41e2beb_9
                        value_16 = value_15.tag
                        value_17 = value_16 == 1
                        value_14 = value_17
                    if value_14:
                        with _roots.heap.scope_context:
                            try:
                                value_19 = local_t2p_l2200_6ccf5f0f22_4.get()
                                local_t2p_l2202_b1dbdc3107_19 = value_19
                                _roots.scopes[-1].append(local_t2p_l2202_b1dbdc3107_19)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            try:
                                value_21 = "pattern"
                                value_22 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_21,))
                                local_t2p_l2203_03124d8564_22 = value_22
                                _roots.scopes[-1].append(local_t2p_l2203_03124d8564_22)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_24 = state.global____npm_cache_packages_e149b34141797f1bdf_9c2d3e7814.get()
                                    _stmt_stack[-1].append(value_24)
                                    value_25 = _Cell(value_24)
                                    _stmt_stack[-1].append(value_25)
                                    value_26 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_25)
                                    _stmt_stack[-1].append(value_26)
                                    value_27 = _Cell(value_26)
                                    _stmt_stack[-1].append(value_27)
                                    value_28 = _Cell("ulid")
                                    _stmt_stack[-1].append(value_28)
                                    value_29 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_27, value_28)
                                    _stmt_stack[-1].append(value_29)
                                    local_t2p_l2204_b1cee2ea92_29 = value_29
                                    _roots.scopes[-1].append(local_t2p_l2204_b1cee2ea92_29)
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
                                    value_31 = local_t2p_l2202_b1dbdc3107_19
                                    value_32 = _Cell(value_31)
                                    _stmt_stack[-1].append(value_32)
                                    value_33 = local_t2p_l2203_03124d8564_22
                                    value_34 = _Cell(value_33)
                                    _stmt_stack[-1].append(value_34)
                                    value_35 = local_t2p_l2204_b1cee2ea92_29
                                    value_36 = _Cell(value_35)
                                    _stmt_stack[-1].append(value_36)
                                    value_37 = _Cell(True)
                                    _stmt_stack[-1].append(value_37)
                                    value_38 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_32, value_34, value_36, value_37)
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
                                value_39 = local_t2p_l2204_b1cee2ea92_29
                                value_40 = value_39
                            value_41 = _roots.keep(value_40)
                        value_18 = value_41
                    else:
                        value_42 = local_t2p_l2201_f1a41e2beb_9
                        value_18 = value_42
                    value_43 = _roots.keep(value_18)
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
                        value_44 = state.global____npm_cache_packages_e149b34141797f1bdf_5ea312309b.get()
                        _stmt_stack[-1].append(value_44)
                        value_45 = _Cell(value_44)
                        _stmt_stack[-1].append(value_45)
                        value_46 = _Cell("$ZodStringFormat")
                        _stmt_stack[-1].append(value_46)
                        value_47 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_45, value_46)
                        _stmt_stack[-1].append(value_47)
                        local_t2p_l2205_6b8e7f2aa9_47 = value_47
                        _roots.scopes[-1].append(local_t2p_l2205_6b8e7f2aa9_47)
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
                        value_49 = local_t2p_l2205_6b8e7f2aa9_47
                        value_50 = _Cell(value_49)
                        _stmt_stack[-1].append(value_50)
                        value_51 = "init"
                        value_52 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_51,))
                        _stmt_stack[-1].append(value_52)
                        value_53 = _Cell(value_52)
                        _stmt_stack[-1].append(value_53)
                        value_54 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_50, value_53)
                        _stmt_stack[-1].append(value_54)
                        local_t2p_l2206_50b2a06aa9_54 = value_54
                        _roots.scopes[-1].append(local_t2p_l2206_50b2a06aa9_54)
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
                        value_56 = local_t2p_l2205_6b8e7f2aa9_47
                        value_57 = _Cell(value_56)
                        _stmt_stack[-1].append(value_57)
                        value_58 = local_t2p_l2206_50b2a06aa9_54
                        value_59 = _Cell(value_58)
                        _stmt_stack[-1].append(value_59)
                        value_60 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_57, value_59)
                        _stmt_stack[-1].append(value_60)
                        local_t2p_l2207_7e6b794f58_60 = value_60
                        _roots.scopes[-1].append(local_t2p_l2207_7e6b794f58_60)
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
                    value_62 = local_t2p_l2207_7e6b794f58_60
                    value_63 = _Cell(value_62)
                    _stmt_stack[-1].append(value_63)
                    value_64 = local_t2p_l2205_6b8e7f2aa9_47
                    value_65 = _Cell(value_64)
                    _stmt_stack[-1].append(value_65)
                    value_66 = local_t2p_l2206_50b2a06aa9_54
                    value_67 = _Cell(value_66)
                    _stmt_stack[-1].append(value_67)
                    with _roots.heap.scope_context:
                        try:
                            value_68 = local_t2p_l2199_cf8cf7ed6a_3.get()
                            value_69 = _Cell(value_68)
                            value_70 = local_t2p_l2200_6ccf5f0f22_4.get()
                            value_71 = _Cell(value_70)
                            value_72 = _Vector([value_69, value_71], 2)
                            local_t2p_l2208_2e513eded3_72 = _roots.bind(_Cell(value_72))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_74 = _roots.keep(local_t2p_l2208_2e513eded3_72)
                        value_75 = value_74
                    value_76 = _Cell(value_75)
                    _stmt_stack[-1].append(value_76)
                    value_77 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_63, value_65, value_67, value_76)
                    _stmt_stack[-1].append(value_77)
                    value_78 = value_77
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
                value_79 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_79)
                return value_79
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_7f6ea19205 = False
def fn____npm_cache_packages_e149b34141797f1bdf_7f6ea19205(state, local_t2p_l2302_1c26a75962_0, local_t2p_l2303_3138060387_1, local_t2p_l2304_d2981250c3_2, local_t2p_l2305_2b7feb29ae_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_7f6ea19205"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_7f6ea19205, unit_571c9e1ba29a, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_7f6ea19205:
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_2 as unit_571c9e1ba29a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_7f6ea19205 = True
    with state._heap.frame(state, (local_t2p_l2302_1c26a75962_0, local_t2p_l2303_3138060387_1, local_t2p_l2304_d2981250c3_2, local_t2p_l2305_2b7feb29ae_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l2305_2b7feb29ae_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l2302_1c26a75962_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l2303_3138060387_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l2305_2b7feb29ae_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l2305_2b7feb29ae_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_571c9e1ba29a.fn____npm_cache_packages_e149b34141797f1bdf_3104e1c723(state, value_6, value_8, value_10, value_15, value_20)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_d92750387c = False
def fn____npm_cache_packages_e149b34141797f1bdf_d92750387c(state, local_t2p_l2420_5f8d40f5de_0, local_t2p_l2421_01107d367e_1, local_t2p_l2422_d11a2ed80d_2, local_t2p_l2423_81d544b1c5_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_d92750387c"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_d92750387c, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_d92750387c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_d92750387c = True
    with state._heap.frame(state, (local_t2p_l2420_5f8d40f5de_0, local_t2p_l2421_01107d367e_1, local_t2p_l2422_d11a2ed80d_2, local_t2p_l2423_81d544b1c5_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l2421_01107d367e_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l2423_81d544b1c5_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l2420_5f8d40f5de_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l2423_81d544b1c5_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = fn____npm_cache_packages_e149b34141797f1bdf_55cceda32b(state, value_6, value_8, value_10, value_15)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_15cb874eba = False
def fn____npm_cache_packages_e149b34141797f1bdf_15cb874eba(state, local_t2p_l2462_b2c53a0912_0, local_t2p_l2463_2848b3f9ca_1, local_t2p_l2464_84c289acfe_2, local_t2p_l2465_780bb27ad6_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_15cb874eba"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_15cb874eba, unit_af5bb352bec5, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_15cb874eba:
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_6 as unit_af5bb352bec5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_15cb874eba = True
    with state._heap.frame(state, (local_t2p_l2462_b2c53a0912_0, local_t2p_l2463_2848b3f9ca_1, local_t2p_l2464_84c289acfe_2, local_t2p_l2465_780bb27ad6_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l2463_2848b3f9ca_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l2465_780bb27ad6_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l2462_b2c53a0912_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l2465_780bb27ad6_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_af5bb352bec5.fn____npm_cache_packages_e149b34141797f1bdf_95d8249923(state, value_6, value_8, value_10, value_15)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_adf4f2fbd8 = False
def fn____npm_cache_packages_e149b34141797f1bdf_adf4f2fbd8(state, local_t2p_l2716_054f26c0c1_0, local_t2p_l2717_54581630c9_1, local_t2p_l2718_f163cd2b53_2, local_t2p_l2719_2e5d3ec7e6_3, local_t2p_l2720_85a5ab0bdf_4, local_t2p_l2721_d5b2e90a01_5):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_adf4f2fbd8"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_adf4f2fbd8, unit_c5fed1039dd5, unit_ed7ded5195a6
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_adf4f2fbd8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_4 as unit_ed7ded5195a6
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_adf4f2fbd8 = True
    with state._heap.frame(state, (local_t2p_l2716_054f26c0c1_0, local_t2p_l2717_54581630c9_1, local_t2p_l2718_f163cd2b53_2, local_t2p_l2719_2e5d3ec7e6_3, local_t2p_l2720_85a5ab0bdf_4, local_t2p_l2721_d5b2e90a01_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l2716_054f26c0c1_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l2717_54581630c9_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l2721_d5b2e90a01_5.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l2718_f163cd2b53_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l2719_2e5d3ec7e6_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l2721_d5b2e90a01_5.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(0.0)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_18, value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_ed7ded5195a6.fn____npm_cache_packages_e149b34141797f1bdf_ae0dab25c9(state, value_8, value_10, value_12, value_14, value_16, value_21)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_5df4940f02 = False
def fn____npm_cache_packages_e149b34141797f1bdf_5df4940f02(state, local_t2p_l2738_8852c151a6_0, local_t2p_l2739_4a749b00f8_1, local_t2p_l2740_876a097b68_2, local_t2p_l2741_3ccf936f28_3, local_t2p_l2742_38df97f94f_4, local_t2p_l2743_d8c6c99868_5, local_t2p_l2744_9172d369a0_6):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_5df4940f02"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_5df4940f02, unit_232313f05355, unit_3d0c4d3b503e, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_5df4940f02:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_5df4940f02 = True
    with state._heap.frame(state, (local_t2p_l2738_8852c151a6_0, local_t2p_l2739_4a749b00f8_1, local_t2p_l2740_876a097b68_2, local_t2p_l2741_3ccf936f28_3, local_t2p_l2742_38df97f94f_4, local_t2p_l2743_d8c6c99868_5, local_t2p_l2744_9172d369a0_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = _Cell("input")
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(False)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_8, value_9)
                _stmt_stack[-1].append(value_10)
                local_t2p_l2745_c3a590ed24_10 = _roots.bind(_Cell(value_10))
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
                value_12 = _Cell("received")
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(False)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                local_t2p_l2746_7441c9b066_14 = _roots.bind(_Cell(value_14))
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
                value_16 = local_t2p_l2739_4a749b00f8_1.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell("coerce")
                _stmt_stack[-1].append(value_18)
                value_19 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_20)
                if value_21:
                    with _roots.heap.statement_context:
                        value_22 = None
                        try:
                            try:
                                with _roots.heap.statement_context:
                                    with _roots.heap.scope_context:
                                        try:
                                            value_24 = local_t2p_l2743_d8c6c99868_5.get()
                                            local_t2p_l2747_90802e0a88_24 = _roots.bind(_Cell(value_24))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        try:
                                            value_26 = "value"
                                            value_27 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_26,))
                                            local_t2p_l2748_e8f13c4662_27 = _roots.bind(_Cell(value_27))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        def value_29():
                                            with _roots.heap.scope_context:
                                                with _roots.heap.statement_context:
                                                    value_30 = _Cell("Number")
                                                    _stmt_stack[-1].append(value_30)
                                                    value_31 = _Cell(True)
                                                    _stmt_stack[-1].append(value_31)
                                                    value_32 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_30, value_31)
                                                    _stmt_stack[-1].append(value_32)
                                                    value_33 = _Cell(value_32)
                                                    _stmt_stack[-1].append(value_33)
                                                    value_34 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                    _stmt_stack[-1].append(value_34)
                                                    value_35 = _Cell(value_34)
                                                    _stmt_stack[-1].append(value_35)
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            value_36 = local_t2p_l2743_d8c6c99868_5.get()
                                                            _stmt_stack[-1].append(value_36)
                                                            value_37 = _Cell(value_36)
                                                            _stmt_stack[-1].append(value_37)
                                                            value_38 = _Cell("value")
                                                            _stmt_stack[-1].append(value_38)
                                                            value_39 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_37, value_38)
                                                            _stmt_stack[-1].append(value_39)
                                                            value_40 = _Cell(value_39)
                                                            _stmt_stack[-1].append(value_40)
                                                            value_41 = _roots.keep(_Vector([value_40], 1))
                                                            local_t2p_l2749_60afa86d19_41 = _roots.bind(_Cell(value_41))
                                                        value_43 = _roots.keep(local_t2p_l2749_60afa86d19_41)
                                                        value_44 = value_43
                                                    value_45 = _Cell(value_44)
                                                    _stmt_stack[-1].append(value_45)
                                                    value_46 = _Cell("Number")
                                                    _stmt_stack[-1].append(value_46)
                                                    value_47 = _Cell(True)
                                                    _stmt_stack[-1].append(value_47)
                                                    value_48 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_33, value_35, value_45, value_46, value_47)
                                                    _stmt_stack[-1].append(value_48)
                                                    local_t2p_l2750_14e7bdb24f_48 = value_48
                                                    _roots.scopes[-1].append(local_t2p_l2750_14e7bdb24f_48)
                                                _stmt_stack.append([])
                                                try:
                                                    value_50 = local_t2p_l2747_90802e0a88_24.get()
                                                    _stmt_stack[-1].append(value_50)
                                                    value_51 = _Cell(value_50)
                                                    _stmt_stack[-1].append(value_51)
                                                    value_52 = local_t2p_l2748_e8f13c4662_27.get()
                                                    _stmt_stack[-1].append(value_52)
                                                    value_53 = _Cell(value_52)
                                                    _stmt_stack[-1].append(value_53)
                                                    value_54 = local_t2p_l2750_14e7bdb24f_48
                                                    value_55 = _Cell(value_54)
                                                    _stmt_stack[-1].append(value_55)
                                                    value_56 = _Cell(True)
                                                    _stmt_stack[-1].append(value_56)
                                                    value_57 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_51, value_53, value_55, value_56)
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
                                                value_58 = local_t2p_l2750_14e7bdb24f_48
                                                value_59 = value_58
                                            return value_59
                                        value_60 = _roots.keep(value_29())
                                        value_61 = value_60
                            except _Thrown as value_23:
                                if value_23.type_key == "_exception_e18b50ad06c684":
                                    with _roots.heap.scope_context:
                                        local_t2p_l2751_aff6bbbb2e_61 = _roots.bind(_Cell(value_23.value))
                                else:
                                    raise
                        except BaseException as value_23:
                            value_22 = value_23
                        if not isinstance(value_22, (_Exit, _Abort)):
                            try:
                                with _Unwinding(state, value_22):
                                    pass
                            except BaseException as value_23:
                                value_22 = value_23
                        if value_22 is not None:
                            raise value_22
                else:
                    pass
            _stmt_stack.append([])
            try:
                value_63 = local_t2p_l2745_c3a590ed24_10.get()
                _stmt_stack[-1].append(value_63)
                value_64 = _Cell(value_63)
                _stmt_stack[-1].append(value_64)
                value_65 = local_t2p_l2743_d8c6c99868_5.get()
                _stmt_stack[-1].append(value_65)
                value_66 = _Cell(value_65)
                _stmt_stack[-1].append(value_66)
                value_67 = _Cell("value")
                _stmt_stack[-1].append(value_67)
                value_68 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_66, value_67)
                _stmt_stack[-1].append(value_68)
                value_69 = _Cell(value_68)
                _stmt_stack[-1].append(value_69)
                value_70 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_64, value_69)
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
                        value_71 = local_t2p_l2745_c3a590ed24_10.get()
                        _stmt_stack[-1].append(value_71)
                        value_72 = _Cell(value_71)
                        _stmt_stack[-1].append(value_72)
                        value_73 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_72)
                        _stmt_stack[-1].append(value_73)
                        value_74 = _Cell(value_73)
                        _stmt_stack[-1].append(value_74)
                        value_75 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsTypeof_132606____0bac68399c(state, value_74)
                        value_76 = value_75
                        value_77 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_76,))
                        _stmt_stack[-1].append(value_77)
                        value_78 = _Cell(value_77)
                        _stmt_stack[-1].append(value_78)
                        value_79 = "number"
                        value_80 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_79,))
                        _stmt_stack[-1].append(value_80)
                        value_81 = _Cell(value_80)
                        _stmt_stack[-1].append(value_81)
                        value_82 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_78, value_81)
                        value_83 = value_82
                        value_84 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_83,))
                        _stmt_stack[-1].append(value_84)
                        local_t2p_l2752_685f9fc9f1_84 = _roots.bind(_Cell(value_84))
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
                        while True:
                            try:
                                value_86 = True
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            if not value_86:
                                break
                            try:
                                with _roots.heap.statement_context:
                                    value_87 = local_t2p_l2752_685f9fc9f1_84.get()
                                    _stmt_stack[-1].append(value_87)
                                    value_88 = _Cell(value_87)
                                    _stmt_stack[-1].append(value_88)
                                    value_89 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_88)
                                    if value_89:
                                        def value_90():
                                            with _roots.heap.statement_context:
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_91 = _Cell("Number")
                                                        _stmt_stack[-1].append(value_91)
                                                        value_92 = _Cell(True)
                                                        _stmt_stack[-1].append(value_92)
                                                        value_93 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_91, value_92)
                                                        _stmt_stack[-1].append(value_93)
                                                        local_t2p_l2753_88e58148f8_93 = value_93
                                                        _roots.scopes[-1].append(local_t2p_l2753_88e58148f8_93)
                                                    with _roots.heap.statement_context:
                                                        value_95 = local_t2p_l2753_88e58148f8_93
                                                        value_96 = _Cell(value_95)
                                                        _stmt_stack[-1].append(value_96)
                                                        value_97 = "isNaN"
                                                        value_98 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_97,))
                                                        _stmt_stack[-1].append(value_98)
                                                        value_99 = _Cell(value_98)
                                                        _stmt_stack[-1].append(value_99)
                                                        value_100 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_96, value_99)
                                                        _stmt_stack[-1].append(value_100)
                                                        local_t2p_l2754_1df047e3be_100 = value_100
                                                        _roots.scopes[-1].append(local_t2p_l2754_1df047e3be_100)
                                                    with _roots.heap.statement_context:
                                                        value_102 = local_t2p_l2753_88e58148f8_93
                                                        value_103 = _Cell(value_102)
                                                        _stmt_stack[-1].append(value_103)
                                                        value_104 = local_t2p_l2754_1df047e3be_100
                                                        value_105 = _Cell(value_104)
                                                        _stmt_stack[-1].append(value_105)
                                                        value_106 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_103, value_105)
                                                        _stmt_stack[-1].append(value_106)
                                                        local_t2p_l2755_79742ea864_106 = value_106
                                                        _roots.scopes[-1].append(local_t2p_l2755_79742ea864_106)
                                                    value_108 = local_t2p_l2755_79742ea864_106
                                                    value_109 = _Cell(value_108)
                                                    _stmt_stack[-1].append(value_109)
                                                    value_110 = local_t2p_l2753_88e58148f8_93
                                                    value_111 = _Cell(value_110)
                                                    _stmt_stack[-1].append(value_111)
                                                    value_112 = local_t2p_l2754_1df047e3be_100
                                                    value_113 = _Cell(value_112)
                                                    _stmt_stack[-1].append(value_113)
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            value_114 = local_t2p_l2745_c3a590ed24_10.get()
                                                            _stmt_stack[-1].append(value_114)
                                                            value_115 = _Cell(value_114)
                                                            _stmt_stack[-1].append(value_115)
                                                            value_116 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_115)
                                                            _stmt_stack[-1].append(value_116)
                                                            value_117 = _Cell(value_116)
                                                            _stmt_stack[-1].append(value_117)
                                                            value_118 = _roots.keep(_Vector([value_117], 1))
                                                            local_t2p_l2756_a687941855_118 = _roots.bind(_Cell(value_118))
                                                        value_120 = _roots.keep(local_t2p_l2756_a687941855_118)
                                                        value_121 = value_120
                                                    value_122 = _Cell(value_121)
                                                    _stmt_stack[-1].append(value_122)
                                                    value_123 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_109, value_111, value_113, value_122)
                                                    _stmt_stack[-1].append(value_123)
                                                    value_124 = value_123
                                                value_125 = _Cell(value_124)
                                                _stmt_stack[-1].append(value_125)
                                                value_126 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_125)
                                                value_127 = not (value_126)
                                                value_128 = value_127
                                                value_129 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_128,))
                                                _stmt_stack[-1].append(value_129)
                                                local_t2p_l2752_685f9fc9f1_84.value = value_129
                                        value_90()
                                    else:
                                        def value_130():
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
                                        value_130()
                                with _roots.heap.statement_context:
                                    value_131 = local_t2p_l2752_685f9fc9f1_84.get()
                                    _stmt_stack[-1].append(value_131)
                                    value_132 = _Cell(value_131)
                                    _stmt_stack[-1].append(value_132)
                                    value_133 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_132)
                                    if value_133:
                                        def value_134():
                                            with _roots.heap.statement_context:
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_135 = _Cell("Number")
                                                        _stmt_stack[-1].append(value_135)
                                                        value_136 = _Cell(True)
                                                        _stmt_stack[-1].append(value_136)
                                                        value_137 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_135, value_136)
                                                        _stmt_stack[-1].append(value_137)
                                                        local_t2p_l2757_7ba9223c18_137 = value_137
                                                        _roots.scopes[-1].append(local_t2p_l2757_7ba9223c18_137)
                                                    with _roots.heap.statement_context:
                                                        value_139 = local_t2p_l2757_7ba9223c18_137
                                                        value_140 = _Cell(value_139)
                                                        _stmt_stack[-1].append(value_140)
                                                        value_141 = "isFinite"
                                                        value_142 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_141,))
                                                        _stmt_stack[-1].append(value_142)
                                                        value_143 = _Cell(value_142)
                                                        _stmt_stack[-1].append(value_143)
                                                        value_144 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_140, value_143)
                                                        _stmt_stack[-1].append(value_144)
                                                        local_t2p_l2758_f5d91774b8_144 = value_144
                                                        _roots.scopes[-1].append(local_t2p_l2758_f5d91774b8_144)
                                                    with _roots.heap.statement_context:
                                                        value_146 = local_t2p_l2757_7ba9223c18_137
                                                        value_147 = _Cell(value_146)
                                                        _stmt_stack[-1].append(value_147)
                                                        value_148 = local_t2p_l2758_f5d91774b8_144
                                                        value_149 = _Cell(value_148)
                                                        _stmt_stack[-1].append(value_149)
                                                        value_150 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_147, value_149)
                                                        _stmt_stack[-1].append(value_150)
                                                        local_t2p_l2759_472d1a6e05_150 = value_150
                                                        _roots.scopes[-1].append(local_t2p_l2759_472d1a6e05_150)
                                                    value_152 = local_t2p_l2759_472d1a6e05_150
                                                    value_153 = _Cell(value_152)
                                                    _stmt_stack[-1].append(value_153)
                                                    value_154 = local_t2p_l2757_7ba9223c18_137
                                                    value_155 = _Cell(value_154)
                                                    _stmt_stack[-1].append(value_155)
                                                    value_156 = local_t2p_l2758_f5d91774b8_144
                                                    value_157 = _Cell(value_156)
                                                    _stmt_stack[-1].append(value_157)
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            value_158 = local_t2p_l2745_c3a590ed24_10.get()
                                                            _stmt_stack[-1].append(value_158)
                                                            value_159 = _Cell(value_158)
                                                            _stmt_stack[-1].append(value_159)
                                                            value_160 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_159)
                                                            _stmt_stack[-1].append(value_160)
                                                            value_161 = _Cell(value_160)
                                                            _stmt_stack[-1].append(value_161)
                                                            value_162 = _roots.keep(_Vector([value_161], 1))
                                                            local_t2p_l2760_3893f0115c_162 = _roots.bind(_Cell(value_162))
                                                        value_164 = _roots.keep(local_t2p_l2760_3893f0115c_162)
                                                        value_165 = value_164
                                                    value_166 = _Cell(value_165)
                                                    _stmt_stack[-1].append(value_166)
                                                    value_167 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_153, value_155, value_157, value_166)
                                                    _stmt_stack[-1].append(value_167)
                                                    value_168 = value_167
                                                local_t2p_l2752_685f9fc9f1_84.value = value_168
                                        value_134()
                                    else:
                                        def value_169():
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
                                        value_169()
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
                    value_170 = local_t2p_l2752_685f9fc9f1_84.get()
                    _stmt_stack[-1].append(value_170)
                    value_171 = value_170
                value_172 = _Cell(value_171)
                _stmt_stack[-1].append(value_172)
                value_173 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_172)
                if value_173:
                    _stmt_stack.append([])
                    try:
                        value_174 = local_t2p_l2743_d8c6c99868_5.get()
                        _stmt_stack[-1].append(value_174)
                        raise _Return(value_174)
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
            _stmt_stack.append([])
            try:
                value_175 = local_t2p_l2746_7441c9b066_14.get()
                _stmt_stack[-1].append(value_175)
                value_176 = _Cell(value_175)
                _stmt_stack[-1].append(value_176)
                value_177 = local_t2p_l2745_c3a590ed24_10.get()
                _stmt_stack[-1].append(value_177)
                value_178 = _Cell(value_177)
                _stmt_stack[-1].append(value_178)
                value_179 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_178)
                _stmt_stack[-1].append(value_179)
                value_180 = _Cell(value_179)
                _stmt_stack[-1].append(value_180)
                value_181 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsTypeof_132606____0bac68399c(state, value_180)
                value_182 = value_181
                value_183 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_182,))
                _stmt_stack[-1].append(value_183)
                value_184 = _Cell(value_183)
                _stmt_stack[-1].append(value_184)
                value_185 = "number"
                value_186 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_185,))
                _stmt_stack[-1].append(value_186)
                value_187 = _Cell(value_186)
                _stmt_stack[-1].append(value_187)
                value_188 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_184, value_187)
                value_189 = value_188
                value_190 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_189,))
                _stmt_stack[-1].append(value_190)
                value_191 = _Cell(value_190)
                _stmt_stack[-1].append(value_191)
                value_192 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_191)
                if value_192:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_194 = _Cell("Number")
                            _stmt_stack[-1].append(value_194)
                            value_195 = _Cell(True)
                            _stmt_stack[-1].append(value_195)
                            value_196 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_194, value_195)
                            _stmt_stack[-1].append(value_196)
                            local_t2p_l2761_29827b4a27_196 = value_196
                            _roots.scopes[-1].append(local_t2p_l2761_29827b4a27_196)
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
                            value_198 = local_t2p_l2761_29827b4a27_196
                            value_199 = _Cell(value_198)
                            _stmt_stack[-1].append(value_199)
                            value_200 = "isNaN"
                            value_201 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_200,))
                            _stmt_stack[-1].append(value_201)
                            value_202 = _Cell(value_201)
                            _stmt_stack[-1].append(value_202)
                            value_203 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_199, value_202)
                            _stmt_stack[-1].append(value_203)
                            local_t2p_l2762_59a0f9d829_203 = value_203
                            _roots.scopes[-1].append(local_t2p_l2762_59a0f9d829_203)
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
                            value_205 = local_t2p_l2761_29827b4a27_196
                            value_206 = _Cell(value_205)
                            _stmt_stack[-1].append(value_206)
                            value_207 = local_t2p_l2762_59a0f9d829_203
                            value_208 = _Cell(value_207)
                            _stmt_stack[-1].append(value_208)
                            value_209 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_206, value_208)
                            _stmt_stack[-1].append(value_209)
                            local_t2p_l2763_b1d3a21de2_209 = value_209
                            _roots.scopes[-1].append(local_t2p_l2763_b1d3a21de2_209)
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
                        value_211 = local_t2p_l2763_b1d3a21de2_209
                        value_212 = _Cell(value_211)
                        _stmt_stack[-1].append(value_212)
                        value_213 = local_t2p_l2761_29827b4a27_196
                        value_214 = _Cell(value_213)
                        _stmt_stack[-1].append(value_214)
                        value_215 = local_t2p_l2762_59a0f9d829_203
                        value_216 = _Cell(value_215)
                        _stmt_stack[-1].append(value_216)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_217 = local_t2p_l2745_c3a590ed24_10.get()
                                _stmt_stack[-1].append(value_217)
                                value_218 = _Cell(value_217)
                                _stmt_stack[-1].append(value_218)
                                value_219 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_218)
                                _stmt_stack[-1].append(value_219)
                                value_220 = _Cell(value_219)
                                _stmt_stack[-1].append(value_220)
                                value_221 = _roots.keep(_Vector([value_220], 1))
                                local_t2p_l2764_72bd61a0ff_221 = _roots.bind(_Cell(value_221))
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
                            value_223 = _roots.keep(local_t2p_l2764_72bd61a0ff_221)
                            value_224 = value_223
                        value_225 = _Cell(value_224)
                        _stmt_stack[-1].append(value_225)
                        value_226 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_212, value_214, value_216, value_225)
                        _stmt_stack[-1].append(value_226)
                        value_227 = value_226
                    value_228 = _Cell(value_227)
                    _stmt_stack[-1].append(value_228)
                    value_229 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_228)
                    if value_229:
                        value_231 = "NaN"
                        value_232 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_231,))
                        _stmt_stack[-1].append(value_232)
                        value_230 = value_232
                    else:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_233 = _Cell("Number")
                                _stmt_stack[-1].append(value_233)
                                value_234 = _Cell(True)
                                _stmt_stack[-1].append(value_234)
                                value_235 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_233, value_234)
                                _stmt_stack[-1].append(value_235)
                                local_t2p_l2765_0ccec465b3_235 = value_235
                                _roots.scopes[-1].append(local_t2p_l2765_0ccec465b3_235)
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
                                value_237 = local_t2p_l2765_0ccec465b3_235
                                value_238 = _Cell(value_237)
                                _stmt_stack[-1].append(value_238)
                                value_239 = "isFinite"
                                value_240 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_239,))
                                _stmt_stack[-1].append(value_240)
                                value_241 = _Cell(value_240)
                                _stmt_stack[-1].append(value_241)
                                value_242 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_238, value_241)
                                _stmt_stack[-1].append(value_242)
                                local_t2p_l2766_626e1d221d_242 = value_242
                                _roots.scopes[-1].append(local_t2p_l2766_626e1d221d_242)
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
                                value_244 = local_t2p_l2765_0ccec465b3_235
                                value_245 = _Cell(value_244)
                                _stmt_stack[-1].append(value_245)
                                value_246 = local_t2p_l2766_626e1d221d_242
                                value_247 = _Cell(value_246)
                                _stmt_stack[-1].append(value_247)
                                value_248 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_245, value_247)
                                _stmt_stack[-1].append(value_248)
                                local_t2p_l2767_ae24c9406f_248 = value_248
                                _roots.scopes[-1].append(local_t2p_l2767_ae24c9406f_248)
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
                            value_250 = local_t2p_l2767_ae24c9406f_248
                            value_251 = _Cell(value_250)
                            _stmt_stack[-1].append(value_251)
                            value_252 = local_t2p_l2765_0ccec465b3_235
                            value_253 = _Cell(value_252)
                            _stmt_stack[-1].append(value_253)
                            value_254 = local_t2p_l2766_626e1d221d_242
                            value_255 = _Cell(value_254)
                            _stmt_stack[-1].append(value_255)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_256 = local_t2p_l2745_c3a590ed24_10.get()
                                    _stmt_stack[-1].append(value_256)
                                    value_257 = _Cell(value_256)
                                    _stmt_stack[-1].append(value_257)
                                    value_258 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_257)
                                    _stmt_stack[-1].append(value_258)
                                    value_259 = _Cell(value_258)
                                    _stmt_stack[-1].append(value_259)
                                    value_260 = _roots.keep(_Vector([value_259], 1))
                                    local_t2p_l2768_93acb6b521_260 = _roots.bind(_Cell(value_260))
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
                                value_262 = _roots.keep(local_t2p_l2768_93acb6b521_260)
                                value_263 = value_262
                            value_264 = _Cell(value_263)
                            _stmt_stack[-1].append(value_264)
                            value_265 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_251, value_253, value_255, value_264)
                            _stmt_stack[-1].append(value_265)
                            value_266 = value_265
                        value_267 = _Cell(value_266)
                        _stmt_stack[-1].append(value_267)
                        value_268 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_267)
                        value_269 = not (value_268)
                        value_270 = value_269
                        value_271 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_270,))
                        _stmt_stack[-1].append(value_271)
                        value_272 = _Cell(value_271)
                        _stmt_stack[-1].append(value_272)
                        value_273 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_272)
                        if value_273:
                            value_275 = _Cell("String")
                            _stmt_stack[-1].append(value_275)
                            value_276 = _Cell(True)
                            _stmt_stack[-1].append(value_276)
                            value_277 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_275, value_276)
                            _stmt_stack[-1].append(value_277)
                            value_278 = _Cell(value_277)
                            _stmt_stack[-1].append(value_278)
                            value_279 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                            _stmt_stack[-1].append(value_279)
                            value_280 = _Cell(value_279)
                            _stmt_stack[-1].append(value_280)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_281 = local_t2p_l2745_c3a590ed24_10.get()
                                    _stmt_stack[-1].append(value_281)
                                    value_282 = _Cell(value_281)
                                    _stmt_stack[-1].append(value_282)
                                    value_283 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_282)
                                    _stmt_stack[-1].append(value_283)
                                    value_284 = _Cell(value_283)
                                    _stmt_stack[-1].append(value_284)
                                    value_285 = _roots.keep(_Vector([value_284], 1))
                                    local_t2p_l2769_022f3063b1_285 = _roots.bind(_Cell(value_285))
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
                                value_287 = _roots.keep(local_t2p_l2769_022f3063b1_285)
                                value_288 = value_287
                            value_289 = _Cell(value_288)
                            _stmt_stack[-1].append(value_289)
                            value_290 = _Cell("String")
                            _stmt_stack[-1].append(value_290)
                            value_291 = _Cell(True)
                            _stmt_stack[-1].append(value_291)
                            value_292 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_278, value_280, value_289, value_290, value_291)
                            _stmt_stack[-1].append(value_292)
                            value_274 = value_292
                        else:
                            value_293 = _Cell("undefined")
                            _stmt_stack[-1].append(value_293)
                            value_294 = _Cell(True)
                            _stmt_stack[-1].append(value_294)
                            value_295 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_293, value_294)
                            _stmt_stack[-1].append(value_295)
                            value_274 = value_295
                        value_230 = value_274
                    value_193 = value_230
                else:
                    value_296 = _Cell("undefined")
                    _stmt_stack[-1].append(value_296)
                    value_297 = _Cell(True)
                    _stmt_stack[-1].append(value_297)
                    value_298 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_296, value_297)
                    _stmt_stack[-1].append(value_298)
                    value_193 = value_298
                value_299 = _Cell(value_193)
                _stmt_stack[-1].append(value_299)
                value_300 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_176, value_299)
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
                        value_301 = local_t2p_l2743_d8c6c99868_5.get()
                        _stmt_stack[-1].append(value_301)
                        value_302 = _Cell(value_301)
                        _stmt_stack[-1].append(value_302)
                        value_303 = _Cell("issues")
                        _stmt_stack[-1].append(value_303)
                        value_304 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_302, value_303)
                        _stmt_stack[-1].append(value_304)
                        local_t2p_l2770_a2500dc49a_304 = value_304
                        _roots.scopes[-1].append(local_t2p_l2770_a2500dc49a_304)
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
                        value_306 = local_t2p_l2770_a2500dc49a_304
                        value_307 = _Cell(value_306)
                        _stmt_stack[-1].append(value_307)
                        value_308 = "push"
                        value_309 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_308,))
                        _stmt_stack[-1].append(value_309)
                        value_310 = _Cell(value_309)
                        _stmt_stack[-1].append(value_310)
                        value_311 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_307, value_310)
                        _stmt_stack[-1].append(value_311)
                        local_t2p_l2771_750fd8f00f_311 = value_311
                        _roots.scopes[-1].append(local_t2p_l2771_750fd8f00f_311)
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
                        value_313 = local_t2p_l2770_a2500dc49a_304
                        value_314 = _Cell(value_313)
                        _stmt_stack[-1].append(value_314)
                        value_315 = local_t2p_l2771_750fd8f00f_311
                        value_316 = _Cell(value_315)
                        _stmt_stack[-1].append(value_316)
                        value_317 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_314, value_316)
                        _stmt_stack[-1].append(value_317)
                        local_t2p_l2772_2f3dbbb2c9_317 = value_317
                        _roots.scopes[-1].append(local_t2p_l2772_2f3dbbb2c9_317)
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
                    value_319 = local_t2p_l2772_2f3dbbb2c9_317
                    value_320 = _Cell(value_319)
                    _stmt_stack[-1].append(value_320)
                    value_321 = local_t2p_l2770_a2500dc49a_304
                    value_322 = _Cell(value_321)
                    _stmt_stack[-1].append(value_322)
                    value_323 = local_t2p_l2771_750fd8f00f_311
                    value_324 = _Cell(value_323)
                    _stmt_stack[-1].append(value_324)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_325 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                    _stmt_stack[-1].append(value_325)
                                    local_t2p_l2773_6a20345c5f_325 = value_325
                                    _roots.scopes[-1].append(local_t2p_l2773_6a20345c5f_325)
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
                                    value_327 = local_t2p_l2773_6a20345c5f_325
                                    value_328 = _Cell(value_327)
                                    _stmt_stack[-1].append(value_328)
                                    value_329 = _Cell("expected")
                                    _stmt_stack[-1].append(value_329)
                                    value_330 = "number"
                                    value_331 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_330,))
                                    _stmt_stack[-1].append(value_331)
                                    value_332 = _Cell(value_331)
                                    _stmt_stack[-1].append(value_332)
                                    value_333 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_328, value_329, value_332)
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
                                    value_334 = local_t2p_l2773_6a20345c5f_325
                                    value_335 = _Cell(value_334)
                                    _stmt_stack[-1].append(value_335)
                                    value_336 = _Cell("code")
                                    _stmt_stack[-1].append(value_336)
                                    value_337 = "invalid_type"
                                    value_338 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_337,))
                                    _stmt_stack[-1].append(value_338)
                                    value_339 = _Cell(value_338)
                                    _stmt_stack[-1].append(value_339)
                                    value_340 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_335, value_336, value_339)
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
                                    value_341 = local_t2p_l2773_6a20345c5f_325
                                    value_342 = _Cell(value_341)
                                    _stmt_stack[-1].append(value_342)
                                    value_343 = _Cell("input")
                                    _stmt_stack[-1].append(value_343)
                                    value_344 = local_t2p_l2745_c3a590ed24_10.get()
                                    _stmt_stack[-1].append(value_344)
                                    value_345 = _Cell(value_344)
                                    _stmt_stack[-1].append(value_345)
                                    value_346 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_345)
                                    _stmt_stack[-1].append(value_346)
                                    value_347 = _Cell(value_346)
                                    _stmt_stack[-1].append(value_347)
                                    value_348 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_342, value_343, value_347)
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
                                    value_349 = local_t2p_l2773_6a20345c5f_325
                                    value_350 = _Cell(value_349)
                                    _stmt_stack[-1].append(value_350)
                                    value_351 = _Cell("inst")
                                    _stmt_stack[-1].append(value_351)
                                    value_352 = local_t2p_l2738_8852c151a6_0.get()
                                    _stmt_stack[-1].append(value_352)
                                    value_353 = _Cell(value_352)
                                    _stmt_stack[-1].append(value_353)
                                    value_354 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_350, value_351, value_353)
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
                                    value_355 = local_t2p_l2773_6a20345c5f_325
                                    value_356 = _Cell(value_355)
                                    _stmt_stack[-1].append(value_356)
                                    value_357 = local_t2p_l2746_7441c9b066_14.get()
                                    _stmt_stack[-1].append(value_357)
                                    value_358 = _Cell(value_357)
                                    _stmt_stack[-1].append(value_358)
                                    value_359 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_358)
                                    _stmt_stack[-1].append(value_359)
                                    value_360 = _Cell(value_359)
                                    _stmt_stack[-1].append(value_360)
                                    value_361 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_360)
                                    if value_361:
                                        def value_363():
                                            with _roots.heap.scope_context:
                                                with _roots.heap.statement_context:
                                                    value_364 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                                    _stmt_stack[-1].append(value_364)
                                                    local_t2p_l2774_9c6f0d3278_364 = value_364
                                                    _roots.scopes[-1].append(local_t2p_l2774_9c6f0d3278_364)
                                                with _roots.heap.statement_context:
                                                    value_366 = local_t2p_l2774_9c6f0d3278_364
                                                    value_367 = _Cell(value_366)
                                                    _stmt_stack[-1].append(value_367)
                                                    value_368 = _Cell("received")
                                                    _stmt_stack[-1].append(value_368)
                                                    value_369 = local_t2p_l2746_7441c9b066_14.get()
                                                    _stmt_stack[-1].append(value_369)
                                                    value_370 = _Cell(value_369)
                                                    _stmt_stack[-1].append(value_370)
                                                    value_371 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_370)
                                                    _stmt_stack[-1].append(value_371)
                                                    value_372 = _Cell(value_371)
                                                    _stmt_stack[-1].append(value_372)
                                                    value_373 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_367, value_368, value_372)
                                                value_374 = local_t2p_l2774_9c6f0d3278_364
                                                value_375 = value_374
                                            return value_375
                                        value_376 = _roots.keep(value_363())
                                        value_362 = value_376
                                    else:
                                        def value_377():
                                            with _roots.heap.scope_context:
                                                with _roots.heap.statement_context:
                                                    value_378 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                                    _stmt_stack[-1].append(value_378)
                                                    local_t2p_l2775_f58ca8aef3_378 = value_378
                                                    _roots.scopes[-1].append(local_t2p_l2775_f58ca8aef3_378)
                                                value_380 = local_t2p_l2775_f58ca8aef3_378
                                                value_381 = value_380
                                            return value_381
                                        value_382 = _roots.keep(value_377())
                                        value_362 = value_382
                                    value_383 = _Cell(value_362)
                                    _stmt_stack[-1].append(value_383)
                                    value_384 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCopyDataProperties_3927_6916c1250d(state, value_356, value_383)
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
                                value_385 = local_t2p_l2773_6a20345c5f_325
                                value_386 = value_385
                            value_387 = _Cell(value_386)
                            _stmt_stack[-1].append(value_387)
                            value_388 = _roots.keep(_Vector([value_387], 1))
                            local_t2p_l2776_5b73c7619d_388 = _roots.bind(_Cell(value_388))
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
                        value_390 = _roots.keep(local_t2p_l2776_5b73c7619d_388)
                        value_391 = value_390
                    value_392 = _Cell(value_391)
                    _stmt_stack[-1].append(value_392)
                    value_393 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_320, value_322, value_324, value_392)
                    _stmt_stack[-1].append(value_393)
                    value_394 = value_393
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
                value_395 = local_t2p_l2743_d8c6c99868_5.get()
                _stmt_stack[-1].append(value_395)
                raise _Return(value_395)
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
                value_396 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_396)
                raise _Return(value_396)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_4d312a888b = False
def fn____npm_cache_packages_e149b34141797f1bdf_4d312a888b(state, local_t2p_l3056_654241a421_0, local_t2p_l3057_1f04b71e77_1, local_t2p_l3058_393c50e273_2, local_t2p_l3059_e17b1495a5_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_4d312a888b"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_4d312a888b, unit_4232b63ffcb1, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_4d312a888b:
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_b as unit_4232b63ffcb1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_4d312a888b = True
    with state._heap.frame(state, (local_t2p_l3056_654241a421_0, local_t2p_l3057_1f04b71e77_1, local_t2p_l3058_393c50e273_2, local_t2p_l3059_e17b1495a5_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l3059_e17b1495a5_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l3056_654241a421_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l3057_1f04b71e77_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l3059_e17b1495a5_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l3059_e17b1495a5_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_4232b63ffcb1.fn____npm_cache_packages_e149b34141797f1bdf_2e2a78e793(state, value_6, value_8, value_10, value_15, value_20)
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

def fn____npm_cache_packages_e149b34141797f1bdf_39e5cbdc60(state, local_t2p_l3060_d7dffe13b2_0, local_t2p_l3061_cc8022d6d4_1, local_t2p_l3062_fcd4418959_2, local_t2p_l3063_448bf3ad9f_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_39e5cbdc60"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_5 = local_t2p_l3063_448bf3ad9f_3.get()
            _leaf_result = value_5
            return _leaf_result
        finally:
            state._heap.poll((state, local_t2p_l3060_d7dffe13b2_0, local_t2p_l3061_cc8022d6d4_1, local_t2p_l3062_fcd4418959_2, local_t2p_l3063_448bf3ad9f_3, _leaf_result))

_linked_fn____npm_cache_packages_e149b34141797f1bdf_8e5b0969d2 = False
def fn____npm_cache_packages_e149b34141797f1bdf_8e5b0969d2(state, local_t2p_l3695_f68f722cfb_0, local_t2p_l3696_7c69511e53_1, local_t2p_l3697_0ed6e7213b_2, local_t2p_l3698_33bfa3e7a8_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_8e5b0969d2"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_8e5b0969d2, unit_2128f912f635, unit_232313f05355, unit_8bbb157562b1, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_8e5b0969d2:
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_c as unit_2128f912f635
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_8e5b0969d2 = True
    with state._heap.frame(state, (local_t2p_l3695_f68f722cfb_0, local_t2p_l3696_7c69511e53_1, local_t2p_l3697_0ed6e7213b_2, local_t2p_l3698_33bfa3e7a8_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_schemas_js:35017")
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("normalizeDef")
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(1.0)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell("function normalizeDef(def) {\n    const keys = Object.keys(def.shape);\n    const ownSymbols = Object.getOwnPropertySymbols(def.shape);\n    const symbolKeys = ownSymbols.length ? ownSymbols : NO_SYMBOL_KEYS;\n    // aliases `keys` when there are no symbols, so a string-only shape keeps one array\n    const allKeys = symbolKeys.length ? [...keys, ...symbolKeys] : keys;\n    for (const k of allKeys) {\n        if (!def.shape?.[k]?._zod?.traits?.has(\"$ZodType\")) {\n            throw new Error(`Invalid element at key \"${String(k)}\": expected a Zod schema`);\n        }\n    }\n    const okeys = util.optionalKeys(def.shape);\n    return {\n        ...def,\n        allKeys,\n        symbolKeys,\n        // string-only: handleCatchall matches it against `for...in`, which never yields a symbol\n        keySet: new Set(keys),\n        numKeys: keys.length,\n        optionalKeys: new Set(okeys),\n    };\n}")
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(True)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(True)
                _stmt_stack[-1].append(value_10)
                def value_11():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_2128f912f635.fn____npm_cache_packages_e149b34141797f1bdf_9b6e195a6f(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_11()
                    return _Function(unit_2128f912f635.fn____npm_cache_packages_e149b34141797f1bdf_9b6e195a6f, invoke, clone, state._function_code(unit_2128f912f635.fn____npm_cache_packages_e149b34141797f1bdf_9b6e195a6f), (state, ))
                value_12 = _roots.keep(value_11())
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_5, value_6, value_7, value_8, value_9, value_10, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                with _roots.heap.scope_context:
                    try:
                        value_18 = local_t2p_l3695_f68f722cfb_0.get()
                        value_19 = _Cell(value_18)
                        value_20 = _Vector([value_19], 1)
                        local_t2p_l3699_4656f2df03_20 = _roots.bind(_Cell(value_20))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_22 = _roots.keep(local_t2p_l3699_4656f2df03_20)
                    value_23 = value_22
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell("normalizeDef")
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(True)
                _stmt_stack[-1].append(value_26)
                value_27 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_15, value_17, value_24, value_25, value_26)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_4d3a663675 = False
def fn____npm_cache_packages_e149b34141797f1bdf_4d3a663675(state, local_t2p_l3718_ae1a8eee94_0, local_t2p_l3719_cfd931711f_1, local_t2p_l3720_1b1450e5c8_2, local_t2p_l3721_142ef24494_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_4d3a663675"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_4d3a663675, unit_6b0841f9b1e1, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_4d3a663675:
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_1 as unit_6b0841f9b1e1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_4d3a663675 = True
    with state._heap.frame(state, (local_t2p_l3718_ae1a8eee94_0, local_t2p_l3719_cfd931711f_1, local_t2p_l3720_1b1450e5c8_2, local_t2p_l3721_142ef24494_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l3721_142ef24494_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l3718_ae1a8eee94_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l3719_cfd931711f_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l3721_142ef24494_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l3721_142ef24494_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_6b0841f9b1e1.fn____npm_cache_packages_e149b34141797f1bdf_cff01cdffb(state, value_6, value_8, value_10, value_15, value_20)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_4b9300064a = False
def fn____npm_cache_packages_e149b34141797f1bdf_4b9300064a(state, local_t2p_l4621_635244bf76_0, local_t2p_l4622_9ebf54d5a0_1, local_t2p_l4623_f46311b6fe_2, local_t2p_l4624_812a6ef755_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_4b9300064a"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_4b9300064a, unit_b2f09dbb9d56, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_4b9300064a:
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_8 as unit_b2f09dbb9d56
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_4b9300064a = True
    with state._heap.frame(state, (local_t2p_l4621_635244bf76_0, local_t2p_l4622_9ebf54d5a0_1, local_t2p_l4623_f46311b6fe_2, local_t2p_l4624_812a6ef755_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l4624_812a6ef755_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l4621_635244bf76_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l4622_9ebf54d5a0_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l4624_812a6ef755_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l4624_812a6ef755_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_b2f09dbb9d56.fn____npm_cache_packages_e149b34141797f1bdf_d19d9dba0c(state, value_6, value_8, value_10, value_15, value_20)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_70bf434d3e = False
def fn____npm_cache_packages_e149b34141797f1bdf_70bf434d3e(state, local_t2p_l5743_a9cd2ae16d_0, local_t2p_l5744_ecfc73103d_1, local_t2p_l5745_4b2f2a94e5_2, local_t2p_l5746_6706de4d75_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_70bf434d3e"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_70bf434d3e, unit_3d8dc11f01f2, unit_4d89f1d7a209, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_70bf434d3e:
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_5 as unit_3d8dc11f01f2
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_70bf434d3e = True
    with state._heap.frame(state, (local_t2p_l5743_a9cd2ae16d_0, local_t2p_l5744_ecfc73103d_1, local_t2p_l5745_4b2f2a94e5_2, local_t2p_l5746_6706de4d75_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = _Cell("vals")
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(False)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_5, value_6)
                _stmt_stack[-1].append(value_7)
                local_t2p_l5747_1f31c7af2b_7 = value_7
                _roots.scopes[-1].append(local_t2p_l5747_1f31c7af2b_7)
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
                value_9 = local_t2p_l5747_1f31c7af2b_7
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l5746_6706de4d75_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell("def")
                _stmt_stack[-1].append(value_13)
                value_14 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell("values")
                _stmt_stack[-1].append(value_16)
                value_17 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_10, value_18)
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
                value_20 = _Cell("RegExp")
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(True)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_20, value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_24 = local_t2p_l5747_1f31c7af2b_7
                        value_25 = _Cell(value_24)
                        _stmt_stack[-1].append(value_25)
                        value_26 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_25)
                        _stmt_stack[-1].append(value_26)
                        value_27 = _Cell(value_26)
                        _stmt_stack[-1].append(value_27)
                        value_28 = _Cell("length")
                        _stmt_stack[-1].append(value_28)
                        value_29 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_27, value_28)
                        _stmt_stack[-1].append(value_29)
                        value_30 = _Cell(value_29)
                        _stmt_stack[-1].append(value_30)
                        value_31 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_30)
                        if value_31:
                            value_33 = "^("
                            value_34 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_33,))
                            _stmt_stack[-1].append(value_34)
                            value_35 = _Cell(value_34)
                            _stmt_stack[-1].append(value_35)
                            with _roots.heap.scope_context:
                                with _roots.heap.statement_context:
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_36 = local_t2p_l5747_1f31c7af2b_7
                                            value_37 = _Cell(value_36)
                                            _stmt_stack[-1].append(value_37)
                                            value_38 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_37)
                                            _stmt_stack[-1].append(value_38)
                                            local_t2p_l5748_df63b3a8d4_38 = value_38
                                            _roots.scopes[-1].append(local_t2p_l5748_df63b3a8d4_38)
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
                                            value_40 = local_t2p_l5748_df63b3a8d4_38
                                            value_41 = _Cell(value_40)
                                            _stmt_stack[-1].append(value_41)
                                            value_42 = "map"
                                            value_43 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_42,))
                                            _stmt_stack[-1].append(value_43)
                                            value_44 = _Cell(value_43)
                                            _stmt_stack[-1].append(value_44)
                                            value_45 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_41, value_44)
                                            _stmt_stack[-1].append(value_45)
                                            local_t2p_l5749_4780941a9f_45 = value_45
                                            _roots.scopes[-1].append(local_t2p_l5749_4780941a9f_45)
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
                                            value_47 = local_t2p_l5748_df63b3a8d4_38
                                            value_48 = _Cell(value_47)
                                            _stmt_stack[-1].append(value_48)
                                            value_49 = local_t2p_l5749_4780941a9f_45
                                            value_50 = _Cell(value_49)
                                            _stmt_stack[-1].append(value_50)
                                            value_51 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_48, value_50)
                                            _stmt_stack[-1].append(value_51)
                                            local_t2p_l5750_110173c404_51 = value_51
                                            _roots.scopes[-1].append(local_t2p_l5750_110173c404_51)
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
                                        value_53 = local_t2p_l5750_110173c404_51
                                        value_54 = _Cell(value_53)
                                        _stmt_stack[-1].append(value_54)
                                        value_55 = local_t2p_l5748_df63b3a8d4_38
                                        value_56 = _Cell(value_55)
                                        _stmt_stack[-1].append(value_56)
                                        value_57 = local_t2p_l5749_4780941a9f_45
                                        value_58 = _Cell(value_57)
                                        _stmt_stack[-1].append(value_58)
                                        def value_59():
                                            with _roots.heap.scope_context:
                                                with _roots.heap.statement_context:
                                                    value_60 = _Cell("")
                                                    _stmt_stack[-1].append(value_60)
                                                    value_61 = _Cell(1.0)
                                                    _stmt_stack[-1].append(value_61)
                                                    value_62 = _Cell("(o) => typeof o === \"string\" ? util.escapeRegex(o) : o ? util.escapeRegex(o.toString()) : String(o)")
                                                    _stmt_stack[-1].append(value_62)
                                                    value_63 = _Cell(False)
                                                    _stmt_stack[-1].append(value_63)
                                                    value_64 = _Cell(True)
                                                    _stmt_stack[-1].append(value_64)
                                                    def value_65():
                                                        def invoke(argument0, argument1, argument2, argument3):
                                                            return unit_3d8dc11f01f2.fn____npm_cache_packages_e149b34141797f1bdf_f2c21fdc0f(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                                        def clone():
                                                            return value_65()
                                                        return _Function(unit_3d8dc11f01f2.fn____npm_cache_packages_e149b34141797f1bdf_f2c21fdc0f, invoke, clone, state._function_code(unit_3d8dc11f01f2.fn____npm_cache_packages_e149b34141797f1bdf_f2c21fdc0f), (state, ))
                                                    value_66 = _roots.keep(value_65())
                                                    value_67 = _Cell(value_66)
                                                    _stmt_stack[-1].append(value_67)
                                                    value_68 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_60, value_61, value_62, value_63, value_64, value_67)
                                                    _stmt_stack[-1].append(value_68)
                                                    value_69 = _Cell(value_68)
                                                    _stmt_stack[-1].append(value_69)
                                                    value_70 = _roots.keep(_Vector([value_69], 1))
                                                    local_t2p_l5751_6b94027237_70 = _roots.bind(_Cell(value_70))
                                                value_72 = _roots.keep(local_t2p_l5751_6b94027237_70)
                                                value_73 = value_72
                                            return value_73
                                        value_74 = _roots.keep(value_59())
                                        value_75 = _Cell(value_74)
                                        _stmt_stack[-1].append(value_75)
                                        value_76 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_54, value_56, value_58, value_75)
                                        _stmt_stack[-1].append(value_76)
                                        value_77 = value_76
                                    local_t2p_l5752_1ada5e527c_77 = value_77
                                    _roots.scopes[-1].append(local_t2p_l5752_1ada5e527c_77)
                                _stmt_stack.append([])
                                try:
                                    value_79 = local_t2p_l5752_1ada5e527c_77
                                    value_80 = _Cell(value_79)
                                    _stmt_stack[-1].append(value_80)
                                    value_81 = "join"
                                    value_82 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_81,))
                                    _stmt_stack[-1].append(value_82)
                                    value_83 = _Cell(value_82)
                                    _stmt_stack[-1].append(value_83)
                                    value_84 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_80, value_83)
                                    _stmt_stack[-1].append(value_84)
                                    local_t2p_l5753_a01cfa927a_84 = value_84
                                    _roots.scopes[-1].append(local_t2p_l5753_a01cfa927a_84)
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
                                    value_86 = local_t2p_l5752_1ada5e527c_77
                                    value_87 = _Cell(value_86)
                                    _stmt_stack[-1].append(value_87)
                                    value_88 = local_t2p_l5753_a01cfa927a_84
                                    value_89 = _Cell(value_88)
                                    _stmt_stack[-1].append(value_89)
                                    value_90 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_87, value_89)
                                    _stmt_stack[-1].append(value_90)
                                    local_t2p_l5754_56a8886f13_90 = value_90
                                    _roots.scopes[-1].append(local_t2p_l5754_56a8886f13_90)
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
                                value_92 = local_t2p_l5754_56a8886f13_90
                                value_93 = _Cell(value_92)
                                _stmt_stack[-1].append(value_93)
                                value_94 = local_t2p_l5752_1ada5e527c_77
                                value_95 = _Cell(value_94)
                                _stmt_stack[-1].append(value_95)
                                value_96 = local_t2p_l5753_a01cfa927a_84
                                value_97 = _Cell(value_96)
                                _stmt_stack[-1].append(value_97)
                                with _roots.heap.scope_context:
                                    try:
                                        value_98 = "|"
                                        value_99 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_98,))
                                        value_100 = _Cell(value_99)
                                        value_101 = _Vector([value_100], 1)
                                        local_t2p_l5755_4b8cb55860_101 = _roots.bind(_Cell(value_101))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_103 = _roots.keep(local_t2p_l5755_4b8cb55860_101)
                                    value_104 = value_103
                                value_105 = _Cell(value_104)
                                _stmt_stack[-1].append(value_105)
                                value_106 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_93, value_95, value_97, value_105)
                                _stmt_stack[-1].append(value_106)
                                value_107 = value_106
                            value_108 = _Cell(value_107)
                            _stmt_stack[-1].append(value_108)
                            value_109 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_108)
                            _stmt_stack[-1].append(value_109)
                            value_110 = _Cell(value_109)
                            _stmt_stack[-1].append(value_110)
                            value_111 = ")$"
                            value_112 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_111,))
                            _stmt_stack[-1].append(value_112)
                            value_113 = _Cell(value_112)
                            _stmt_stack[-1].append(value_113)
                            value_114 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_110, value_113)
                            _stmt_stack[-1].append(value_114)
                            value_115 = _Cell(value_114)
                            _stmt_stack[-1].append(value_115)
                            value_116 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_35, value_115)
                            _stmt_stack[-1].append(value_116)
                            value_32 = value_116
                        else:
                            value_117 = "^[^\\s\\S]$"
                            value_118 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_117,))
                            _stmt_stack[-1].append(value_118)
                            value_32 = value_118
                        value_119 = _Cell(value_32)
                        _stmt_stack[-1].append(value_119)
                        value_120 = _roots.keep(_Vector([value_119], 1))
                        local_t2p_l5756_2089249adb_120 = _roots.bind(_Cell(value_120))
                    value_122 = _roots.keep(local_t2p_l5756_2089249adb_120)
                    value_123 = value_122
                value_124 = _Cell(value_123)
                _stmt_stack[-1].append(value_124)
                value_125 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2(state, value_23, value_124)
                _stmt_stack[-1].append(value_125)
                _roots.operands[0].append(value_125)
                return value_125
            try:
                value_126 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_126)
                return value_126
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_b47f3ac26c = False
def fn____npm_cache_packages_e149b34141797f1bdf_b47f3ac26c(state, local_t2p_l5761_d92220fc2a_0, local_t2p_l5762_d479b51dc4_1, local_t2p_l5763_69e50b1bc0_2, local_t2p_l5764_316d0e78a5_3, local_t2p_l5765_b295074edf_4, local_t2p_l5766_cc3715398d_5, local_t2p_l5767_e4ad6c7f9b_6, local_t2p_l5768_0c1fd50408_7):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_b47f3ac26c"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_b47f3ac26c, unit_3d0c4d3b503e, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_b47f3ac26c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_b47f3ac26c = True
    with state._heap.frame(state, (local_t2p_l5761_d92220fc2a_0, local_t2p_l5762_d479b51dc4_1, local_t2p_l5763_69e50b1bc0_2, local_t2p_l5764_316d0e78a5_3, local_t2p_l5765_b295074edf_4, local_t2p_l5766_cc3715398d_5, local_t2p_l5767_e4ad6c7f9b_6, local_t2p_l5768_0c1fd50408_7,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_9 = _Cell("input")
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(False)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                local_t2p_l5769_66696daa0d_11 = value_11
                _roots.scopes[-1].append(local_t2p_l5769_66696daa0d_11)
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
                value_13 = local_t2p_l5769_66696daa0d_11
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l5767_e4ad6c7f9b_6.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell("value")
                _stmt_stack[-1].append(value_17)
                value_18 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_16, value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_14, value_19)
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
                        value_21 = local_t2p_l5763_69e50b1bc0_2.get()
                        _stmt_stack[-1].append(value_21)
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_22)
                        _stmt_stack[-1].append(value_23)
                        local_t2p_l5770_8634c7357c_23 = value_23
                        _roots.scopes[-1].append(local_t2p_l5770_8634c7357c_23)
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
                        value_25 = local_t2p_l5770_8634c7357c_23
                        value_26 = _Cell(value_25)
                        _stmt_stack[-1].append(value_26)
                        value_27 = "has"
                        value_28 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_27,))
                        _stmt_stack[-1].append(value_28)
                        value_29 = _Cell(value_28)
                        _stmt_stack[-1].append(value_29)
                        value_30 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_26, value_29)
                        _stmt_stack[-1].append(value_30)
                        local_t2p_l5771_1d1e51aea6_30 = value_30
                        _roots.scopes[-1].append(local_t2p_l5771_1d1e51aea6_30)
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
                        value_32 = local_t2p_l5770_8634c7357c_23
                        value_33 = _Cell(value_32)
                        _stmt_stack[-1].append(value_33)
                        value_34 = local_t2p_l5771_1d1e51aea6_30
                        value_35 = _Cell(value_34)
                        _stmt_stack[-1].append(value_35)
                        value_36 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_33, value_35)
                        _stmt_stack[-1].append(value_36)
                        local_t2p_l5772_3e1735670c_36 = value_36
                        _roots.scopes[-1].append(local_t2p_l5772_3e1735670c_36)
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
                    value_38 = local_t2p_l5772_3e1735670c_36
                    value_39 = _Cell(value_38)
                    _stmt_stack[-1].append(value_39)
                    value_40 = local_t2p_l5770_8634c7357c_23
                    value_41 = _Cell(value_40)
                    _stmt_stack[-1].append(value_41)
                    value_42 = local_t2p_l5771_1d1e51aea6_30
                    value_43 = _Cell(value_42)
                    _stmt_stack[-1].append(value_43)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_44 = local_t2p_l5769_66696daa0d_11
                            value_45 = _Cell(value_44)
                            _stmt_stack[-1].append(value_45)
                            value_46 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_45)
                            _stmt_stack[-1].append(value_46)
                            value_47 = _Cell(value_46)
                            _stmt_stack[-1].append(value_47)
                            value_48 = _roots.keep(_Vector([value_47], 1))
                            local_t2p_l5773_38ba8efb08_48 = _roots.bind(_Cell(value_48))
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
                        value_50 = _roots.keep(local_t2p_l5773_38ba8efb08_48)
                        value_51 = value_50
                    value_52 = _Cell(value_51)
                    _stmt_stack[-1].append(value_52)
                    value_53 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_39, value_41, value_43, value_52)
                    _stmt_stack[-1].append(value_53)
                    value_54 = value_53
                value_55 = _Cell(value_54)
                _stmt_stack[-1].append(value_55)
                value_56 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_55)
                if value_56:
                    try:
                        value_57 = local_t2p_l5767_e4ad6c7f9b_6.get()
                        _roots.operands[0].append(value_57)
                        return value_57
                    finally:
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
                        value_58 = local_t2p_l5767_e4ad6c7f9b_6.get()
                        _stmt_stack[-1].append(value_58)
                        value_59 = _Cell(value_58)
                        _stmt_stack[-1].append(value_59)
                        value_60 = _Cell("issues")
                        _stmt_stack[-1].append(value_60)
                        value_61 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_59, value_60)
                        _stmt_stack[-1].append(value_61)
                        local_t2p_l5774_c90e7d247d_61 = value_61
                        _roots.scopes[-1].append(local_t2p_l5774_c90e7d247d_61)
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
                        value_63 = local_t2p_l5774_c90e7d247d_61
                        value_64 = _Cell(value_63)
                        _stmt_stack[-1].append(value_64)
                        value_65 = "push"
                        value_66 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_65,))
                        _stmt_stack[-1].append(value_66)
                        value_67 = _Cell(value_66)
                        _stmt_stack[-1].append(value_67)
                        value_68 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_64, value_67)
                        _stmt_stack[-1].append(value_68)
                        local_t2p_l5775_70fe203e30_68 = value_68
                        _roots.scopes[-1].append(local_t2p_l5775_70fe203e30_68)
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
                        value_70 = local_t2p_l5774_c90e7d247d_61
                        value_71 = _Cell(value_70)
                        _stmt_stack[-1].append(value_71)
                        value_72 = local_t2p_l5775_70fe203e30_68
                        value_73 = _Cell(value_72)
                        _stmt_stack[-1].append(value_73)
                        value_74 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_71, value_73)
                        _stmt_stack[-1].append(value_74)
                        local_t2p_l5776_744e2ca287_74 = value_74
                        _roots.scopes[-1].append(local_t2p_l5776_744e2ca287_74)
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
                    value_76 = local_t2p_l5776_744e2ca287_74
                    value_77 = _Cell(value_76)
                    _stmt_stack[-1].append(value_77)
                    value_78 = local_t2p_l5774_c90e7d247d_61
                    value_79 = _Cell(value_78)
                    _stmt_stack[-1].append(value_79)
                    value_80 = local_t2p_l5775_70fe203e30_68
                    value_81 = _Cell(value_80)
                    _stmt_stack[-1].append(value_81)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_82 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                    _stmt_stack[-1].append(value_82)
                                    local_t2p_l5777_f9b4c0ab00_82 = value_82
                                    _roots.scopes[-1].append(local_t2p_l5777_f9b4c0ab00_82)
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
                                    value_84 = local_t2p_l5777_f9b4c0ab00_82
                                    value_85 = _Cell(value_84)
                                    _stmt_stack[-1].append(value_85)
                                    value_86 = _Cell("code")
                                    _stmt_stack[-1].append(value_86)
                                    value_87 = "invalid_value"
                                    value_88 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_87,))
                                    _stmt_stack[-1].append(value_88)
                                    value_89 = _Cell(value_88)
                                    _stmt_stack[-1].append(value_89)
                                    value_90 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_85, value_86, value_89)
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
                                    value_91 = local_t2p_l5777_f9b4c0ab00_82
                                    value_92 = _Cell(value_91)
                                    _stmt_stack[-1].append(value_92)
                                    value_93 = _Cell("values")
                                    _stmt_stack[-1].append(value_93)
                                    value_94 = local_t2p_l5762_d479b51dc4_1.get()
                                    _stmt_stack[-1].append(value_94)
                                    value_95 = _Cell(value_94)
                                    _stmt_stack[-1].append(value_95)
                                    value_96 = _Cell("values")
                                    _stmt_stack[-1].append(value_96)
                                    value_97 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_95, value_96)
                                    _stmt_stack[-1].append(value_97)
                                    value_98 = _Cell(value_97)
                                    _stmt_stack[-1].append(value_98)
                                    value_99 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_92, value_93, value_98)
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
                                    value_100 = local_t2p_l5777_f9b4c0ab00_82
                                    value_101 = _Cell(value_100)
                                    _stmt_stack[-1].append(value_101)
                                    value_102 = _Cell("input")
                                    _stmt_stack[-1].append(value_102)
                                    value_103 = local_t2p_l5769_66696daa0d_11
                                    value_104 = _Cell(value_103)
                                    _stmt_stack[-1].append(value_104)
                                    value_105 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_104)
                                    _stmt_stack[-1].append(value_105)
                                    value_106 = _Cell(value_105)
                                    _stmt_stack[-1].append(value_106)
                                    value_107 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_101, value_102, value_106)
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
                                    value_108 = local_t2p_l5777_f9b4c0ab00_82
                                    value_109 = _Cell(value_108)
                                    _stmt_stack[-1].append(value_109)
                                    value_110 = _Cell("inst")
                                    _stmt_stack[-1].append(value_110)
                                    value_111 = local_t2p_l5761_d92220fc2a_0.get()
                                    _stmt_stack[-1].append(value_111)
                                    value_112 = _Cell(value_111)
                                    _stmt_stack[-1].append(value_112)
                                    value_113 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_109, value_110, value_112)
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
                                value_114 = local_t2p_l5777_f9b4c0ab00_82
                                value_115 = value_114
                            value_116 = _Cell(value_115)
                            _stmt_stack[-1].append(value_116)
                            value_117 = _roots.keep(_Vector([value_116], 1))
                            local_t2p_l5778_c2f5dea991_117 = _roots.bind(_Cell(value_117))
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
                        value_119 = _roots.keep(local_t2p_l5778_c2f5dea991_117)
                        value_120 = value_119
                    value_121 = _Cell(value_120)
                    _stmt_stack[-1].append(value_121)
                    value_122 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_77, value_79, value_81, value_121)
                    _stmt_stack[-1].append(value_122)
                    value_123 = value_122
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
                value_124 = local_t2p_l5767_e4ad6c7f9b_6.get()
                _roots.operands[0].append(value_124)
                return value_124
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_125 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_125)
                return value_125
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_e4b9049635 = False
def fn____npm_cache_packages_e149b34141797f1bdf_e4b9049635(state, local_t2p_l6165_a45539af59_0, local_t2p_l6166_8c8b711345_1, local_t2p_l6167_05c79c3579_2, local_t2p_l6168_48b7055b23_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_e4b9049635"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_e4b9049635, unit_15117e683c2d, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_e4b9049635:
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_0 as unit_15117e683c2d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_e4b9049635 = True
    with state._heap.frame(state, (local_t2p_l6165_a45539af59_0, local_t2p_l6166_8c8b711345_1, local_t2p_l6167_05c79c3579_2, local_t2p_l6168_48b7055b23_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l6168_48b7055b23_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l6165_a45539af59_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l6166_8c8b711345_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l6168_48b7055b23_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_15117e683c2d.fn____npm_cache_packages_e149b34141797f1bdf_e5bcde502d(state, value_6, value_8, value_10, value_15)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_a022fdcc60 = False
def fn____npm_cache_packages_e149b34141797f1bdf_a022fdcc60(state, local_t2p_l6296_4b21e88361_0, local_t2p_l6297_46b0f957a3_1, local_t2p_l6298_a5fed31144_2, local_t2p_l6299_5a566a98c9_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_a022fdcc60"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_a022fdcc60, unit_4d89f1d7a209, unit_6b0841f9b1e1, unit_73e301235121, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_a022fdcc60:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_1 as unit_6b0841f9b1e1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_a022fdcc60 = True
    with state._heap.frame(state, (local_t2p_l6296_4b21e88361_0, local_t2p_l6297_46b0f957a3_1, local_t2p_l6298_a5fed31144_2, local_t2p_l6299_5a566a98c9_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = _Cell("v")
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(False)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_5, value_6)
                _stmt_stack[-1].append(value_7)
                local_t2p_l6300_ddaf82ab3c_7 = value_7
                _roots.scopes[-1].append(local_t2p_l6300_ddaf82ab3c_7)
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
                value_9 = local_t2p_l6300_ddaf82ab3c_7
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l6299_5a566a98c9_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell("def")
                _stmt_stack[-1].append(value_13)
                value_14 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell("innerType")
                _stmt_stack[-1].append(value_16)
                value_17 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell("_zod")
                _stmt_stack[-1].append(value_19)
                value_20 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_18, value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell("values")
                _stmt_stack[-1].append(value_22)
                value_23 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_21, value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_10, value_24)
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
                value_26 = local_t2p_l6300_ddaf82ab3c_7
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_29)
                if value_30:
                    value_32 = _Cell("Set")
                    _stmt_stack[-1].append(value_32)
                    value_33 = _Cell(True)
                    _stmt_stack[-1].append(value_33)
                    value_34 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_32, value_33)
                    _stmt_stack[-1].append(value_34)
                    value_35 = _Cell(value_34)
                    _stmt_stack[-1].append(value_35)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    with _roots.heap.scope_context:
                                        try:
                                            value_36 = _Vector([], 0)
                                            local_t2p_l6301_baf9c6ab79_36 = _roots.bind(_Cell(value_36))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        with _roots.heap.statement_context:
                                            value_38 = _roots.keep(local_t2p_l6301_baf9c6ab79_36)
                                            value_39 = _Cell(value_38)
                                            _stmt_stack[-1].append(value_39)
                                            value_40 = local_t2p_l6300_ddaf82ab3c_7
                                            value_41 = _Cell(value_40)
                                            _stmt_stack[-1].append(value_41)
                                            value_42 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_41)
                                            _stmt_stack[-1].append(value_42)
                                            value_43 = _Cell(value_42)
                                            _stmt_stack[-1].append(value_43)
                                            value_44 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSpreadInto_288579____b1ff4e4db0(state, value_39, value_43)
                                        value_45 = _roots.keep(local_t2p_l6301_baf9c6ab79_36)
                                        value_46 = value_45
                                    value_47 = _Cell(value_46)
                                    _stmt_stack[-1].append(value_47)
                                    value_48 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_47)
                                    _stmt_stack[-1].append(value_48)
                                    local_t2p_l6302_ae1f1e7b35_48 = value_48
                                    _roots.scopes[-1].append(local_t2p_l6302_ae1f1e7b35_48)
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
                                    value_50 = local_t2p_l6302_ae1f1e7b35_48
                                    value_51 = _Cell(value_50)
                                    _stmt_stack[-1].append(value_51)
                                    value_52 = "filter"
                                    value_53 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_52,))
                                    _stmt_stack[-1].append(value_53)
                                    value_54 = _Cell(value_53)
                                    _stmt_stack[-1].append(value_54)
                                    value_55 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_51, value_54)
                                    _stmt_stack[-1].append(value_55)
                                    local_t2p_l6303_b0f01247aa_55 = value_55
                                    _roots.scopes[-1].append(local_t2p_l6303_b0f01247aa_55)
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
                                    value_57 = local_t2p_l6302_ae1f1e7b35_48
                                    value_58 = _Cell(value_57)
                                    _stmt_stack[-1].append(value_58)
                                    value_59 = local_t2p_l6303_b0f01247aa_55
                                    value_60 = _Cell(value_59)
                                    _stmt_stack[-1].append(value_60)
                                    value_61 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_58, value_60)
                                    _stmt_stack[-1].append(value_61)
                                    local_t2p_l6304_bd685ecbe9_61 = value_61
                                    _roots.scopes[-1].append(local_t2p_l6304_bd685ecbe9_61)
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
                                value_63 = local_t2p_l6304_bd685ecbe9_61
                                value_64 = _Cell(value_63)
                                _stmt_stack[-1].append(value_64)
                                value_65 = local_t2p_l6302_ae1f1e7b35_48
                                value_66 = _Cell(value_65)
                                _stmt_stack[-1].append(value_66)
                                value_67 = local_t2p_l6303_b0f01247aa_55
                                value_68 = _Cell(value_67)
                                _stmt_stack[-1].append(value_68)
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_69 = _Cell("")
                                        _stmt_stack[-1].append(value_69)
                                        value_70 = _Cell(1.0)
                                        _stmt_stack[-1].append(value_70)
                                        value_71 = _Cell("(x) => x !== undefined")
                                        _stmt_stack[-1].append(value_71)
                                        value_72 = _Cell(False)
                                        _stmt_stack[-1].append(value_72)
                                        value_73 = _Cell(True)
                                        _stmt_stack[-1].append(value_73)
                                        def value_74():
                                            def invoke(argument0, argument1, argument2, argument3):
                                                return unit_6b0841f9b1e1.fn____npm_cache_packages_e149b34141797f1bdf_e90bf76357(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                            def clone():
                                                return value_74()
                                            return _Function(unit_6b0841f9b1e1.fn____npm_cache_packages_e149b34141797f1bdf_e90bf76357, invoke, clone, state._function_code(unit_6b0841f9b1e1.fn____npm_cache_packages_e149b34141797f1bdf_e90bf76357), (state, ))
                                        value_75 = _roots.keep(value_74())
                                        value_76 = _Cell(value_75)
                                        _stmt_stack[-1].append(value_76)
                                        value_77 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_69, value_70, value_71, value_72, value_73, value_76)
                                        _stmt_stack[-1].append(value_77)
                                        value_78 = _Cell(value_77)
                                        _stmt_stack[-1].append(value_78)
                                        value_79 = _roots.keep(_Vector([value_78], 1))
                                        local_t2p_l6305_d92733d6ae_79 = _roots.bind(_Cell(value_79))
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
                                    value_81 = _roots.keep(local_t2p_l6305_d92733d6ae_79)
                                    value_82 = value_81
                                value_83 = _Cell(value_82)
                                _stmt_stack[-1].append(value_83)
                                value_84 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_64, value_66, value_68, value_83)
                                _stmt_stack[-1].append(value_84)
                                value_85 = value_84
                            value_86 = _Cell(value_85)
                            _stmt_stack[-1].append(value_86)
                            value_87 = _roots.keep(_Vector([value_86], 1))
                            local_t2p_l6306_73d10854c7_87 = _roots.bind(_Cell(value_87))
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
                        value_89 = _roots.keep(local_t2p_l6306_73d10854c7_87)
                        value_90 = value_89
                    value_91 = _Cell(value_90)
                    _stmt_stack[-1].append(value_91)
                    value_92 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2(state, value_35, value_91)
                    _stmt_stack[-1].append(value_92)
                    value_31 = value_92
                else:
                    value_93 = _Cell("undefined")
                    _stmt_stack[-1].append(value_93)
                    value_94 = _Cell(True)
                    _stmt_stack[-1].append(value_94)
                    value_95 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_93, value_94)
                    _stmt_stack[-1].append(value_95)
                    value_31 = value_95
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
            try:
                value_96 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_96)
                return value_96
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_7066f93d8c = False
def fn____npm_cache_packages_e149b34141797f1bdf_7066f93d8c(state, local_t2p_l6468_c106151eda_0, local_t2p_l6469_52d83c1bc0_1, local_t2p_l6470_803217f0b9_2, local_t2p_l6471_2916d79e77_3, local_t2p_l6472_8cf126c46f_4, local_t2p_l6473_a5468aa1f3_5, local_t2p_l6474_f125e3bfc6_6):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_7066f93d8c"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_7066f93d8c, unit_232313f05355, unit_8bbb157562b1, unit_d2a563a02b60, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_7066f93d8c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_9 as unit_d2a563a02b60
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_7066f93d8c = True
    with state._heap.frame(state, (local_t2p_l6468_c106151eda_0, local_t2p_l6469_52d83c1bc0_1, local_t2p_l6470_803217f0b9_2, local_t2p_l6471_2916d79e77_3, local_t2p_l6472_8cf126c46f_4, local_t2p_l6473_a5468aa1f3_5, local_t2p_l6474_f125e3bfc6_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_schemas_js:90345")
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell("handleCatchResult")
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(4.0)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell("function handleCatchResult(payload, result, def, ctx) {\n    if (!result.issues.length) {\n        payload.value = result.value;\n        // The value carries up, so the flag describing it has to carry with it: a back-edge into a node still being parsed must not be frozen by an enclosing readonly, and its checks belong to the node itself. Guarded so the ordinary case adds no own property.\n        if (result.memo)\n            payload.memo = true;\n        return payload;\n    }\n    // Spread the inner's own payload, not ours: `value` has to stay the input the catch was handed, and the inner ran on a payload of its own so its issues are already private to this call.\n    payload.value = def.catchValue({\n        ...result,\n        value: payload.value,\n        error: {\n            issues: result.issues.map((iss) => util.finalizeIssue(iss, ctx, core.config())),\n        },\n        input: payload.value,\n    });\n    return payload;\n}")
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(True)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(True)
                _stmt_stack[-1].append(value_13)
                def value_14():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_d2a563a02b60.fn____npm_cache_packages_e149b34141797f1bdf_c3e2d1837f(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_14()
                    return _Function(unit_d2a563a02b60.fn____npm_cache_packages_e149b34141797f1bdf_c3e2d1837f, invoke, clone, state._function_code(unit_d2a563a02b60.fn____npm_cache_packages_e149b34141797f1bdf_c3e2d1837f), (state, ))
                value_15 = _roots.keep(value_14())
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_8, value_9, value_10, value_11, value_12, value_13, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                with _roots.heap.scope_context:
                    try:
                        value_21 = local_t2p_l6469_52d83c1bc0_1.get()
                        value_22 = _Cell(value_21)
                        value_23 = local_t2p_l6474_f125e3bfc6_6.get()
                        value_24 = _Cell(value_23)
                        value_25 = local_t2p_l6468_c106151eda_0.get()
                        value_26 = _Cell(value_25)
                        value_27 = local_t2p_l6470_803217f0b9_2.get()
                        value_28 = _Cell(value_27)
                        value_29 = _Vector([value_22, value_24, value_26, value_28], 4)
                        local_t2p_l6475_a32d9f1cfa_29 = _roots.bind(_Cell(value_29))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_31 = _roots.keep(local_t2p_l6475_a32d9f1cfa_29)
                    value_32 = value_31
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell("handleCatchResult")
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(True)
                _stmt_stack[-1].append(value_35)
                value_36 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_18, value_20, value_33, value_34, value_35)
                _stmt_stack[-1].append(value_36)
                _roots.operands[0].append(value_36)
                return value_36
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_6a3642654a = False
def fn____npm_cache_packages_e149b34141797f1bdf_6a3642654a(state, local_t2p_l6624_2bba745a48_0, local_t2p_l6625_666ae533e4_1, local_t2p_l6626_321d13c9ec_2, local_t2p_l6627_e6ec1351c5_3, local_t2p_l6628_0c0c57ada7_4, local_t2p_l6629_aa00f124e4_5):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_6a3642654a"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_6a3642654a, unit_232313f05355, unit_31bab27ef392, unit_8bbb157562b1, unit_ac73ed8aef22, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_6a3642654a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_d as unit_31bab27ef392
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_6a3642654a = True
    with state._heap.frame(state, (local_t2p_l6624_2bba745a48_0, local_t2p_l6625_666ae533e4_1, local_t2p_l6626_321d13c9ec_2, local_t2p_l6627_e6ec1351c5_3, local_t2p_l6628_0c0c57ada7_4, local_t2p_l6629_aa00f124e4_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_schemas_js:93727")
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell("handlePipeResult")
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(3.0)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell("function handlePipeResult(left, next, ctx) {\n    // Any issue stops the pipe, so a failing refinement never feeds its transform. An unrecognized key is the exception: it describes the input's extra properties, not the value being piped, and an enclosing intersection may yet reconcile it.\n    if (left.issues.some((iss) => iss.code !== \"unrecognized_keys\")) {\n        // prevent further checks\n        left.aborted = true;\n        return left;\n    }\n    return next._zod.run({ value: left.value, issues: left.issues }, ctx);\n}")
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(True)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(True)
                _stmt_stack[-1].append(value_12)
                def value_13():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_31bab27ef392.fn____npm_cache_packages_e149b34141797f1bdf_5d8edd164e(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_13()
                    return _Function(unit_31bab27ef392.fn____npm_cache_packages_e149b34141797f1bdf_5d8edd164e, invoke, clone, state._function_code(unit_31bab27ef392.fn____npm_cache_packages_e149b34141797f1bdf_5d8edd164e), (state, ))
                value_14 = _roots.keep(value_13())
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_7, value_8, value_9, value_10, value_11, value_12, value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_20 = local_t2p_l6629_aa00f124e4_5.get()
                        _stmt_stack[-1].append(value_20)
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = local_t2p_l6624_2bba745a48_0.get()
                        _stmt_stack[-1].append(value_22)
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = _Cell("out")
                        _stmt_stack[-1].append(value_24)
                        value_25 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_23, value_24)
                        _stmt_stack[-1].append(value_25)
                        value_26 = _Cell(value_25)
                        _stmt_stack[-1].append(value_26)
                        value_27 = local_t2p_l6625_666ae533e4_1.get()
                        _stmt_stack[-1].append(value_27)
                        value_28 = _Cell(value_27)
                        _stmt_stack[-1].append(value_28)
                        value_29 = _roots.keep(_Vector([value_21, value_26, value_28], 3))
                        local_t2p_l6630_327dc096d0_29 = _roots.bind(_Cell(value_29))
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
                    value_31 = _roots.keep(local_t2p_l6630_327dc096d0_29)
                    value_32 = value_31
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell("handlePipeResult")
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(True)
                _stmt_stack[-1].append(value_35)
                value_36 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_17, value_19, value_33, value_34, value_35)
                _stmt_stack[-1].append(value_36)
                _roots.operands[0].append(value_36)
                return value_36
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_d9a87f7f4e = False
def fn____npm_cache_packages_e149b34141797f1bdf_d9a87f7f4e(state, local_t2p_l7145_262534f77e_0, local_t2p_l7146_9b14933544_1, local_t2p_l7147_0f963edd59_2) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_d9a87f7f4e"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_d9a87f7f4e, unit_a28d0c353178
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_d9a87f7f4e:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_d9a87f7f4e = True
    with state._heap.frame(state, (local_t2p_l7145_262534f77e_0, local_t2p_l7146_9b14933544_1, local_t2p_l7147_0f963edd59_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l7147_0f963edd59_2.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l7147_0f963edd59_2.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReturn_13797____5118ba0995(state, value_5, value_9)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_9693f269b2 = False
def fn____npm_cache_packages_e149b34141797f1bdf_9693f269b2(state, local_t2p_l7211_1a11e9c42c_0, local_t2p_l7212_6c0840b09c_1, local_t2p_l7213_8f2cddc7e7_2, local_t2p_l7214_76c3a8b6b7_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_9693f269b2"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_9693f269b2, unit_a28d0c353178, unit_b2f09dbb9d56, unit_de618a50001c
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_9693f269b2:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_8 as unit_b2f09dbb9d56
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_9693f269b2 = True
    with state._heap.frame(state, (local_t2p_l7211_1a11e9c42c_0, local_t2p_l7212_6c0840b09c_1, local_t2p_l7213_8f2cddc7e7_2, local_t2p_l7214_76c3a8b6b7_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l7213_8f2cddc7e7_2.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l7214_76c3a8b6b7_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncCreateCall_4046___db38678a25(state, value_6, value_8)
                _stmt_stack[-1].append(value_9)
                local_t2p_l7215_ee75b24c3c_9 = value_9
                _roots.scopes[-1].append(local_t2p_l7215_ee75b24c3c_9)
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
                value_11 = None
                try:
                    try:
                        _stmt_stack.append([])
                        try:
                            value_13 = local_t2p_l7215_ee75b24c3c_9
                            value_14 = _Cell(value_13)
                            _stmt_stack[-1].append(value_14)
                            value_15 = _Cell("@t2:async:102999:103006:parameterInput")
                            _stmt_stack[-1].append(value_15)
                            value_16 = local_t2p_l7214_76c3a8b6b7_3.get()
                            _stmt_stack[-1].append(value_16)
                            value_17 = _Cell(value_16)
                            _stmt_stack[-1].append(value_17)
                            value_18 = _Cell(0.0)
                            _stmt_stack[-1].append(value_18)
                            value_19 = unit_de618a50001c.fn_t2p_rt_core_ts_jsArgsFrom_102063____f77b86cb42(state, value_17, value_18)
                            _stmt_stack[-1].append(value_19)
                            value_20 = _Cell(value_19)
                            _stmt_stack[-1].append(value_20)
                            value_21 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncTemp_7517____62f75387a0(state, value_14, value_15, value_20)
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
                            value_22 = local_t2p_l7215_ee75b24c3c_9
                            value_23 = _Cell(value_22)
                            _stmt_stack[-1].append(value_23)
                            value_24 = _Cell("args_103002")
                            _stmt_stack[-1].append(value_24)
                            value_25 = _Cell("args")
                            _stmt_stack[-1].append(value_25)
                            value_26 = _Cell(True)
                            _stmt_stack[-1].append(value_26)
                            value_27 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_23, value_24, value_25, value_26)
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
                            value_28 = local_t2p_l7215_ee75b24c3c_9
                            value_29 = _Cell(value_28)
                            _stmt_stack[-1].append(value_29)
                            value_30 = local_t2p_l7211_1a11e9c42c_0.get()
                            _stmt_stack[-1].append(value_30)
                            value_31 = _Cell(value_30)
                            _stmt_stack[-1].append(value_31)
                            value_32 = local_t2p_l7212_6c0840b09c_1.get()
                            _stmt_stack[-1].append(value_32)
                            value_33 = _Cell(value_32)
                            _stmt_stack[-1].append(value_33)
                            def value_34(capture0, capture1):
                                def invoke(argument2):
                                    return unit_b2f09dbb9d56.fn____npm_cache_packages_e149b34141797f1bdf_3eb4e0653e(state, capture0, capture1, _Cell(argument2))
                                def clone():
                                    value_35 = capture0.get()
                                    value_36 = _storage._copy_e18b50ad06c684(value_35, True)
                                    value_37 = _Cell(value_36)
                                    value_38 = capture1.get()
                                    value_39 = _storage._copy_e18b50ad06c684(value_38, True)
                                    value_40 = _Cell(value_39)
                                    return value_34(value_37, value_40)
                                return _Function(unit_b2f09dbb9d56.fn____npm_cache_packages_e149b34141797f1bdf_3eb4e0653e, invoke, clone, state._function_code(unit_b2f09dbb9d56.fn____npm_cache_packages_e149b34141797f1bdf_3eb4e0653e), (state, capture0, capture1,))
                            value_41 = _roots.keep(value_34(value_31, value_33))
                            value_42 = _Cell(value_41)
                            _stmt_stack[-1].append(value_42)
                            value_43 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncStart_22679____71b9adcd91(state, value_29, value_42)
                            _stmt_stack[-1].append(value_43)
                            raise _Return(value_43)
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
                    except _Thrown as value_12:
                        if value_12.type_key == "_exception_e18b50ad06c684":
                            with _roots.heap.scope_context:
                                local_t2p_l7216_78faad439f_43 = _roots.bind(_Cell(value_12.value))
                                _stmt_stack.append([])
                                try:
                                    value_45 = local_t2p_l7215_ee75b24c3c_9
                                    value_46 = _Cell(value_45)
                                    _stmt_stack[-1].append(value_46)
                                    value_47 = local_t2p_l7216_78faad439f_43.get()
                                    _stmt_stack[-1].append(value_47)
                                    value_48 = _Cell(value_47)
                                    _stmt_stack[-1].append(value_48)
                                    value_49 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncThrow_13919____035f3d4f67(state, value_46, value_48)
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
                                    value_50 = local_t2p_l7215_ee75b24c3c_9
                                    value_51 = _Cell(value_50)
                                    _stmt_stack[-1].append(value_51)
                                    value_52 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncResult_8779____c593356314(state, value_51)
                                    _stmt_stack[-1].append(value_52)
                                    raise _Return(value_52)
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
                except BaseException as value_12:
                    value_11 = value_12
                if not isinstance(value_11, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_11):
                            pass
                    except BaseException as value_12:
                        value_11 = value_12
                if value_11 is not None:
                    raise value_11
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_52a90e40bf = False
def fn____npm_cache_packages_e149b34141797f1bdf_52a90e40bf(state, local_t2p_l7384_61473ed9b0_0, local_t2p_l7385_7bab457644_1, local_t2p_l7386_2e3809a6c7_2, local_t2p_l7387_90c679ac0b_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_52a90e40bf"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_52a90e40bf, unit_c5fed1039dd5, unit_fb61c2c6814e
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_52a90e40bf:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_7 as unit_fb61c2c6814e
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_52a90e40bf = True
    with state._heap.frame(state, (local_t2p_l7384_61473ed9b0_0, local_t2p_l7385_7bab457644_1, local_t2p_l7386_2e3809a6c7_2, local_t2p_l7387_90c679ac0b_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l7387_90c679ac0b_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l7384_61473ed9b0_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l7385_7bab457644_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l7387_90c679ac0b_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l7387_90c679ac0b_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_fb61c2c6814e.fn____npm_cache_packages_e149b34141797f1bdf_088948de80(state, value_6, value_8, value_10, value_15, value_20)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_1d785ed230 = False
def fn____npm_cache_packages_e149b34141797f1bdf_1d785ed230(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_1d785ed230"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_1d785ed230, unit_cf4162918c00
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_1d785ed230:
        from pcc_npm_zod.units.v4.core import schemas_204971f2e2 as unit_cf4162918c00
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_1d785ed230 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_66377a1b67.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn____npm_cache_packages_e149b34141797f1bdf_7a2448fcd2 = False
def fn____npm_cache_packages_e149b34141797f1bdf_7a2448fcd2(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_7a2448fcd2"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_7a2448fcd2, unit_cf4162918c00
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_7a2448fcd2:
        from pcc_npm_zod.units.v4.core import schemas_204971f2e2 as unit_cf4162918c00
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_7a2448fcd2 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_2b73fcae88.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn____npm_cache_packages_e149b34141797f1bdf_0ffe8114de = False
def fn____npm_cache_packages_e149b34141797f1bdf_0ffe8114de(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_0ffe8114de"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_0ffe8114de, unit_0cc707b6e6a3, unit_8bbb157562b1
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_0ffe8114de:
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_3 as unit_0cc707b6e6a3
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_0ffe8114de = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_schemas_js:22191")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell("isValidIBAN")
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(1.0)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("function isValidIBAN(input) {\n    if (!regexes.iban.test(input))\n        return false;\n    return isIso7064Mod97(input);\n}")
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(True)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(True)
                _stmt_stack[-1].append(value_6)
                def value_7():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_0cc707b6e6a3.fn____npm_cache_packages_e149b34141797f1bdf_8c057f6b09(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_7()
                    return _Function(unit_0cc707b6e6a3.fn____npm_cache_packages_e149b34141797f1bdf_8c057f6b09, invoke, clone, state._function_code(unit_0cc707b6e6a3.fn____npm_cache_packages_e149b34141797f1bdf_8c057f6b09), (state, ))
                value_8 = _roots.keep(value_7())
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_1, value_2, value_3, value_4, value_5, value_6, value_9)
                _stmt_stack[-1].append(value_10)
                _roots.operands[0].append(value_10)
                return value_10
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_70a5efa37e = False
def fn____npm_cache_packages_e149b34141797f1bdf_70a5efa37e(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_70a5efa37e"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_70a5efa37e, unit_cf4162918c00
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_70a5efa37e:
        from pcc_npm_zod.units.v4.core import schemas_204971f2e2 as unit_cf4162918c00
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_70a5efa37e = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_c64e24211b.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn____npm_cache_packages_e149b34141797f1bdf_878ae9991c = False
def fn____npm_cache_packages_e149b34141797f1bdf_878ae9991c(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_878ae9991c"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_878ae9991c, unit_cf4162918c00
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_878ae9991c:
        from pcc_npm_zod.units.v4.core import schemas_204971f2e2 as unit_cf4162918c00
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_878ae9991c = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_15a5177977.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn____npm_cache_packages_e149b34141797f1bdf_9ff2116633 = False
def fn____npm_cache_packages_e149b34141797f1bdf_9ff2116633(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_9ff2116633"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_9ff2116633, unit_cf4162918c00
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_9ff2116633:
        from pcc_npm_zod.units.v4.core import schemas_204971f2e2 as unit_cf4162918c00
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_9ff2116633 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_8d9013359e.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn____npm_cache_packages_e149b34141797f1bdf_048f127e15 = False
def fn____npm_cache_packages_e149b34141797f1bdf_048f127e15(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_048f127e15"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_048f127e15, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_048f127e15:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_048f127e15 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("$ZodUUID")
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_047b1719f9 = False
def fn____npm_cache_packages_e149b34141797f1bdf_047b1719f9(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_047b1719f9"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_047b1719f9, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_047b1719f9:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_047b1719f9 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("$ZodCUID2")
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_c4842ca72f = False
def fn____npm_cache_packages_e149b34141797f1bdf_c4842ca72f(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_c4842ca72f"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_c4842ca72f, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_c4842ca72f:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_c4842ca72f = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("$ZodMAC")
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_42c94bb425 = False
def fn____npm_cache_packages_e149b34141797f1bdf_42c94bb425(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_42c94bb425"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_42c94bb425, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_42c94bb425:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_42c94bb425 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("$ZodCustomStringFormat")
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_c426e7330c = False
def fn____npm_cache_packages_e149b34141797f1bdf_c426e7330c(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_c426e7330c"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_c426e7330c, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_c426e7330c:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_c426e7330c = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("$ZodIntersection")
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_7d1d02d38e = False
def fn____npm_cache_packages_e149b34141797f1bdf_7d1d02d38e(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_7d1d02d38e"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_7d1d02d38e, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_7d1d02d38e:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_7d1d02d38e = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("$ZodFile")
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
