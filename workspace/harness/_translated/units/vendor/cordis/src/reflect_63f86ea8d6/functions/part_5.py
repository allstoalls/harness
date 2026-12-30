# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_cordis_src_reflect_ts_t2p_call_ve_77f898f501 = False
def fn_vendor_cordis_src_reflect_ts_t2p_call_ve_77f898f501(state, local_t2p_l101_11840e347f_0, local_t2p_l102_cfdbf1cea5_1, local_t2p_l103_c6600a5705_2, local_t2p_l104_7e36effbcb_3):
    "Generated function: fn_vendor_cordis_src_reflect_ts_t2p_call_ve_77f898f501"
    global _linked_fn_vendor_cordis_src_reflect_ts_t2p_call_ve_77f898f501, unit_17c2fe8cd71e, unit_c5fed1039dd5
    if not _linked_fn_vendor_cordis_src_reflect_ts_t2p_call_ve_77f898f501:
        from harness._translated.units.vendor.cordis.src.reflect_63f86ea8d6.functions import part_2 as unit_17c2fe8cd71e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_vendor_cordis_src_reflect_ts_t2p_call_ve_77f898f501 = True
    with state._heap.frame(state, (local_t2p_l101_11840e347f_0, local_t2p_l102_cfdbf1cea5_1, local_t2p_l103_c6600a5705_2, local_t2p_l104_7e36effbcb_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l102_cfdbf1cea5_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l104_7e36effbcb_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l101_11840e347f_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l104_7e36effbcb_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_17c2fe8cd71e.fn_vendor_cordis_src_reflect_ts_isSpecialPr_2cc7020516(state, value_6, value_8, value_10, value_15)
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

_linked_fn_vendor_cordis_src_reflect_ts_t2p_ctor_44_efdd75a353 = False
def fn_vendor_cordis_src_reflect_ts_t2p_ctor_44_efdd75a353(state, local_t2p_l150_e87f8ce08f_0, local_t2p_l151_9fc4f6207a_1, local_t2p_l152_3241db987f_2, local_t2p_l153_32630c5be0_3, local_t2p_l154_d6377fcd0c_4):
    "Generated function: fn_vendor_cordis_src_reflect_ts_t2p_ctor_44_efdd75a353"
    global _linked_fn_vendor_cordis_src_reflect_ts_t2p_ctor_44_efdd75a353, unit_4d89f1d7a209, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cordis_src_reflect_ts_t2p_ctor_44_efdd75a353:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cordis_src_reflect_ts_t2p_ctor_44_efdd75a353 = True
    with state._heap.frame(state, (local_t2p_l150_e87f8ce08f_0, local_t2p_l151_9fc4f6207a_1, local_t2p_l152_3241db987f_2, local_t2p_l153_32630c5be0_3, local_t2p_l154_d6377fcd0c_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l151_9fc4f6207a_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell("ctx")
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l152_3241db987f_2.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSet_44537____5341e71e6f(state, value_7, value_8, value_10)
            except (_Return, _Thrown) as _stmt_error:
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
                value_12 = local_t2p_l151_9fc4f6207a_1.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell("prefix")
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l153_32630c5be0_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSet_44537____5341e71e6f(state, value_13, value_14, value_16)
            except (_Return, _Thrown) as _stmt_error:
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
                value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_18)
                return value_18
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_vendor_cordis_src_reflect_ts_t2p_method__1ac6fdf9a5 = False
def fn_vendor_cordis_src_reflect_ts_t2p_method__1ac6fdf9a5(state, local_t2p_l337_e2a8cb9c5b_0, local_t2p_l338_73e917c1d2_1, local_t2p_l339_697156627f_2, local_t2p_l340_8671252379_3):
    "Generated function: fn_vendor_cordis_src_reflect_ts_t2p_method__1ac6fdf9a5"
    global _linked_fn_vendor_cordis_src_reflect_ts_t2p_method__1ac6fdf9a5, unit_232313f05355, unit_5b13a77dc822, unit_5f1acd6a945c, unit_978244ecfe9e, unit_a28d0c353178, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_reflect_ts_t2p_method__1ac6fdf9a5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from harness._translated.units.vendor.cordis.src import utils_462e68b147 as unit_5b13a77dc822
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_reflect_ts_t2p_method__1ac6fdf9a5 = True
    with state._heap.frame(state, (local_t2p_l337_e2a8cb9c5b_0, local_t2p_l338_73e917c1d2_1, local_t2p_l339_697156627f_2, local_t2p_l340_8671252379_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_5 = local_t2p_l340_8671252379_3.get()
                        local_t2p_l341_e05c5baa67_5 = value_5
                        _roots.scopes[-1].append(local_t2p_l341_e05c5baa67_5)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_7 = local_t2p_l341_e05c5baa67_5
                    value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                    _stmt_stack[-1].append(value_8)
                    value_9 = _storage._equal_e18b50ad06c684(value_7, value_8)
                    if value_9:
                        value_11 = True
                        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_11,))
                        _stmt_stack[-1].append(value_12)
                        value_10 = value_12
                    else:
                        value_13 = local_t2p_l341_e05c5baa67_5
                        value_10 = value_13
                    value_14 = _roots.keep(value_10)
                local_t2p_l342_b343c6b969_14 = value_14
                _roots.scopes[-1].append(local_t2p_l342_b343c6b969_14)
            except (_Return, _Thrown) as _stmt_error:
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
                value_16 = _Cell("key")
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(False)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_16, value_17)
                _stmt_stack[-1].append(value_18)
                local_t2p_l343_a5205c3b57_18 = value_18
                _roots.scopes[-1].append(local_t2p_l343_a5205c3b57_18)
            except (_Return, _Thrown) as _stmt_error:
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
                value_20 = _Cell("impl")
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(False)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_20, value_21)
                _stmt_stack[-1].append(value_22)
                local_t2p_l344_14dfc5db96_22 = value_22
                _roots.scopes[-1].append(local_t2p_l344_14dfc5db96_22)
            except (_Return, _Thrown) as _stmt_error:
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
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_24 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f.get()
                            _stmt_stack[-1].append(value_24)
                            value_25 = _Cell(value_24)
                            _stmt_stack[-1].append(value_25)
                            value_26 = _Cell("normalizeServiceName")
                            _stmt_stack[-1].append(value_26)
                            value_27 = _Cell("normalizeServiceName")
                            _stmt_stack[-1].append(value_27)
                            value_28 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_25, value_26, value_27)
                            _stmt_stack[-1].append(value_28)
                            value_29 = _Cell(value_28)
                            _stmt_stack[-1].append(value_29)
                            value_30 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                            _stmt_stack[-1].append(value_30)
                            value_31 = _Cell(value_30)
                            _stmt_stack[-1].append(value_31)
                            with _roots.heap.scope_context:
                                try:
                                    value_32 = local_t2p_l339_697156627f_2.get()
                                    value_33 = _Cell(value_32)
                                    value_34 = _Vector([value_33], 1)
                                    local_t2p_l345_3f7dd99a61_34 = _roots.bind(_Cell(value_34))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_36 = _roots.keep(local_t2p_l345_3f7dd99a61_34)
                                value_37 = value_36
                            value_38 = _Cell(value_37)
                            _stmt_stack[-1].append(value_38)
                            value_39 = _Cell("normalizeServiceName")
                            _stmt_stack[-1].append(value_39)
                            value_40 = _Cell(True)
                            _stmt_stack[-1].append(value_40)
                            value_41 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_29, value_31, value_38, value_39, value_40)
                            _stmt_stack[-1].append(value_41)
                            local_t2p_l346_6915abd1f2_41 = value_41
                            _roots.scopes[-1].append(local_t2p_l346_6915abd1f2_41)
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_43 = local_t2p_l346_6915abd1f2_41
                            local_t2p_l339_697156627f_2.value = value_43
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_44 = local_t2p_l346_6915abd1f2_41
                        value_45 = value_44
                    value_46 = _roots.keep(value_45)
            except (_Return, _Thrown) as _stmt_error:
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
                value_47 = local_t2p_l343_a5205c3b57_18
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = local_t2p_l338_73e917c1d2_1.get()
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = _Cell("ctx")
                _stmt_stack[-1].append(value_51)
                value_52 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_50, value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = _Cell(value_52)
                _stmt_stack[-1].append(value_53)
                value_54 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f.get()
                _stmt_stack[-1].append(value_54)
                value_55 = _Cell(value_54)
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell("symbols")
                _stmt_stack[-1].append(value_56)
                value_57 = _Cell("symbols")
                _stmt_stack[-1].append(value_57)
                value_58 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_55, value_56, value_57)
                _stmt_stack[-1].append(value_58)
                value_59 = _Cell(value_58)
                _stmt_stack[-1].append(value_59)
                value_60 = _Cell("isolate")
                _stmt_stack[-1].append(value_60)
                value_61 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_59, value_60)
                _stmt_stack[-1].append(value_61)
                value_62 = _Cell(value_61)
                _stmt_stack[-1].append(value_62)
                value_63 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_53, value_62)
                _stmt_stack[-1].append(value_63)
                value_64 = _Cell(value_63)
                _stmt_stack[-1].append(value_64)
                value_65 = local_t2p_l339_697156627f_2.get()
                _stmt_stack[-1].append(value_65)
                value_66 = _Cell(value_65)
                _stmt_stack[-1].append(value_66)
                value_67 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_64, value_66)
                _stmt_stack[-1].append(value_67)
                value_68 = _Cell(value_67)
                _stmt_stack[-1].append(value_68)
                value_69 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_48, value_68)
            except (_Return, _Thrown) as _stmt_error:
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
                value_70 = local_t2p_l344_14dfc5db96_22
                value_71 = _Cell(value_70)
                _stmt_stack[-1].append(value_71)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_72 = local_t2p_l343_a5205c3b57_18
                        value_73 = _Cell(value_72)
                        _stmt_stack[-1].append(value_73)
                        value_74 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_73)
                        _stmt_stack[-1].append(value_74)
                        local_t2p_l347_8684e3be51_74 = value_74
                        _roots.scopes[-1].append(local_t2p_l347_8684e3be51_74)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_76 = local_t2p_l347_8684e3be51_74
                    value_77 = _Cell(value_76)
                    _stmt_stack[-1].append(value_77)
                    value_78 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_77)
                    if value_78:
                        value_80 = local_t2p_l338_73e917c1d2_1.get()
                        _stmt_stack[-1].append(value_80)
                        value_81 = _Cell(value_80)
                        _stmt_stack[-1].append(value_81)
                        value_82 = _Cell("store")
                        _stmt_stack[-1].append(value_82)
                        value_83 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_81, value_82)
                        _stmt_stack[-1].append(value_83)
                        value_84 = _Cell(value_83)
                        _stmt_stack[-1].append(value_84)
                        value_85 = local_t2p_l343_a5205c3b57_18
                        value_86 = _Cell(value_85)
                        _stmt_stack[-1].append(value_86)
                        value_87 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_86)
                        _stmt_stack[-1].append(value_87)
                        value_88 = _Cell(value_87)
                        _stmt_stack[-1].append(value_88)
                        value_89 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_84, value_88)
                        _stmt_stack[-1].append(value_89)
                        value_79 = value_89
                    else:
                        value_90 = local_t2p_l347_8684e3be51_74
                        value_79 = value_90
                    value_91 = _roots.keep(value_79)
                value_92 = _Cell(value_91)
                _stmt_stack[-1].append(value_92)
                value_93 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_71, value_92)
            except (_Return, _Thrown) as _stmt_error:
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
                value_94 = local_t2p_l344_14dfc5db96_22
                value_95 = _Cell(value_94)
                _stmt_stack[-1].append(value_95)
                value_96 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_95)
                _stmt_stack[-1].append(value_96)
                value_97 = _Cell(value_96)
                _stmt_stack[-1].append(value_97)
                value_98 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_97)
                value_99 = not (value_98)
                value_100 = value_99
                value_101 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_100,))
                _stmt_stack[-1].append(value_101)
                value_102 = _Cell(value_101)
                _stmt_stack[-1].append(value_102)
                value_103 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_102)
                if value_103:
                    try:
                        value_104 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _roots.operands[0].append(value_104)
                        return value_104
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
                    try:
                        value_105 = local_t2p_l342_b343c6b969_14
                        local_t2p_l348_5ae7dcd2e8_105 = value_105
                        _roots.scopes[-1].append(local_t2p_l348_5ae7dcd2e8_105)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_107 = local_t2p_l348_5ae7dcd2e8_105
                    value_108 = _Cell(value_107)
                    _stmt_stack[-1].append(value_108)
                    value_109 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_108)
                    if value_109:
                        value_111 = local_t2p_l344_14dfc5db96_22
                        value_112 = _Cell(value_111)
                        _stmt_stack[-1].append(value_112)
                        value_113 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_112)
                        _stmt_stack[-1].append(value_113)
                        value_114 = _Cell(value_113)
                        _stmt_stack[-1].append(value_114)
                        value_115 = _Cell("ctx")
                        _stmt_stack[-1].append(value_115)
                        value_116 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_114, value_115)
                        _stmt_stack[-1].append(value_116)
                        value_117 = _Cell(value_116)
                        _stmt_stack[-1].append(value_117)
                        value_118 = _Cell("fiber")
                        _stmt_stack[-1].append(value_118)
                        value_119 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_117, value_118)
                        _stmt_stack[-1].append(value_119)
                        value_120 = _Cell(value_119)
                        _stmt_stack[-1].append(value_120)
                        value_121 = _Cell("isReady")
                        _stmt_stack[-1].append(value_121)
                        value_122 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_120, value_121)
                        _stmt_stack[-1].append(value_122)
                        value_123 = _Cell(value_122)
                        _stmt_stack[-1].append(value_123)
                        value_124 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_123)
                        value_125 = not (value_124)
                        value_126 = value_125
                        value_127 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_126,))
                        _stmt_stack[-1].append(value_127)
                        value_110 = value_127
                    else:
                        value_128 = local_t2p_l348_5ae7dcd2e8_105
                        value_110 = value_128
                    value_129 = _roots.keep(value_110)
                value_130 = _Cell(value_129)
                _stmt_stack[-1].append(value_130)
                value_131 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_130)
                if value_131:
                    try:
                        value_132 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _roots.operands[0].append(value_132)
                        return value_132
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
                value_133 = local_t2p_l344_14dfc5db96_22
                value_134 = _Cell(value_133)
                _stmt_stack[-1].append(value_134)
                value_135 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_134)
                _stmt_stack[-1].append(value_135)
                _roots.operands[0].append(value_135)
                return value_135
            except (_Return, _Thrown) as _stmt_error:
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
                value_136 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_136)
                return value_136
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_vendor_cordis_src_reflect_ts_t2p_method__a797c827cb = False
def fn_vendor_cordis_src_reflect_ts_t2p_method__a797c827cb(state, local_t2p_l658_63d3135f75_0, local_t2p_l659_baca5b472a_1, local_t2p_l660_4f8a1c8e3f_2, local_t2p_l661_e945fede9b_3):
    "Generated function: fn_vendor_cordis_src_reflect_ts_t2p_method__a797c827cb"
    global _linked_fn_vendor_cordis_src_reflect_ts_t2p_method__a797c827cb, unit_232313f05355, unit_4d89f1d7a209, unit_5b13a77dc822, unit_5f1acd6a945c, unit_633a2436f9b6, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_vendor_cordis_src_reflect_ts_t2p_method__a797c827cb:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from harness._translated.units.vendor.cordis.src import utils_462e68b147 as unit_5b13a77dc822
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from harness._translated.units.vendor.cordis.src.reflect_63f86ea8d6.functions import part_b as unit_633a2436f9b6
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_vendor_cordis_src_reflect_ts_t2p_method__a797c827cb = True
    with state._heap.frame(state, (local_t2p_l658_63d3135f75_0, local_t2p_l659_baca5b472a_1, local_t2p_l660_4f8a1c8e3f_2, local_t2p_l661_e945fede9b_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_5 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f.get()
                            _stmt_stack[-1].append(value_5)
                            value_6 = _Cell(value_5)
                            _stmt_stack[-1].append(value_6)
                            value_7 = _Cell("normalizeServiceName")
                            _stmt_stack[-1].append(value_7)
                            value_8 = _Cell("normalizeServiceName")
                            _stmt_stack[-1].append(value_8)
                            value_9 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_6, value_7, value_8)
                            _stmt_stack[-1].append(value_9)
                            value_10 = _Cell(value_9)
                            _stmt_stack[-1].append(value_10)
                            value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                            _stmt_stack[-1].append(value_11)
                            value_12 = _Cell(value_11)
                            _stmt_stack[-1].append(value_12)
                            with _roots.heap.scope_context:
                                try:
                                    value_13 = local_t2p_l660_4f8a1c8e3f_2.get()
                                    value_14 = _Cell(value_13)
                                    value_15 = _Vector([value_14], 1)
                                    local_t2p_l662_a458eb8ed8_15 = _roots.bind(_Cell(value_15))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_17 = _roots.keep(local_t2p_l662_a458eb8ed8_15)
                                value_18 = value_17
                            value_19 = _Cell(value_18)
                            _stmt_stack[-1].append(value_19)
                            value_20 = _Cell("normalizeServiceName")
                            _stmt_stack[-1].append(value_20)
                            value_21 = _Cell(True)
                            _stmt_stack[-1].append(value_21)
                            value_22 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_10, value_12, value_19, value_20, value_21)
                            _stmt_stack[-1].append(value_22)
                            local_t2p_l663_97fcd78a94_22 = value_22
                            _roots.scopes[-1].append(local_t2p_l663_97fcd78a94_22)
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_24 = local_t2p_l663_97fcd78a94_22
                            local_t2p_l660_4f8a1c8e3f_2.value = value_24
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_25 = local_t2p_l663_97fcd78a94_22
                        value_26 = value_25
                    value_27 = _roots.keep(value_26)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_28 = local_t2p_l659_baca5b472a_1.get()
                        _stmt_stack[-1].append(value_28)
                        value_29 = _Cell(value_28)
                        _stmt_stack[-1].append(value_29)
                        value_30 = _Cell("ctx")
                        _stmt_stack[-1].append(value_30)
                        value_31 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_29, value_30)
                        _stmt_stack[-1].append(value_31)
                        value_32 = _Cell(value_31)
                        _stmt_stack[-1].append(value_32)
                        value_33 = _Cell("fiber")
                        _stmt_stack[-1].append(value_33)
                        value_34 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_32, value_33)
                        _stmt_stack[-1].append(value_34)
                        local_t2p_l664_0e5f0726fa_34 = value_34
                        _roots.scopes[-1].append(local_t2p_l664_0e5f0726fa_34)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_36 = local_t2p_l664_0e5f0726fa_34
                        value_37 = _Cell(value_36)
                        _stmt_stack[-1].append(value_37)
                        value_38 = "effect"
                        value_39 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_38,))
                        _stmt_stack[-1].append(value_39)
                        value_40 = _Cell(value_39)
                        _stmt_stack[-1].append(value_40)
                        value_41 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_37, value_40)
                        _stmt_stack[-1].append(value_41)
                        local_t2p_l665_f03452befc_41 = value_41
                        _roots.scopes[-1].append(local_t2p_l665_f03452befc_41)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_43 = local_t2p_l664_0e5f0726fa_34
                        value_44 = _Cell(value_43)
                        _stmt_stack[-1].append(value_44)
                        value_45 = local_t2p_l665_f03452befc_41
                        value_46 = _Cell(value_45)
                        _stmt_stack[-1].append(value_46)
                        value_47 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_44, value_46)
                        _stmt_stack[-1].append(value_47)
                        local_t2p_l666_e16dd55cc3_47 = value_47
                        _roots.scopes[-1].append(local_t2p_l666_e16dd55cc3_47)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_49 = local_t2p_l666_e16dd55cc3_47
                    value_50 = _Cell(value_49)
                    _stmt_stack[-1].append(value_50)
                    value_51 = local_t2p_l664_0e5f0726fa_34
                    value_52 = _Cell(value_51)
                    _stmt_stack[-1].append(value_52)
                    value_53 = local_t2p_l665_f03452befc_41
                    value_54 = _Cell(value_53)
                    _stmt_stack[-1].append(value_54)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_55 = _Cell("")
                            _stmt_stack[-1].append(value_55)
                            value_56 = _Cell(0.0)
                            _stmt_stack[-1].append(value_56)
                            value_57 = _Cell("")
                            _stmt_stack[-1].append(value_57)
                            value_58 = _Cell(False)
                            _stmt_stack[-1].append(value_58)
                            value_59 = _Cell(True)
                            _stmt_stack[-1].append(value_59)
                            value_60 = local_t2p_l658_63d3135f75_0.get()
                            _stmt_stack[-1].append(value_60)
                            value_61 = _Cell(value_60)
                            _stmt_stack[-1].append(value_61)
                            value_62 = local_t2p_l659_baca5b472a_1.get()
                            _stmt_stack[-1].append(value_62)
                            value_63 = _Cell(value_62)
                            _stmt_stack[-1].append(value_63)
                            value_64 = _roots.keep(local_t2p_l660_4f8a1c8e3f_2)
                            value_65 = _Cell(value_64)
                            _stmt_stack[-1].append(value_65)
                            value_66 = local_t2p_l661_e945fede9b_3.get()
                            _stmt_stack[-1].append(value_66)
                            value_67 = _Cell(value_66)
                            _stmt_stack[-1].append(value_67)
                            def value_68(capture0, capture1, capture2, capture3):
                                def invoke(argument4, argument5, argument6, argument7):
                                    return unit_633a2436f9b6.fn_vendor_cordis_src_reflect_ts_t2p_call_16_4f06ed4069(state, capture0, capture1, capture2, capture3, _Cell(argument4), _Cell(argument5), _Cell(argument6), _Cell(argument7))
                                def clone():
                                    value_69 = capture0.get()
                                    value_70 = _Cell(value_69)
                                    value_71 = capture1.get()
                                    value_72 = _storage._copy_e18b50ad06c684(value_71, True)
                                    value_73 = _Cell(value_72)
                                    value_74 = capture2.get()
                                    value_75 = _Cell(value_74)
                                    value_76 = capture3.get()
                                    value_77 = _storage._copy_e18b50ad06c684(value_76, True)
                                    value_78 = _Cell(value_77)
                                    return value_68(value_70, value_73, value_75, value_78)
                                return _Function(unit_633a2436f9b6.fn_vendor_cordis_src_reflect_ts_t2p_call_16_4f06ed4069, invoke, clone, state._function_code(unit_633a2436f9b6.fn_vendor_cordis_src_reflect_ts_t2p_call_16_4f06ed4069), (state, capture0, capture1, capture2, capture3,))
                            value_79 = _roots.keep(value_68(value_61, value_63, value_65, value_67))
                            value_80 = _Cell(value_79)
                            _stmt_stack[-1].append(value_80)
                            value_81 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_55, value_56, value_57, value_58, value_59, value_80)
                            _stmt_stack[-1].append(value_81)
                            value_82 = _Cell(value_81)
                            _stmt_stack[-1].append(value_82)
                            value_83 = "ctx.accessor("
                            value_84 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_83,))
                            _stmt_stack[-1].append(value_84)
                            value_85 = _Cell(value_84)
                            _stmt_stack[-1].append(value_85)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_86 = _Cell("JSON")
                                    _stmt_stack[-1].append(value_86)
                                    value_87 = _Cell(True)
                                    _stmt_stack[-1].append(value_87)
                                    value_88 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_86, value_87)
                                    _stmt_stack[-1].append(value_88)
                                    local_t2p_l667_78a377b956_88 = value_88
                                    _roots.scopes[-1].append(local_t2p_l667_78a377b956_88)
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_90 = local_t2p_l667_78a377b956_88
                                    value_91 = _Cell(value_90)
                                    _stmt_stack[-1].append(value_91)
                                    value_92 = "stringify"
                                    value_93 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_92,))
                                    _stmt_stack[-1].append(value_93)
                                    value_94 = _Cell(value_93)
                                    _stmt_stack[-1].append(value_94)
                                    value_95 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_91, value_94)
                                    _stmt_stack[-1].append(value_95)
                                    local_t2p_l668_105b601752_95 = value_95
                                    _roots.scopes[-1].append(local_t2p_l668_105b601752_95)
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_97 = local_t2p_l667_78a377b956_88
                                    value_98 = _Cell(value_97)
                                    _stmt_stack[-1].append(value_98)
                                    value_99 = local_t2p_l668_105b601752_95
                                    value_100 = _Cell(value_99)
                                    _stmt_stack[-1].append(value_100)
                                    value_101 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_98, value_100)
                                    _stmt_stack[-1].append(value_101)
                                    local_t2p_l669_b5eb9cb06d_101 = value_101
                                    _roots.scopes[-1].append(local_t2p_l669_b5eb9cb06d_101)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_103 = local_t2p_l669_b5eb9cb06d_101
                                value_104 = _Cell(value_103)
                                _stmt_stack[-1].append(value_104)
                                value_105 = local_t2p_l667_78a377b956_88
                                value_106 = _Cell(value_105)
                                _stmt_stack[-1].append(value_106)
                                value_107 = local_t2p_l668_105b601752_95
                                value_108 = _Cell(value_107)
                                _stmt_stack[-1].append(value_108)
                                with _roots.heap.scope_context:
                                    try:
                                        value_109 = local_t2p_l660_4f8a1c8e3f_2.get()
                                        value_110 = _Cell(value_109)
                                        value_111 = _Vector([value_110], 1)
                                        local_t2p_l670_82db0306ec_111 = _roots.bind(_Cell(value_111))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_113 = _roots.keep(local_t2p_l670_82db0306ec_111)
                                    value_114 = value_113
                                value_115 = _Cell(value_114)
                                _stmt_stack[-1].append(value_115)
                                value_116 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_104, value_106, value_108, value_115)
                                _stmt_stack[-1].append(value_116)
                                value_117 = value_116
                            value_118 = _Cell(value_117)
                            _stmt_stack[-1].append(value_118)
                            value_119 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_118)
                            _stmt_stack[-1].append(value_119)
                            value_120 = _Cell(value_119)
                            _stmt_stack[-1].append(value_120)
                            value_121 = ")"
                            value_122 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_121,))
                            _stmt_stack[-1].append(value_122)
                            value_123 = _Cell(value_122)
                            _stmt_stack[-1].append(value_123)
                            value_124 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_120, value_123)
                            _stmt_stack[-1].append(value_124)
                            value_125 = _Cell(value_124)
                            _stmt_stack[-1].append(value_125)
                            value_126 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_85, value_125)
                            _stmt_stack[-1].append(value_126)
                            value_127 = _Cell(value_126)
                            _stmt_stack[-1].append(value_127)
                            value_128 = _roots.keep(_Vector([value_82, value_127], 2))
                            local_t2p_l671_de96e09137_128 = _roots.bind(_Cell(value_128))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_130 = _roots.keep(local_t2p_l671_de96e09137_128)
                        value_131 = value_130
                    value_132 = _Cell(value_131)
                    _stmt_stack[-1].append(value_132)
                    value_133 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_50, value_52, value_54, value_132)
                    _stmt_stack[-1].append(value_133)
                    value_134 = value_133
                _roots.operands[0].append(value_134)
                return value_134
            except (_Return, _Thrown) as _stmt_error:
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
                value_135 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_135)
                return value_135
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_vendor_cordis_src_reflect_ts_t2p_method__d08948fc2a = False
def fn_vendor_cordis_src_reflect_ts_t2p_method__d08948fc2a(state, local_t2p_l691_23161ab220_0, local_t2p_l692_134db50d7d_1, local_t2p_l693_291882e2f9_2):
    "Generated function: fn_vendor_cordis_src_reflect_ts_t2p_method__d08948fc2a"
    global _linked_fn_vendor_cordis_src_reflect_ts_t2p_method__d08948fc2a, unit_1e10c5c55ee0, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_reflect_ts_t2p_method__d08948fc2a:
        from harness._translated.units.vendor.cordis.src.reflect_63f86ea8d6.functions import part_9 as unit_1e10c5c55ee0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_reflect_ts_t2p_method__d08948fc2a = True
    with state._heap.frame(state, (local_t2p_l691_23161ab220_0, local_t2p_l692_134db50d7d_1, local_t2p_l693_291882e2f9_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = _Cell("target")
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(False)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_4, value_5)
                _stmt_stack[-1].append(value_6)
                local_t2p_l694_4663863b8a_6 = value_6
                _roots.scopes[-1].append(local_t2p_l694_4663863b8a_6)
            except (_Return, _Thrown) as _stmt_error:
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
                value_8 = _Cell("prefix")
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(False)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_8, value_9)
                _stmt_stack[-1].append(value_10)
                local_t2p_l695_c036deef79_10 = value_10
                _roots.scopes[-1].append(local_t2p_l695_c036deef79_10)
            except (_Return, _Thrown) as _stmt_error:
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
                value_12 = local_t2p_l694_4663863b8a_6
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_14 = _Cell("Object")
                        _stmt_stack[-1].append(value_14)
                        value_15 = _Cell(True)
                        _stmt_stack[-1].append(value_15)
                        value_16 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_14, value_15)
                        _stmt_stack[-1].append(value_16)
                        local_t2p_l696_cdc11a75b6_16 = value_16
                        _roots.scopes[-1].append(local_t2p_l696_cdc11a75b6_16)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_18 = local_t2p_l696_cdc11a75b6_16
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = "freeze"
                        value_21 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_20,))
                        _stmt_stack[-1].append(value_21)
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_19, value_22)
                        _stmt_stack[-1].append(value_23)
                        local_t2p_l697_7c5a81d2ed_23 = value_23
                        _roots.scopes[-1].append(local_t2p_l697_7c5a81d2ed_23)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_25 = local_t2p_l696_cdc11a75b6_16
                        value_26 = _Cell(value_25)
                        _stmt_stack[-1].append(value_26)
                        value_27 = local_t2p_l697_7c5a81d2ed_23
                        value_28 = _Cell(value_27)
                        _stmt_stack[-1].append(value_28)
                        value_29 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_26, value_28)
                        _stmt_stack[-1].append(value_29)
                        local_t2p_l698_842daee19c_29 = value_29
                        _roots.scopes[-1].append(local_t2p_l698_842daee19c_29)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_31 = local_t2p_l698_842daee19c_29
                    value_32 = _Cell(value_31)
                    _stmt_stack[-1].append(value_32)
                    value_33 = local_t2p_l696_cdc11a75b6_16
                    value_34 = _Cell(value_33)
                    _stmt_stack[-1].append(value_34)
                    value_35 = local_t2p_l697_7c5a81d2ed_23
                    value_36 = _Cell(value_35)
                    _stmt_stack[-1].append(value_36)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_37 = _Cell("Object")
                                    _stmt_stack[-1].append(value_37)
                                    value_38 = _Cell(True)
                                    _stmt_stack[-1].append(value_38)
                                    value_39 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_37, value_38)
                                    _stmt_stack[-1].append(value_39)
                                    local_t2p_l699_7be156771c_39 = value_39
                                    _roots.scopes[-1].append(local_t2p_l699_7be156771c_39)
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_41 = local_t2p_l699_7be156771c_39
                                    value_42 = _Cell(value_41)
                                    _stmt_stack[-1].append(value_42)
                                    value_43 = "create"
                                    value_44 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_43,))
                                    _stmt_stack[-1].append(value_44)
                                    value_45 = _Cell(value_44)
                                    _stmt_stack[-1].append(value_45)
                                    value_46 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_42, value_45)
                                    _stmt_stack[-1].append(value_46)
                                    local_t2p_l700_7aaa304b72_46 = value_46
                                    _roots.scopes[-1].append(local_t2p_l700_7aaa304b72_46)
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_48 = local_t2p_l699_7be156771c_39
                                    value_49 = _Cell(value_48)
                                    _stmt_stack[-1].append(value_49)
                                    value_50 = local_t2p_l700_7aaa304b72_46
                                    value_51 = _Cell(value_50)
                                    _stmt_stack[-1].append(value_51)
                                    value_52 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_49, value_51)
                                    _stmt_stack[-1].append(value_52)
                                    local_t2p_l701_5f794eb7c4_52 = value_52
                                    _roots.scopes[-1].append(local_t2p_l701_5f794eb7c4_52)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_54 = local_t2p_l701_5f794eb7c4_52
                                value_55 = _Cell(value_54)
                                _stmt_stack[-1].append(value_55)
                                value_56 = local_t2p_l699_7be156771c_39
                                value_57 = _Cell(value_56)
                                _stmt_stack[-1].append(value_57)
                                value_58 = local_t2p_l700_7aaa304b72_46
                                value_59 = _Cell(value_58)
                                _stmt_stack[-1].append(value_59)
                                with _roots.heap.scope_context:
                                    try:
                                        value_60 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                                        value_61 = _Cell(value_60)
                                        value_62 = _Vector([value_61], 1)
                                        local_t2p_l702_aeca9e656a_62 = _roots.bind(_Cell(value_62))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_64 = _roots.keep(local_t2p_l702_aeca9e656a_62)
                                    value_65 = value_64
                                value_66 = _Cell(value_65)
                                _stmt_stack[-1].append(value_66)
                                value_67 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_55, value_57, value_59, value_66)
                                _stmt_stack[-1].append(value_67)
                                value_68 = value_67
                            value_69 = _Cell(value_68)
                            _stmt_stack[-1].append(value_69)
                            value_70 = _roots.keep(_Vector([value_69], 1))
                            local_t2p_l703_80f3c30de0_70 = _roots.bind(_Cell(value_70))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_72 = _roots.keep(local_t2p_l703_80f3c30de0_70)
                        value_73 = value_72
                    value_74 = _Cell(value_73)
                    _stmt_stack[-1].append(value_74)
                    value_75 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_32, value_34, value_36, value_74)
                    _stmt_stack[-1].append(value_75)
                    value_76 = value_75
                value_77 = _Cell(value_76)
                _stmt_stack[-1].append(value_77)
                value_78 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_13, value_77)
            except (_Return, _Thrown) as _stmt_error:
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
                value_79 = local_t2p_l695_c036deef79_10
                value_80 = _Cell(value_79)
                _stmt_stack[-1].append(value_80)
                value_81 = local_t2p_l693_291882e2f9_2.get()
                _stmt_stack[-1].append(value_81)
                value_82 = _Cell(value_81)
                _stmt_stack[-1].append(value_82)
                value_83 = ":"
                value_84 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_83,))
                _stmt_stack[-1].append(value_84)
                value_85 = _Cell(value_84)
                _stmt_stack[-1].append(value_85)
                value_86 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_82, value_85)
                _stmt_stack[-1].append(value_86)
                value_87 = _Cell(value_86)
                _stmt_stack[-1].append(value_87)
                value_88 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_80, value_87)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_89 = local_t2p_l692_134db50d7d_1.get()
                        local_t2p_l704_98633b8250_89 = value_89
                        _roots.scopes[-1].append(local_t2p_l704_98633b8250_89)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_91 = local_t2p_l704_98633b8250_89
                        value_92 = _Cell(value_91)
                        _stmt_stack[-1].append(value_92)
                        value_93 = "accessor"
                        value_94 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_93,))
                        _stmt_stack[-1].append(value_94)
                        value_95 = _Cell(value_94)
                        _stmt_stack[-1].append(value_95)
                        value_96 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_92, value_95)
                        _stmt_stack[-1].append(value_96)
                        local_t2p_l705_e7f5534963_96 = value_96
                        _roots.scopes[-1].append(local_t2p_l705_e7f5534963_96)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_98 = local_t2p_l704_98633b8250_89
                        value_99 = _Cell(value_98)
                        _stmt_stack[-1].append(value_99)
                        value_100 = local_t2p_l705_e7f5534963_96
                        value_101 = _Cell(value_100)
                        _stmt_stack[-1].append(value_101)
                        value_102 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_99, value_101)
                        _stmt_stack[-1].append(value_102)
                        local_t2p_l706_09657225a7_102 = value_102
                        _roots.scopes[-1].append(local_t2p_l706_09657225a7_102)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_104 = local_t2p_l706_09657225a7_102
                    value_105 = _Cell(value_104)
                    _stmt_stack[-1].append(value_105)
                    value_106 = local_t2p_l704_98633b8250_89
                    value_107 = _Cell(value_106)
                    _stmt_stack[-1].append(value_107)
                    value_108 = local_t2p_l705_e7f5534963_96
                    value_109 = _Cell(value_108)
                    _stmt_stack[-1].append(value_109)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_110 = local_t2p_l693_291882e2f9_2.get()
                            _stmt_stack[-1].append(value_110)
                            value_111 = _Cell(value_110)
                            _stmt_stack[-1].append(value_111)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_112 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                    _stmt_stack[-1].append(value_112)
                                    local_t2p_l707_808941561b_112 = value_112
                                    _roots.scopes[-1].append(local_t2p_l707_808941561b_112)
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_114 = local_t2p_l707_808941561b_112
                                    value_115 = _Cell(value_114)
                                    _stmt_stack[-1].append(value_115)
                                    value_116 = _Cell("get")
                                    _stmt_stack[-1].append(value_116)
                                    value_117 = _Cell("get")
                                    _stmt_stack[-1].append(value_117)
                                    value_118 = _Cell(0.0)
                                    _stmt_stack[-1].append(value_118)
                                    value_119 = _Cell("")
                                    _stmt_stack[-1].append(value_119)
                                    value_120 = _Cell(False)
                                    _stmt_stack[-1].append(value_120)
                                    value_121 = _Cell(True)
                                    _stmt_stack[-1].append(value_121)
                                    value_122 = local_t2p_l691_23161ab220_0.get()
                                    _stmt_stack[-1].append(value_122)
                                    value_123 = _Cell(value_122)
                                    _stmt_stack[-1].append(value_123)
                                    value_124 = local_t2p_l694_4663863b8a_6
                                    value_125 = _Cell(value_124)
                                    _stmt_stack[-1].append(value_125)
                                    value_126 = local_t2p_l695_c036deef79_10
                                    value_127 = _Cell(value_126)
                                    _stmt_stack[-1].append(value_127)
                                    def value_128(capture0, capture1, capture2):
                                        def invoke(argument3, argument4, argument5, argument6):
                                            return unit_1e10c5c55ee0.fn_vendor_cordis_src_reflect_ts_t2p_call_17_ce0152d508(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4), _Cell(argument5), _Cell(argument6))
                                        def clone():
                                            value_129 = capture0.get()
                                            value_130 = _Cell(value_129)
                                            value_131 = capture1.get()
                                            value_132 = _Cell(value_131)
                                            value_133 = capture2.get()
                                            value_134 = _Cell(value_133)
                                            return value_128(value_130, value_132, value_134)
                                        return _Function(unit_1e10c5c55ee0.fn_vendor_cordis_src_reflect_ts_t2p_call_17_ce0152d508, invoke, clone, state._function_code(unit_1e10c5c55ee0.fn_vendor_cordis_src_reflect_ts_t2p_call_17_ce0152d508), (state, capture0, capture1, capture2,))
                                    value_135 = _roots.keep(value_128(value_123, value_125, value_127))
                                    value_136 = _Cell(value_135)
                                    _stmt_stack[-1].append(value_136)
                                    value_137 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_117, value_118, value_119, value_120, value_121, value_136)
                                    _stmt_stack[-1].append(value_137)
                                    value_138 = _Cell(value_137)
                                    _stmt_stack[-1].append(value_138)
                                    value_139 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_115, value_116, value_138)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_140 = local_t2p_l707_808941561b_112
                                value_141 = value_140
                            value_142 = _Cell(value_141)
                            _stmt_stack[-1].append(value_142)
                            value_143 = _roots.keep(_Vector([value_111, value_142], 2))
                            local_t2p_l708_5e30f2c0b4_143 = _roots.bind(_Cell(value_143))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_145 = _roots.keep(local_t2p_l708_5e30f2c0b4_143)
                        value_146 = value_145
                    value_147 = _Cell(value_146)
                    _stmt_stack[-1].append(value_147)
                    value_148 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_105, value_107, value_109, value_147)
                    _stmt_stack[-1].append(value_148)
                    value_149 = value_148
                _roots.operands[0].append(value_149)
                return value_149
            except (_Return, _Thrown) as _stmt_error:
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
                value_150 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_150)
                return value_150
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_vendor_cordis_src_reflect_ts_t2p_generat_58e145eb4f = False
def fn_vendor_cordis_src_reflect_ts_t2p_generat_58e145eb4f(state, local_t2p_l808_fcfd6368a8_0, local_t2p_l809_89e6ac0d34_1, local_t2p_l810_81e3dd0f30_2, local_t2p_l811_dbc73851c1_3, local_t2p_l812_8be75d12a9_4) -> None:
    "Generated function: fn_vendor_cordis_src_reflect_ts_t2p_generat_58e145eb4f"
    global _linked_fn_vendor_cordis_src_reflect_ts_t2p_generat_58e145eb4f, unit_3d0c4d3b503e, unit_486a33170457, unit_a28d0c353178
    if not _linked_fn_vendor_cordis_src_reflect_ts_t2p_generat_58e145eb4f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from harness._translated.units.vendor.cordis.src.reflect_63f86ea8d6.functions import part_6 as unit_486a33170457
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_cordis_src_reflect_ts_t2p_generat_58e145eb4f = True
    with state._heap.frame(state, (local_t2p_l808_fcfd6368a8_0, local_t2p_l809_89e6ac0d34_1, local_t2p_l810_81e3dd0f30_2, local_t2p_l811_dbc73851c1_3, local_t2p_l812_8be75d12a9_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l812_8be75d12a9_4.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l812_8be75d12a9_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell("@t2:async:18151:18163:arrayPattern")
                _stmt_stack[-1].append(value_10)
                value_11 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsDestructureGet_398312___519dd5382c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_7, value_15)
            except (_Return, _Thrown) as _stmt_error:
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
                value_17 = local_t2p_l812_8be75d12a9_4.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l808_fcfd6368a8_0.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l809_89e6ac0d34_1.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = local_t2p_l810_81e3dd0f30_2.get()
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = local_t2p_l811_dbc73851c1_3.get()
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                def value_27(capture0, capture1, capture2, capture3):
                    def invoke(argument4):
                        return unit_486a33170457.fn_vendor_cordis_src_reflect_ts_t2p_generat_8de2148aa9(state, capture0, capture1, capture2, capture3, _Cell(argument4))
                    def clone():
                        value_28 = capture0.get()
                        value_29 = _storage._copy_e18b50ad06c684(value_28, True)
                        value_30 = _Cell(value_29)
                        value_31 = capture1.get()
                        value_32 = _storage._copy_e18b50ad06c684(value_31, True)
                        value_33 = _Cell(value_32)
                        value_34 = capture2.get()
                        value_35 = _Cell(value_34)
                        value_36 = capture3.get()
                        value_37 = _Cell(value_36)
                        return value_27(value_30, value_33, value_35, value_37)
                    return _Function(unit_486a33170457.fn_vendor_cordis_src_reflect_ts_t2p_generat_8de2148aa9, invoke, clone, state._function_code(unit_486a33170457.fn_vendor_cordis_src_reflect_ts_t2p_generat_8de2148aa9), (state, capture0, capture1, capture2, capture3,))
                value_38 = _roots.keep(value_27(value_20, value_22, value_24, value_26))
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_18, value_39)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cordis_src_reflect_ts_t2p_generat_30af10107b = False
def fn_vendor_cordis_src_reflect_ts_t2p_generat_30af10107b(state, local_t2p_l843_fa5e63dcb0_0, local_t2p_l844_629c53ca5e_1, local_t2p_l845_203952d32f_2, local_t2p_l846_4f06959680_3, local_t2p_l847_6e7a22aa7c_4) -> None:
    "Generated function: fn_vendor_cordis_src_reflect_ts_t2p_generat_30af10107b"
    global _linked_fn_vendor_cordis_src_reflect_ts_t2p_generat_30af10107b, unit_621a3ceec29a, unit_a28d0c353178
    if not _linked_fn_vendor_cordis_src_reflect_ts_t2p_generat_30af10107b:
        from harness._translated.units.vendor.cordis.src.reflect_63f86ea8d6.functions import part_0 as unit_621a3ceec29a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_cordis_src_reflect_ts_t2p_generat_30af10107b = True
    with state._heap.frame(state, (local_t2p_l843_fa5e63dcb0_0, local_t2p_l844_629c53ca5e_1, local_t2p_l845_203952d32f_2, local_t2p_l846_4f06959680_3, local_t2p_l847_6e7a22aa7c_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l847_6e7a22aa7c_4.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l847_6e7a22aa7c_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell("entries_17914")
                _stmt_stack[-1].append(value_10)
                value_11 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_7, value_12)
            except (_Return, _Thrown) as _stmt_error:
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
                value_14 = local_t2p_l847_6e7a22aa7c_4.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l843_fa5e63dcb0_0.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l844_629c53ca5e_1.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l845_203952d32f_2.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l846_4f06959680_3.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                def value_24(capture0, capture1, capture2, capture3):
                    def invoke(argument4):
                        return unit_621a3ceec29a.fn_vendor_cordis_src_reflect_ts_t2p_generat_c5b7841528(state, capture0, capture1, capture2, capture3, _Cell(argument4))
                    def clone():
                        value_25 = capture0.get()
                        value_26 = _storage._copy_e18b50ad06c684(value_25, True)
                        value_27 = _Cell(value_26)
                        value_28 = capture1.get()
                        value_29 = _storage._copy_e18b50ad06c684(value_28, True)
                        value_30 = _Cell(value_29)
                        value_31 = capture2.get()
                        value_32 = _Cell(value_31)
                        value_33 = capture3.get()
                        value_34 = _Cell(value_33)
                        return value_24(value_27, value_30, value_32, value_34)
                    return _Function(unit_621a3ceec29a.fn_vendor_cordis_src_reflect_ts_t2p_generat_c5b7841528, invoke, clone, state._function_code(unit_621a3ceec29a.fn_vendor_cordis_src_reflect_ts_t2p_generat_c5b7841528), (state, capture0, capture1, capture2, capture3,))
                value_35 = _roots.keep(value_24(value_17, value_19, value_21, value_23))
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_15, value_36)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cordis_src_reflect_ts_t2p_call_17_a2aa47be3a = False
def fn_vendor_cordis_src_reflect_ts_t2p_call_17_a2aa47be3a(state, local_t2p_l887_cde8f3ad78_0, local_t2p_l888_2e85d73c00_1, local_t2p_l889_49782b2e23_2, local_t2p_l890_81eec5714b_3, local_t2p_l891_d1382abcb2_4):
    "Generated function: fn_vendor_cordis_src_reflect_ts_t2p_call_17_a2aa47be3a"
    global _linked_fn_vendor_cordis_src_reflect_ts_t2p_call_17_a2aa47be3a, unit_c5fed1039dd5, unit_e52c2eb7c37a
    if not _linked_fn_vendor_cordis_src_reflect_ts_t2p_call_17_a2aa47be3a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from harness._translated.units.vendor.cordis.src.reflect_63f86ea8d6.functions import part_3 as unit_e52c2eb7c37a
        _linked_fn_vendor_cordis_src_reflect_ts_t2p_call_17_a2aa47be3a = True
    with state._heap.frame(state, (local_t2p_l887_cde8f3ad78_0, local_t2p_l888_2e85d73c00_1, local_t2p_l889_49782b2e23_2, local_t2p_l890_81eec5714b_3, local_t2p_l891_d1382abcb2_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l887_cde8f3ad78_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l891_d1382abcb2_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l888_2e85d73c00_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l889_49782b2e23_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l891_d1382abcb2_4.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(0.0)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_e52c2eb7c37a.fn_vendor_cordis_src_reflect_ts_t2p_fn_1795_5dbb413dc9(state, value_7, value_9, value_11, value_13, value_18)
                _stmt_stack[-1].append(value_19)
                _roots.operands[0].append(value_19)
                return value_19
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cordis_src_reflect_ts_t2p_ctor_84_6079f6635e = False
def fn_vendor_cordis_src_reflect_ts_t2p_ctor_84_6079f6635e(state, local_t2p_l1032_ef2c76b35d_0, local_t2p_l1033_2226c52d3e_1, local_t2p_l1034_89709077ed_2, local_t2p_l1035_96afe2a29e_3):
    "Generated function: fn_vendor_cordis_src_reflect_ts_t2p_ctor_84_6079f6635e"
    global _linked_fn_vendor_cordis_src_reflect_ts_t2p_ctor_84_6079f6635e, unit_232313f05355, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_5b13a77dc822, unit_5eff9a3dc39c, unit_5f1acd6a945c, unit_73e301235121, unit_9cf40e83cb9a, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_vendor_cordis_src_reflect_ts_t2p_ctor_84_6079f6635e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from harness._translated.units.vendor.cordis.src import utils_462e68b147 as unit_5b13a77dc822
        from harness._translated.units.vendor.cosmokit.src import index_58ce598c87 as unit_5eff9a3dc39c
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_vendor_cordis_src_reflect_ts_t2p_ctor_84_6079f6635e = True
    with state._heap.frame(state, (local_t2p_l1032_ef2c76b35d_0, local_t2p_l1033_2226c52d3e_1, local_t2p_l1034_89709077ed_2, local_t2p_l1035_96afe2a29e_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l1033_2226c52d3e_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell("ctx")
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l1034_89709077ed_2.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSet_44537____5341e71e6f(state, value_6, value_7, value_9)
            except (_Return, _Thrown) as _stmt_error:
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
                value_11 = local_t2p_l1033_2226c52d3e_1.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell("store")
                _stmt_stack[-1].append(value_13)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_14 = _Cell("Object")
                        _stmt_stack[-1].append(value_14)
                        value_15 = _Cell(True)
                        _stmt_stack[-1].append(value_15)
                        value_16 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_14, value_15)
                        _stmt_stack[-1].append(value_16)
                        local_t2p_l1036_fc230e2556_16 = value_16
                        _roots.scopes[-1].append(local_t2p_l1036_fc230e2556_16)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_18 = local_t2p_l1036_fc230e2556_16
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = "create"
                        value_21 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_20,))
                        _stmt_stack[-1].append(value_21)
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_19, value_22)
                        _stmt_stack[-1].append(value_23)
                        local_t2p_l1037_810c09e7d3_23 = value_23
                        _roots.scopes[-1].append(local_t2p_l1037_810c09e7d3_23)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_25 = local_t2p_l1036_fc230e2556_16
                        value_26 = _Cell(value_25)
                        _stmt_stack[-1].append(value_26)
                        value_27 = local_t2p_l1037_810c09e7d3_23
                        value_28 = _Cell(value_27)
                        _stmt_stack[-1].append(value_28)
                        value_29 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_26, value_28)
                        _stmt_stack[-1].append(value_29)
                        local_t2p_l1038_e517f62b16_29 = value_29
                        _roots.scopes[-1].append(local_t2p_l1038_e517f62b16_29)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_31 = local_t2p_l1038_e517f62b16_29
                    value_32 = _Cell(value_31)
                    _stmt_stack[-1].append(value_32)
                    value_33 = local_t2p_l1036_fc230e2556_16
                    value_34 = _Cell(value_33)
                    _stmt_stack[-1].append(value_34)
                    value_35 = local_t2p_l1037_810c09e7d3_23
                    value_36 = _Cell(value_35)
                    _stmt_stack[-1].append(value_36)
                    with _roots.heap.scope_context:
                        try:
                            value_37 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                            value_38 = _Cell(value_37)
                            value_39 = _Vector([value_38], 1)
                            local_t2p_l1039_1785849b0e_39 = _roots.bind(_Cell(value_39))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_41 = _roots.keep(local_t2p_l1039_1785849b0e_39)
                        value_42 = value_41
                    value_43 = _Cell(value_42)
                    _stmt_stack[-1].append(value_43)
                    value_44 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_32, value_34, value_36, value_43)
                    _stmt_stack[-1].append(value_44)
                    value_45 = value_44
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsDefineClassField_36711__b1f94213e7(state, value_12, value_13, value_46)
            except (_Return, _Thrown) as _stmt_error:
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
                value_48 = local_t2p_l1033_2226c52d3e_1.get()
                _stmt_stack[-1].append(value_48)
                value_49 = _Cell(value_48)
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell("props")
                _stmt_stack[-1].append(value_50)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_51 = _Cell("Object")
                        _stmt_stack[-1].append(value_51)
                        value_52 = _Cell(True)
                        _stmt_stack[-1].append(value_52)
                        value_53 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_51, value_52)
                        _stmt_stack[-1].append(value_53)
                        local_t2p_l1040_4a3a623d6b_53 = value_53
                        _roots.scopes[-1].append(local_t2p_l1040_4a3a623d6b_53)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_55 = local_t2p_l1040_4a3a623d6b_53
                        value_56 = _Cell(value_55)
                        _stmt_stack[-1].append(value_56)
                        value_57 = "create"
                        value_58 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_57,))
                        _stmt_stack[-1].append(value_58)
                        value_59 = _Cell(value_58)
                        _stmt_stack[-1].append(value_59)
                        value_60 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_56, value_59)
                        _stmt_stack[-1].append(value_60)
                        local_t2p_l1041_ac7d1b4b58_60 = value_60
                        _roots.scopes[-1].append(local_t2p_l1041_ac7d1b4b58_60)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_62 = local_t2p_l1040_4a3a623d6b_53
                        value_63 = _Cell(value_62)
                        _stmt_stack[-1].append(value_63)
                        value_64 = local_t2p_l1041_ac7d1b4b58_60
                        value_65 = _Cell(value_64)
                        _stmt_stack[-1].append(value_65)
                        value_66 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_63, value_65)
                        _stmt_stack[-1].append(value_66)
                        local_t2p_l1042_a61ab5391d_66 = value_66
                        _roots.scopes[-1].append(local_t2p_l1042_a61ab5391d_66)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_68 = local_t2p_l1042_a61ab5391d_66
                    value_69 = _Cell(value_68)
                    _stmt_stack[-1].append(value_69)
                    value_70 = local_t2p_l1040_4a3a623d6b_53
                    value_71 = _Cell(value_70)
                    _stmt_stack[-1].append(value_71)
                    value_72 = local_t2p_l1041_ac7d1b4b58_60
                    value_73 = _Cell(value_72)
                    _stmt_stack[-1].append(value_73)
                    with _roots.heap.scope_context:
                        try:
                            value_74 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                            value_75 = _Cell(value_74)
                            value_76 = _Vector([value_75], 1)
                            local_t2p_l1043_5ebca06a31_76 = _roots.bind(_Cell(value_76))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_78 = _roots.keep(local_t2p_l1043_5ebca06a31_76)
                        value_79 = value_78
                    value_80 = _Cell(value_79)
                    _stmt_stack[-1].append(value_80)
                    value_81 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_69, value_71, value_73, value_80)
                    _stmt_stack[-1].append(value_81)
                    value_82 = value_81
                value_83 = _Cell(value_82)
                _stmt_stack[-1].append(value_83)
                value_84 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsDefineClassField_36711__b1f94213e7(state, value_49, value_50, value_83)
            except (_Return, _Thrown) as _stmt_error:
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
                value_85 = local_t2p_l1033_2226c52d3e_1.get()
                _stmt_stack[-1].append(value_85)
                value_86 = _Cell(value_85)
                _stmt_stack[-1].append(value_86)
                value_87 = _Cell("_implCounter")
                _stmt_stack[-1].append(value_87)
                value_88 = 0.0
                value_89 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_88,))
                _stmt_stack[-1].append(value_89)
                value_90 = _Cell(value_89)
                _stmt_stack[-1].append(value_90)
                value_91 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsDefineClassField_36711__b1f94213e7(state, value_86, value_87, value_90)
            except (_Return, _Thrown) as _stmt_error:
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
                value_92 = state.global_vendor_cosmokit_src_index_ts_t2p_module__15ef790459.get()
                _stmt_stack[-1].append(value_92)
                value_93 = _Cell(value_92)
                _stmt_stack[-1].append(value_93)
                value_94 = _Cell("defineProperty")
                _stmt_stack[-1].append(value_94)
                value_95 = _Cell("defineProperty")
                _stmt_stack[-1].append(value_95)
                value_96 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_93, value_94, value_95)
                _stmt_stack[-1].append(value_96)
                value_97 = _Cell(value_96)
                _stmt_stack[-1].append(value_97)
                value_98 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_98)
                value_99 = _Cell(value_98)
                _stmt_stack[-1].append(value_99)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_100 = local_t2p_l1033_2226c52d3e_1.get()
                        _stmt_stack[-1].append(value_100)
                        value_101 = _Cell(value_100)
                        _stmt_stack[-1].append(value_101)
                        value_102 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f.get()
                        _stmt_stack[-1].append(value_102)
                        value_103 = _Cell(value_102)
                        _stmt_stack[-1].append(value_103)
                        value_104 = _Cell("symbols")
                        _stmt_stack[-1].append(value_104)
                        value_105 = _Cell("symbols")
                        _stmt_stack[-1].append(value_105)
                        value_106 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_103, value_104, value_105)
                        _stmt_stack[-1].append(value_106)
                        value_107 = _Cell(value_106)
                        _stmt_stack[-1].append(value_107)
                        value_108 = _Cell("tracker")
                        _stmt_stack[-1].append(value_108)
                        value_109 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_107, value_108)
                        _stmt_stack[-1].append(value_109)
                        value_110 = _Cell(value_109)
                        _stmt_stack[-1].append(value_110)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_111 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                _stmt_stack[-1].append(value_111)
                                local_t2p_l1044_8a09be45bd_111 = value_111
                                _roots.scopes[-1].append(local_t2p_l1044_8a09be45bd_111)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_113 = local_t2p_l1044_8a09be45bd_111
                                value_114 = _Cell(value_113)
                                _stmt_stack[-1].append(value_114)
                                value_115 = _Cell("property")
                                _stmt_stack[-1].append(value_115)
                                value_116 = "ctx"
                                value_117 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_116,))
                                _stmt_stack[-1].append(value_117)
                                value_118 = _Cell(value_117)
                                _stmt_stack[-1].append(value_118)
                                value_119 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_114, value_115, value_118)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_120 = local_t2p_l1044_8a09be45bd_111
                                value_121 = _Cell(value_120)
                                _stmt_stack[-1].append(value_121)
                                value_122 = _Cell("noShadow")
                                _stmt_stack[-1].append(value_122)
                                value_123 = True
                                value_124 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_123,))
                                _stmt_stack[-1].append(value_124)
                                value_125 = _Cell(value_124)
                                _stmt_stack[-1].append(value_125)
                                value_126 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_121, value_122, value_125)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_127 = local_t2p_l1044_8a09be45bd_111
                            value_128 = value_127
                        value_129 = _Cell(value_128)
                        _stmt_stack[-1].append(value_129)
                        value_130 = _roots.keep(_Vector([value_101, value_110, value_129], 3))
                        local_t2p_l1045_ab2d5a769b_130 = _roots.bind(_Cell(value_130))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_132 = _roots.keep(local_t2p_l1045_ab2d5a769b_130)
                    value_133 = value_132
                value_134 = _Cell(value_133)
                _stmt_stack[-1].append(value_134)
                value_135 = _Cell("defineProperty")
                _stmt_stack[-1].append(value_135)
                value_136 = _Cell(True)
                _stmt_stack[-1].append(value_136)
                value_137 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_97, value_99, value_134, value_135, value_136)
                _stmt_stack[-1].append(value_137)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_138 = local_t2p_l1033_2226c52d3e_1.get()
                        local_t2p_l1046_8a5979f102_138 = value_138
                        _roots.scopes[-1].append(local_t2p_l1046_8a5979f102_138)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_140 = local_t2p_l1046_8a5979f102_138
                        value_141 = _Cell(value_140)
                        _stmt_stack[-1].append(value_141)
                        value_142 = "mixin"
                        value_143 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_142,))
                        _stmt_stack[-1].append(value_143)
                        value_144 = _Cell(value_143)
                        _stmt_stack[-1].append(value_144)
                        value_145 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_141, value_144)
                        _stmt_stack[-1].append(value_145)
                        local_t2p_l1047_ebda1aa032_145 = value_145
                        _roots.scopes[-1].append(local_t2p_l1047_ebda1aa032_145)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_147 = local_t2p_l1046_8a5979f102_138
                        value_148 = _Cell(value_147)
                        _stmt_stack[-1].append(value_148)
                        value_149 = local_t2p_l1047_ebda1aa032_145
                        value_150 = _Cell(value_149)
                        _stmt_stack[-1].append(value_150)
                        value_151 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_148, value_150)
                        _stmt_stack[-1].append(value_151)
                        local_t2p_l1048_766e164b27_151 = value_151
                        _roots.scopes[-1].append(local_t2p_l1048_766e164b27_151)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_153 = local_t2p_l1048_766e164b27_151
                    value_154 = _Cell(value_153)
                    _stmt_stack[-1].append(value_154)
                    value_155 = local_t2p_l1046_8a5979f102_138
                    value_156 = _Cell(value_155)
                    _stmt_stack[-1].append(value_156)
                    value_157 = local_t2p_l1047_ebda1aa032_145
                    value_158 = _Cell(value_157)
                    _stmt_stack[-1].append(value_158)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_159 = "reflect"
                            value_160 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_159,))
                            _stmt_stack[-1].append(value_160)
                            value_161 = _Cell(value_160)
                            _stmt_stack[-1].append(value_161)
                            with _roots.heap.scope_context:
                                try:
                                    value_162 = "get"
                                    value_163 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_162,))
                                    value_164 = _Cell(value_163)
                                    value_165 = "set"
                                    value_166 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_165,))
                                    value_167 = _Cell(value_166)
                                    value_168 = "provide"
                                    value_169 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_168,))
                                    value_170 = _Cell(value_169)
                                    value_171 = "accessor"
                                    value_172 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_171,))
                                    value_173 = _Cell(value_172)
                                    value_174 = "mixin"
                                    value_175 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_174,))
                                    value_176 = _Cell(value_175)
                                    value_177 = _Vector([value_164, value_167, value_170, value_173, value_176], 5)
                                    local_t2p_l1049_1a0bc7ea77_177 = _roots.bind(_Cell(value_177))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_179 = _roots.keep(local_t2p_l1049_1a0bc7ea77_177)
                                value_180 = value_179
                            value_181 = _Cell(value_180)
                            _stmt_stack[-1].append(value_181)
                            value_182 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_181)
                            _stmt_stack[-1].append(value_182)
                            value_183 = _Cell(value_182)
                            _stmt_stack[-1].append(value_183)
                            value_184 = _roots.keep(_Vector([value_161, value_183], 2))
                            local_t2p_l1050_c6e972a369_184 = _roots.bind(_Cell(value_184))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_186 = _roots.keep(local_t2p_l1050_c6e972a369_184)
                        value_187 = value_186
                    value_188 = _Cell(value_187)
                    _stmt_stack[-1].append(value_188)
                    value_189 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_154, value_156, value_158, value_188)
                    _stmt_stack[-1].append(value_189)
                    value_190 = value_189
            except (_Return, _Thrown) as _stmt_error:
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
                        value_191 = local_t2p_l1033_2226c52d3e_1.get()
                        local_t2p_l1051_c275c7fbfe_191 = value_191
                        _roots.scopes[-1].append(local_t2p_l1051_c275c7fbfe_191)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_193 = local_t2p_l1051_c275c7fbfe_191
                        value_194 = _Cell(value_193)
                        _stmt_stack[-1].append(value_194)
                        value_195 = "mixin"
                        value_196 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_195,))
                        _stmt_stack[-1].append(value_196)
                        value_197 = _Cell(value_196)
                        _stmt_stack[-1].append(value_197)
                        value_198 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_194, value_197)
                        _stmt_stack[-1].append(value_198)
                        local_t2p_l1052_78b45c0cec_198 = value_198
                        _roots.scopes[-1].append(local_t2p_l1052_78b45c0cec_198)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_200 = local_t2p_l1051_c275c7fbfe_191
                        value_201 = _Cell(value_200)
                        _stmt_stack[-1].append(value_201)
                        value_202 = local_t2p_l1052_78b45c0cec_198
                        value_203 = _Cell(value_202)
                        _stmt_stack[-1].append(value_203)
                        value_204 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_201, value_203)
                        _stmt_stack[-1].append(value_204)
                        local_t2p_l1053_2918442e62_204 = value_204
                        _roots.scopes[-1].append(local_t2p_l1053_2918442e62_204)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_206 = local_t2p_l1053_2918442e62_204
                    value_207 = _Cell(value_206)
                    _stmt_stack[-1].append(value_207)
                    value_208 = local_t2p_l1051_c275c7fbfe_191
                    value_209 = _Cell(value_208)
                    _stmt_stack[-1].append(value_209)
                    value_210 = local_t2p_l1052_78b45c0cec_198
                    value_211 = _Cell(value_210)
                    _stmt_stack[-1].append(value_211)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_212 = "fiber"
                            value_213 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_212,))
                            _stmt_stack[-1].append(value_213)
                            value_214 = _Cell(value_213)
                            _stmt_stack[-1].append(value_214)
                            with _roots.heap.scope_context:
                                try:
                                    value_215 = "runtime"
                                    value_216 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_215,))
                                    value_217 = _Cell(value_216)
                                    value_218 = "effect"
                                    value_219 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_218,))
                                    value_220 = _Cell(value_219)
                                    value_221 = _Vector([value_217, value_220], 2)
                                    local_t2p_l1054_6d22659b4b_221 = _roots.bind(_Cell(value_221))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_223 = _roots.keep(local_t2p_l1054_6d22659b4b_221)
                                value_224 = value_223
                            value_225 = _Cell(value_224)
                            _stmt_stack[-1].append(value_225)
                            value_226 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_225)
                            _stmt_stack[-1].append(value_226)
                            value_227 = _Cell(value_226)
                            _stmt_stack[-1].append(value_227)
                            value_228 = _roots.keep(_Vector([value_214, value_227], 2))
                            local_t2p_l1055_c754651b30_228 = _roots.bind(_Cell(value_228))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_230 = _roots.keep(local_t2p_l1055_c754651b30_228)
                        value_231 = value_230
                    value_232 = _Cell(value_231)
                    _stmt_stack[-1].append(value_232)
                    value_233 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_207, value_209, value_211, value_232)
                    _stmt_stack[-1].append(value_233)
                    value_234 = value_233
            except (_Return, _Thrown) as _stmt_error:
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
                        value_235 = local_t2p_l1033_2226c52d3e_1.get()
                        local_t2p_l1056_07a6cac437_235 = value_235
                        _roots.scopes[-1].append(local_t2p_l1056_07a6cac437_235)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_237 = local_t2p_l1056_07a6cac437_235
                        value_238 = _Cell(value_237)
                        _stmt_stack[-1].append(value_238)
                        value_239 = "mixin"
                        value_240 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_239,))
                        _stmt_stack[-1].append(value_240)
                        value_241 = _Cell(value_240)
                        _stmt_stack[-1].append(value_241)
                        value_242 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_238, value_241)
                        _stmt_stack[-1].append(value_242)
                        local_t2p_l1057_38a370793d_242 = value_242
                        _roots.scopes[-1].append(local_t2p_l1057_38a370793d_242)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_244 = local_t2p_l1056_07a6cac437_235
                        value_245 = _Cell(value_244)
                        _stmt_stack[-1].append(value_245)
                        value_246 = local_t2p_l1057_38a370793d_242
                        value_247 = _Cell(value_246)
                        _stmt_stack[-1].append(value_247)
                        value_248 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_245, value_247)
                        _stmt_stack[-1].append(value_248)
                        local_t2p_l1058_45c2ad1b1e_248 = value_248
                        _roots.scopes[-1].append(local_t2p_l1058_45c2ad1b1e_248)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_250 = local_t2p_l1058_45c2ad1b1e_248
                    value_251 = _Cell(value_250)
                    _stmt_stack[-1].append(value_251)
                    value_252 = local_t2p_l1056_07a6cac437_235
                    value_253 = _Cell(value_252)
                    _stmt_stack[-1].append(value_253)
                    value_254 = local_t2p_l1057_38a370793d_242
                    value_255 = _Cell(value_254)
                    _stmt_stack[-1].append(value_255)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_256 = "registry"
                            value_257 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_256,))
                            _stmt_stack[-1].append(value_257)
                            value_258 = _Cell(value_257)
                            _stmt_stack[-1].append(value_258)
                            with _roots.heap.scope_context:
                                try:
                                    value_259 = "inject"
                                    value_260 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_259,))
                                    value_261 = _Cell(value_260)
                                    value_262 = "use"
                                    value_263 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_262,))
                                    value_264 = _Cell(value_263)
                                    value_265 = "plugin"
                                    value_266 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_265,))
                                    value_267 = _Cell(value_266)
                                    value_268 = _Vector([value_261, value_264, value_267], 3)
                                    local_t2p_l1059_28710943fe_268 = _roots.bind(_Cell(value_268))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_270 = _roots.keep(local_t2p_l1059_28710943fe_268)
                                value_271 = value_270
                            value_272 = _Cell(value_271)
                            _stmt_stack[-1].append(value_272)
                            value_273 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_272)
                            _stmt_stack[-1].append(value_273)
                            value_274 = _Cell(value_273)
                            _stmt_stack[-1].append(value_274)
                            value_275 = _roots.keep(_Vector([value_258, value_274], 2))
                            local_t2p_l1060_b52a25be5c_275 = _roots.bind(_Cell(value_275))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_277 = _roots.keep(local_t2p_l1060_b52a25be5c_275)
                        value_278 = value_277
                    value_279 = _Cell(value_278)
                    _stmt_stack[-1].append(value_279)
                    value_280 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_251, value_253, value_255, value_279)
                    _stmt_stack[-1].append(value_280)
                    value_281 = value_280
            except (_Return, _Thrown) as _stmt_error:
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
                        value_282 = local_t2p_l1033_2226c52d3e_1.get()
                        local_t2p_l1061_5e89641294_282 = value_282
                        _roots.scopes[-1].append(local_t2p_l1061_5e89641294_282)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_284 = local_t2p_l1061_5e89641294_282
                        value_285 = _Cell(value_284)
                        _stmt_stack[-1].append(value_285)
                        value_286 = "mixin"
                        value_287 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_286,))
                        _stmt_stack[-1].append(value_287)
                        value_288 = _Cell(value_287)
                        _stmt_stack[-1].append(value_288)
                        value_289 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_285, value_288)
                        _stmt_stack[-1].append(value_289)
                        local_t2p_l1062_6b4fc901c6_289 = value_289
                        _roots.scopes[-1].append(local_t2p_l1062_6b4fc901c6_289)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_291 = local_t2p_l1061_5e89641294_282
                        value_292 = _Cell(value_291)
                        _stmt_stack[-1].append(value_292)
                        value_293 = local_t2p_l1062_6b4fc901c6_289
                        value_294 = _Cell(value_293)
                        _stmt_stack[-1].append(value_294)
                        value_295 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_292, value_294)
                        _stmt_stack[-1].append(value_295)
                        local_t2p_l1063_0832bcb60b_295 = value_295
                        _roots.scopes[-1].append(local_t2p_l1063_0832bcb60b_295)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_297 = local_t2p_l1063_0832bcb60b_295
                    value_298 = _Cell(value_297)
                    _stmt_stack[-1].append(value_298)
                    value_299 = local_t2p_l1061_5e89641294_282
                    value_300 = _Cell(value_299)
                    _stmt_stack[-1].append(value_300)
                    value_301 = local_t2p_l1062_6b4fc901c6_289
                    value_302 = _Cell(value_301)
                    _stmt_stack[-1].append(value_302)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_303 = "events"
                            value_304 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_303,))
                            _stmt_stack[-1].append(value_304)
                            value_305 = _Cell(value_304)
                            _stmt_stack[-1].append(value_305)
                            with _roots.heap.scope_context:
                                try:
                                    value_306 = "on"
                                    value_307 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_306,))
                                    value_308 = _Cell(value_307)
                                    value_309 = "once"
                                    value_310 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_309,))
                                    value_311 = _Cell(value_310)
                                    value_312 = "parallel"
                                    value_313 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_312,))
                                    value_314 = _Cell(value_313)
                                    value_315 = "emit"
                                    value_316 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_315,))
                                    value_317 = _Cell(value_316)
                                    value_318 = "serial"
                                    value_319 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_318,))
                                    value_320 = _Cell(value_319)
                                    value_321 = "bail"
                                    value_322 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_321,))
                                    value_323 = _Cell(value_322)
                                    value_324 = "waterfall"
                                    value_325 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_324,))
                                    value_326 = _Cell(value_325)
                                    value_327 = _Vector([value_308, value_311, value_314, value_317, value_320, value_323, value_326], 7)
                                    local_t2p_l1064_86bb99a3f7_327 = _roots.bind(_Cell(value_327))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_329 = _roots.keep(local_t2p_l1064_86bb99a3f7_327)
                                value_330 = value_329
                            value_331 = _Cell(value_330)
                            _stmt_stack[-1].append(value_331)
                            value_332 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_331)
                            _stmt_stack[-1].append(value_332)
                            value_333 = _Cell(value_332)
                            _stmt_stack[-1].append(value_333)
                            value_334 = _roots.keep(_Vector([value_305, value_333], 2))
                            local_t2p_l1065_b6437e2bdf_334 = _roots.bind(_Cell(value_334))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_336 = _roots.keep(local_t2p_l1065_b6437e2bdf_334)
                        value_337 = value_336
                    value_338 = _Cell(value_337)
                    _stmt_stack[-1].append(value_338)
                    value_339 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_298, value_300, value_302, value_338)
                    _stmt_stack[-1].append(value_339)
                    value_340 = value_339
            except (_Return, _Thrown) as _stmt_error:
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
                value_341 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_341)
                return value_341
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_vendor_cordis_src_reflect_ts_t2p_constru_359b235b24 = False
def fn_vendor_cordis_src_reflect_ts_t2p_constru_359b235b24(state, local_t2p_l1066_a9cef2f0ee_0, local_t2p_l1067_c3e4b71e2a_1, local_t2p_l1068_9c6f4a6a20_2, local_t2p_l1069_35e641afb9_3):
    "Generated function: fn_vendor_cordis_src_reflect_ts_t2p_constru_359b235b24"
    global _linked_fn_vendor_cordis_src_reflect_ts_t2p_constru_359b235b24, unit_c5fed1039dd5
    if not _linked_fn_vendor_cordis_src_reflect_ts_t2p_constru_359b235b24:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_vendor_cordis_src_reflect_ts_t2p_constru_359b235b24 = True
    with state._heap.frame(state, (local_t2p_l1066_a9cef2f0ee_0, local_t2p_l1067_c3e4b71e2a_1, local_t2p_l1068_9c6f4a6a20_2, local_t2p_l1069_35e641afb9_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l1066_a9cef2f0ee_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l1067_c3e4b71e2a_1.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l1068_9c6f4a6a20_2.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(0.0)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_10, value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l1069_35e641afb9_3.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = fn_vendor_cordis_src_reflect_ts_t2p_ctor_84_6079f6635e(state, value_6, value_8, value_13, value_15)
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
