# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_react._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_react import _values as _storage
_linked_fn____npm_cache_packages_40d85676dee7ae0556_ca2c7f2fee = False
def fn____npm_cache_packages_40d85676dee7ae0556_ca2c7f2fee(state, local_t2p_l69265_f7b4440ec8_0, local_t2p_l69266_4385cdbe3d_1, local_t2p_l69267_ba9efcb607_2, local_t2p_l69268_aafa78d96b_3):
    "Generated function: fn____npm_cache_packages_40d85676dee7ae0556_ca2c7f2fee"
    global _linked_fn____npm_cache_packages_40d85676dee7ae0556_ca2c7f2fee, unit_090780a643c1
    if not _linked_fn____npm_cache_packages_40d85676dee7ae0556_ca2c7f2fee:
        from pcc_npm_react.units.cjs.react_production_daf320c6f0.functions import part_3 as unit_090780a643c1
        _linked_fn____npm_cache_packages_40d85676dee7ae0556_ca2c7f2fee = True
    with state._heap.frame(state, (local_t2p_l69265_f7b4440ec8_0, local_t2p_l69266_4385cdbe3d_1, local_t2p_l69267_ba9efcb607_2, local_t2p_l69268_aafa78d96b_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l69268_aafa78d96b_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l69265_f7b4440ec8_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _storage._copy_722c8d56560652(value_7, False)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l69266_4385cdbe3d_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _storage._copy_722c8d56560652(value_10, False)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l69267_ba9efcb607_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _storage._copy_722c8d56560652(value_13, False)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_090780a643c1.fn____npm_cache_packages_40d85676dee7ae0556_4964a6fd1a(state, value_6, value_9, value_12, value_15)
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

_linked_fn____npm_cache_packages_40d85676dee7ae0556_c45f807b28 = False
def fn____npm_cache_packages_40d85676dee7ae0556_c45f807b28(state, local_t2p_l69382_0a268130a5_0, local_t2p_l69383_b7df12e9b5_1, local_t2p_l69384_505fafae28_2, local_t2p_l69385_8b761be8f1_3, local_t2p_l69386_a4d9702874_4, local_t2p_l69387_2dac711666_5, local_t2p_l69388_6f020571f0_6):
    "Generated function: fn____npm_cache_packages_40d85676dee7ae0556_c45f807b28"
    global _linked_fn____npm_cache_packages_40d85676dee7ae0556_c45f807b28, unit_51fda80c043a, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_40d85676dee7ae0556_c45f807b28:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_40d85676dee7ae0556_c45f807b28 = True
    with state._heap.frame(state, (local_t2p_l69382_0a268130a5_0, local_t2p_l69383_b7df12e9b5_1, local_t2p_l69384_505fafae28_2, local_t2p_l69385_8b761be8f1_3, local_t2p_l69386_a4d9702874_4, local_t2p_l69387_2dac711666_5, local_t2p_l69388_6f020571f0_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = _Cell("element")
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(True)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_8, value_9)
                _stmt_stack[-1].append(value_10)
                local_t2p_l69389_368c554086_10 = _roots.bind(_Cell(value_10))
            except (_Return, _Thrown) as _stmt_error:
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
                value_12 = local_t2p_l69389_368c554086_10.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_13, value_15)
            except (_Return, _Thrown) as _stmt_error:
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
                value_17 = _Cell("index")
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(True)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                local_t2p_l69390_1e9767e3f7_19 = value_19
                _roots.scopes[-1].append(local_t2p_l69390_1e9767e3f7_19)
            except (_Return, _Thrown) as _stmt_error:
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
                value_21 = local_t2p_l69390_1e9767e3f7_19
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_22, value_24)
            except (_Return, _Thrown) as _stmt_error:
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
                value_26 = local_t2p_l69389_368c554086_10.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = local_t2p_l69387_2dac711666_5.get()
                _stmt_stack[-1].append(value_28)
                value_29 = _storage._copy_722c8d56560652(value_28, False)
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_27, value_30)
            except (_Return, _Thrown) as _stmt_error:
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
                value_32 = local_t2p_l69390_1e9767e3f7_19
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = local_t2p_l69388_6f020571f0_6.get()
                _stmt_stack[-1].append(value_34)
                value_35 = _storage._copy_722c8d56560652(value_34, False)
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_33, value_36)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_38 = "object"
                        value_39 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_38,))
                        _stmt_stack[-1].append(value_39)
                        value_40 = _Cell(value_39)
                        _stmt_stack[-1].append(value_40)
                        value_41 = local_t2p_l69389_368c554086_10.get()
                        _stmt_stack[-1].append(value_41)
                        value_42 = _Cell(value_41)
                        _stmt_stack[-1].append(value_42)
                        value_43 = _Cell("element")
                        _stmt_stack[-1].append(value_43)
                        value_44 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_42, value_43)
                        _stmt_stack[-1].append(value_44)
                        value_45 = _Cell(value_44)
                        _stmt_stack[-1].append(value_45)
                        value_46 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTypeof_133334____fcc7812e26(state, value_45)
                        value_47 = value_46
                        value_48 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_47,))
                        _stmt_stack[-1].append(value_48)
                        value_49 = _Cell(value_48)
                        _stmt_stack[-1].append(value_49)
                        value_50 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_40, value_49)
                        value_51 = value_50
                        value_52 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_51,))
                        _stmt_stack[-1].append(value_52)
                        local_t2p_l69391_9e5a51c3fc_52 = _roots.bind(_Cell(value_52))
                    except (_Return, _Thrown) as _stmt_error:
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
                                value_54 = True
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            if not value_54:
                                break
                            try:
                                _stmt_stack.append([])
                                try:
                                    value_55 = local_t2p_l69391_9e5a51c3fc_52.get()
                                    _stmt_stack[-1].append(value_55)
                                    value_56 = _storage._copy_722c8d56560652(value_55, False)
                                    _stmt_stack[-1].append(value_56)
                                    value_57 = _Cell(value_56)
                                    _stmt_stack[-1].append(value_57)
                                    value_58 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_57)
                                    if value_58:
                                        def value_59():
                                            with _roots.heap.statement_context:
                                                value_60 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                                                _stmt_stack[-1].append(value_60)
                                                value_61 = _Cell(value_60)
                                                _stmt_stack[-1].append(value_61)
                                                value_62 = local_t2p_l69389_368c554086_10.get()
                                                _stmt_stack[-1].append(value_62)
                                                value_63 = _Cell(value_62)
                                                _stmt_stack[-1].append(value_63)
                                                value_64 = _Cell("element")
                                                _stmt_stack[-1].append(value_64)
                                                value_65 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_63, value_64)
                                                _stmt_stack[-1].append(value_65)
                                                value_66 = _Cell(value_65)
                                                _stmt_stack[-1].append(value_66)
                                                value_67 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_61, value_66)
                                                value_68 = not (value_67)
                                                value_69 = value_68
                                                value_70 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_69,))
                                                _stmt_stack[-1].append(value_70)
                                                local_t2p_l69391_9e5a51c3fc_52.value = _storage._store_722c8d56560652(local_t2p_l69391_9e5a51c3fc_52.value, value_70)
                                        value_59()
                                    else:
                                        def value_71():
                                            with _roots.heap.statement_context:
                                                raise _Break()
                                        value_71()
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_72 = local_t2p_l69391_9e5a51c3fc_52.get()
                                    _stmt_stack[-1].append(value_72)
                                    value_73 = _storage._copy_722c8d56560652(value_72, False)
                                    _stmt_stack[-1].append(value_73)
                                    value_74 = _Cell(value_73)
                                    _stmt_stack[-1].append(value_74)
                                    value_75 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_74)
                                    if value_75:
                                        def value_76():
                                            with _roots.heap.statement_context:
                                                value_77 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                                                _stmt_stack[-1].append(value_77)
                                                value_78 = _Cell(value_77)
                                                _stmt_stack[-1].append(value_78)
                                                value_79 = local_t2p_l69389_368c554086_10.get()
                                                _stmt_stack[-1].append(value_79)
                                                value_80 = _Cell(value_79)
                                                _stmt_stack[-1].append(value_80)
                                                value_81 = _Cell("element")
                                                _stmt_stack[-1].append(value_81)
                                                value_82 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_80, value_81)
                                                _stmt_stack[-1].append(value_82)
                                                value_83 = _Cell(value_82)
                                                _stmt_stack[-1].append(value_83)
                                                value_84 = _Cell("key")
                                                _stmt_stack[-1].append(value_84)
                                                value_85 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_83, value_84)
                                                _stmt_stack[-1].append(value_85)
                                                value_86 = _Cell(value_85)
                                                _stmt_stack[-1].append(value_86)
                                                value_87 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsLooseEqual_118140____381cfa57de(state, value_78, value_86)
                                                value_88 = not (value_87)
                                                value_89 = value_88
                                                value_90 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_89,))
                                                _stmt_stack[-1].append(value_90)
                                                local_t2p_l69391_9e5a51c3fc_52.value = _storage._store_722c8d56560652(local_t2p_l69391_9e5a51c3fc_52.value, value_90)
                                        value_76()
                                    else:
                                        def value_91():
                                            with _roots.heap.statement_context:
                                                raise _Break()
                                        value_91()
                                except (_Return, _Thrown) as _stmt_error:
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
                    value_92 = local_t2p_l69391_9e5a51c3fc_52.get()
                    _stmt_stack[-1].append(value_92)
                    value_93 = _storage._copy_722c8d56560652(value_92, False)
                    _stmt_stack[-1].append(value_93)
                    value_94 = value_93
                value_95 = _Cell(value_94)
                _stmt_stack[-1].append(value_95)
                value_96 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_95)
                if value_96:
                    value_98 = local_t2p_l69382_0a268130a5_0.get()
                    _stmt_stack[-1].append(value_98)
                    value_99 = _Cell(value_98)
                    _stmt_stack[-1].append(value_99)
                    value_100 = _Cell("escape")
                    _stmt_stack[-1].append(value_100)
                    value_101 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_99, value_100)
                    _stmt_stack[-1].append(value_101)
                    value_102 = _Cell(value_101)
                    _stmt_stack[-1].append(value_102)
                    value_103 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                    _stmt_stack[-1].append(value_103)
                    value_104 = _Cell(value_103)
                    _stmt_stack[-1].append(value_104)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_105 = ""
                            value_106 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_105,))
                            _stmt_stack[-1].append(value_106)
                            value_107 = _Cell(value_106)
                            _stmt_stack[-1].append(value_107)
                            value_108 = local_t2p_l69389_368c554086_10.get()
                            _stmt_stack[-1].append(value_108)
                            value_109 = _Cell(value_108)
                            _stmt_stack[-1].append(value_109)
                            value_110 = _Cell("element")
                            _stmt_stack[-1].append(value_110)
                            value_111 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_109, value_110)
                            _stmt_stack[-1].append(value_111)
                            value_112 = _Cell(value_111)
                            _stmt_stack[-1].append(value_112)
                            value_113 = _Cell("key")
                            _stmt_stack[-1].append(value_113)
                            value_114 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_112, value_113)
                            _stmt_stack[-1].append(value_114)
                            value_115 = _Cell(value_114)
                            _stmt_stack[-1].append(value_115)
                            value_116 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_107, value_115)
                            _stmt_stack[-1].append(value_116)
                            value_117 = _Cell(value_116)
                            _stmt_stack[-1].append(value_117)
                            value_118 = _roots.keep(_Vector([value_117], 1))
                            local_t2p_l69392_d3a28979b8_118 = _roots.bind(_Cell(value_118))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_120 = _roots.keep(local_t2p_l69392_d3a28979b8_118)
                        value_121 = value_120
                    value_122 = _Cell(value_121)
                    _stmt_stack[-1].append(value_122)
                    value_123 = _Cell("escape")
                    _stmt_stack[-1].append(value_123)
                    value_124 = _Cell(True)
                    _stmt_stack[-1].append(value_124)
                    value_125 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_102, value_104, value_122, value_123, value_124)
                    _stmt_stack[-1].append(value_125)
                    value_97 = value_125
                else:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_126 = local_t2p_l69390_1e9767e3f7_19
                            value_127 = _Cell(value_126)
                            _stmt_stack[-1].append(value_127)
                            value_128 = _Cell("index")
                            _stmt_stack[-1].append(value_128)
                            value_129 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_127, value_128)
                            _stmt_stack[-1].append(value_129)
                            local_t2p_l69393_a2eefdc329_129 = value_129
                            _roots.scopes[-1].append(local_t2p_l69393_a2eefdc329_129)
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_131 = local_t2p_l69393_a2eefdc329_129
                            value_132 = _storage._copy_722c8d56560652(value_131, False)
                            _stmt_stack[-1].append(value_132)
                            value_133 = _Cell(value_132)
                            _stmt_stack[-1].append(value_133)
                            value_134 = "toString"
                            value_135 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_134,))
                            _stmt_stack[-1].append(value_135)
                            value_136 = _Cell(value_135)
                            _stmt_stack[-1].append(value_136)
                            value_137 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_133, value_136)
                            _stmt_stack[-1].append(value_137)
                            local_t2p_l69394_5ffe951ee5_137 = value_137
                            _roots.scopes[-1].append(local_t2p_l69394_5ffe951ee5_137)
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_139 = local_t2p_l69393_a2eefdc329_129
                            value_140 = _storage._copy_722c8d56560652(value_139, False)
                            _stmt_stack[-1].append(value_140)
                            value_141 = _Cell(value_140)
                            _stmt_stack[-1].append(value_141)
                            value_142 = local_t2p_l69394_5ffe951ee5_137
                            value_143 = _storage._copy_722c8d56560652(value_142, False)
                            _stmt_stack[-1].append(value_143)
                            value_144 = _Cell(value_143)
                            _stmt_stack[-1].append(value_144)
                            value_145 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_141, value_144)
                            _stmt_stack[-1].append(value_145)
                            local_t2p_l69395_3ef5ee71db_145 = value_145
                            _roots.scopes[-1].append(local_t2p_l69395_3ef5ee71db_145)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_147 = local_t2p_l69395_3ef5ee71db_145
                        value_148 = _storage._copy_722c8d56560652(value_147, False)
                        _stmt_stack[-1].append(value_148)
                        value_149 = _Cell(value_148)
                        _stmt_stack[-1].append(value_149)
                        value_150 = local_t2p_l69393_a2eefdc329_129
                        value_151 = _storage._copy_722c8d56560652(value_150, False)
                        _stmt_stack[-1].append(value_151)
                        value_152 = _Cell(value_151)
                        _stmt_stack[-1].append(value_152)
                        value_153 = local_t2p_l69394_5ffe951ee5_137
                        value_154 = _storage._copy_722c8d56560652(value_153, False)
                        _stmt_stack[-1].append(value_154)
                        value_155 = _Cell(value_154)
                        _stmt_stack[-1].append(value_155)
                        with _roots.heap.scope_context:
                            try:
                                value_156 = 36.0
                                value_157 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_156,))
                                value_158 = _Cell(value_157)
                                value_159 = _Vector([value_158], 1)
                                local_t2p_l69396_110492ef7f_159 = _roots.bind(_Cell(value_159))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_161 = _roots.keep(local_t2p_l69396_110492ef7f_159)
                            value_162 = value_161
                        value_163 = _Cell(value_162)
                        _stmt_stack[-1].append(value_163)
                        value_164 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_149, value_152, value_155, value_163)
                        _stmt_stack[-1].append(value_164)
                        value_165 = value_164
                    value_97 = value_165
                _roots.operands[0].append(value_97)
                return value_97
            except (_Return, _Thrown) as _stmt_error:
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
                value_166 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_166)
                return value_166
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_40d85676dee7ae0556_7eba988593 = False
def fn____npm_cache_packages_40d85676dee7ae0556_7eba988593(state, local_t2p_l69479_86b09f3829_0, local_t2p_l69480_436cc5625d_1, local_t2p_l69481_65a28695bd_2, local_t2p_l69482_ef744849cb_3, local_t2p_l69483_eef833e770_4, local_t2p_l69484_717bfe2865_5, local_t2p_l69485_ca8d2e190b_6, local_t2p_l69486_cf6df47d57_7, local_t2p_l69487_fbf5635a13_8, local_t2p_l69488_77e2039952_9, local_t2p_l69489_6b67f7f676_10, local_t2p_l69490_a18e4cf969_11, local_t2p_l69491_eb9994d784_12, local_t2p_l69492_ffc5b30fc4_13, local_t2p_l69493_4eb83d2d2a_14, local_t2p_l69494_c5e085bcf1_15, local_t2p_l69495_cbd48c0e6b_16, local_t2p_l69496_048a12b9d5_17, local_t2p_l69497_6ee5120bae_18, local_t2p_l69498_28f203941c_19):
    "Generated function: fn____npm_cache_packages_40d85676dee7ae0556_7eba988593"
    global _linked_fn____npm_cache_packages_40d85676dee7ae0556_7eba988593, unit_0560d0e00a89, unit_3d0c4d3b503e, unit_4b9ea847849a, unit_51fda80c043a, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f27a6b9cd6f7, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_40d85676dee7ae0556_7eba988593:
        from pcc_npm_react.units.cjs.react_production_daf320c6f0 import types as unit_0560d0e00a89
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_npm_react.units.cjs.react_production_daf320c6f0.functions import part_4 as unit_4b9ea847849a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_40d85676dee7ae0556_7eba988593 = True
    with state._heap.frame(state, (local_t2p_l69479_86b09f3829_0, local_t2p_l69480_436cc5625d_1, local_t2p_l69481_65a28695bd_2, local_t2p_l69482_ef744849cb_3, local_t2p_l69483_eef833e770_4, local_t2p_l69484_717bfe2865_5, local_t2p_l69485_ca8d2e190b_6, local_t2p_l69486_cf6df47d57_7, local_t2p_l69487_fbf5635a13_8, local_t2p_l69488_77e2039952_9, local_t2p_l69489_6b67f7f676_10, local_t2p_l69490_a18e4cf969_11, local_t2p_l69491_eb9994d784_12, local_t2p_l69492_ffc5b30fc4_13, local_t2p_l69493_4eb83d2d2a_14, local_t2p_l69494_c5e085bcf1_15, local_t2p_l69495_cbd48c0e6b_16, local_t2p_l69496_048a12b9d5_17, local_t2p_l69497_6ee5120bae_18, local_t2p_l69498_28f203941c_19,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_21 = _Cell("children")
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(True)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_21, value_22)
                _stmt_stack[-1].append(value_23)
                local_t2p_l69499_1483ff2d70_23 = _roots.bind(_Cell(value_23))
            except (_Return, _Thrown) as _stmt_error:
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
                value_25 = local_t2p_l69499_1483ff2d70_23.get()
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_26, value_28)
            except (_Return, _Thrown) as _stmt_error:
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
                value_30 = _Cell("array")
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(True)
                _stmt_stack[-1].append(value_31)
                value_32 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_30, value_31)
                _stmt_stack[-1].append(value_32)
                local_t2p_l69500_dc59c6c278_32 = _roots.bind(_Cell(value_32))
            except (_Return, _Thrown) as _stmt_error:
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
                value_34 = local_t2p_l69500_dc59c6c278_32.get()
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell(value_36)
                _stmt_stack[-1].append(value_37)
                value_38 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_35, value_37)
            except (_Return, _Thrown) as _stmt_error:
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
                value_39 = _Cell("escapedPrefix")
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(True)
                _stmt_stack[-1].append(value_40)
                value_41 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_39, value_40)
                _stmt_stack[-1].append(value_41)
                local_t2p_l69501_28ac121d6a_41 = _roots.bind(_Cell(value_41))
            except (_Return, _Thrown) as _stmt_error:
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
                value_43 = local_t2p_l69501_28ac121d6a_41.get()
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_44, value_46)
            except (_Return, _Thrown) as _stmt_error:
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
                value_48 = _Cell("nameSoFar")
                _stmt_stack[-1].append(value_48)
                value_49 = _Cell(True)
                _stmt_stack[-1].append(value_49)
                value_50 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_48, value_49)
                _stmt_stack[-1].append(value_50)
                local_t2p_l69502_8958c2bb2d_50 = _roots.bind(_Cell(value_50))
            except (_Return, _Thrown) as _stmt_error:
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
                value_52 = local_t2p_l69502_8958c2bb2d_50.get()
                _stmt_stack[-1].append(value_52)
                value_53 = _Cell(value_52)
                _stmt_stack[-1].append(value_53)
                value_54 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_54)
                value_55 = _Cell(value_54)
                _stmt_stack[-1].append(value_55)
                value_56 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_53, value_55)
            except (_Return, _Thrown) as _stmt_error:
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
                value_57 = _Cell("callback")
                _stmt_stack[-1].append(value_57)
                value_58 = _Cell(True)
                _stmt_stack[-1].append(value_58)
                value_59 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_57, value_58)
                _stmt_stack[-1].append(value_59)
                local_t2p_l69503_5a4e6a5a55_59 = _roots.bind(_Cell(value_59))
            except (_Return, _Thrown) as _stmt_error:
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
                value_61 = local_t2p_l69503_5a4e6a5a55_59.get()
                _stmt_stack[-1].append(value_61)
                value_62 = _Cell(value_61)
                _stmt_stack[-1].append(value_62)
                value_63 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_63)
                value_64 = _Cell(value_63)
                _stmt_stack[-1].append(value_64)
                value_65 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_62, value_64)
            except (_Return, _Thrown) as _stmt_error:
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
                value_66 = _Cell("type")
                _stmt_stack[-1].append(value_66)
                value_67 = _Cell(True)
                _stmt_stack[-1].append(value_67)
                value_68 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_66, value_67)
                _stmt_stack[-1].append(value_68)
                local_t2p_l69504_475e36d13f_68 = _roots.bind(_Cell(value_68))
            except (_Return, _Thrown) as _stmt_error:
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
                value_70 = local_t2p_l69504_475e36d13f_68.get()
                _stmt_stack[-1].append(value_70)
                value_71 = _Cell(value_70)
                _stmt_stack[-1].append(value_71)
                value_72 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_72)
                value_73 = _Cell(value_72)
                _stmt_stack[-1].append(value_73)
                value_74 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_71, value_73)
            except (_Return, _Thrown) as _stmt_error:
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
                value_75 = _Cell("invokeCallback")
                _stmt_stack[-1].append(value_75)
                value_76 = _Cell(True)
                _stmt_stack[-1].append(value_76)
                value_77 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_75, value_76)
                _stmt_stack[-1].append(value_77)
                local_t2p_l69505_fc226e4be4_77 = _roots.bind(_Cell(value_77))
            except (_Return, _Thrown) as _stmt_error:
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
                value_79 = local_t2p_l69505_fc226e4be4_77.get()
                _stmt_stack[-1].append(value_79)
                value_80 = _Cell(value_79)
                _stmt_stack[-1].append(value_80)
                value_81 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_81)
                value_82 = _Cell(value_81)
                _stmt_stack[-1].append(value_82)
                value_83 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_80, value_82)
            except (_Return, _Thrown) as _stmt_error:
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
                value_84 = _Cell("nextNamePrefix")
                _stmt_stack[-1].append(value_84)
                value_85 = _Cell(True)
                _stmt_stack[-1].append(value_85)
                value_86 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_84, value_85)
                _stmt_stack[-1].append(value_86)
                local_t2p_l69506_c30c5775fa_86 = _roots.bind(_Cell(value_86))
            except (_Return, _Thrown) as _stmt_error:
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
                value_88 = local_t2p_l69506_c30c5775fa_86.get()
                _stmt_stack[-1].append(value_88)
                value_89 = _Cell(value_88)
                _stmt_stack[-1].append(value_89)
                value_90 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_90)
                value_91 = _Cell(value_90)
                _stmt_stack[-1].append(value_91)
                value_92 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_89, value_91)
            except (_Return, _Thrown) as _stmt_error:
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
                value_93 = _Cell("i")
                _stmt_stack[-1].append(value_93)
                value_94 = _Cell(True)
                _stmt_stack[-1].append(value_94)
                value_95 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_93, value_94)
                _stmt_stack[-1].append(value_95)
                local_t2p_l69507_ffdc2e4180_95 = _roots.bind(_Cell(value_95))
            except (_Return, _Thrown) as _stmt_error:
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
                value_97 = local_t2p_l69507_ffdc2e4180_95.get()
                _stmt_stack[-1].append(value_97)
                value_98 = _Cell(value_97)
                _stmt_stack[-1].append(value_98)
                value_99 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_99)
                value_100 = _Cell(value_99)
                _stmt_stack[-1].append(value_100)
                value_101 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_98, value_100)
            except (_Return, _Thrown) as _stmt_error:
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
                value_102 = local_t2p_l69499_1483ff2d70_23.get()
                _stmt_stack[-1].append(value_102)
                value_103 = _Cell(value_102)
                _stmt_stack[-1].append(value_103)
                value_104 = local_t2p_l69494_c5e085bcf1_15.get()
                _stmt_stack[-1].append(value_104)
                value_105 = _storage._copy_722c8d56560652(value_104, False)
                _stmt_stack[-1].append(value_105)
                value_106 = _Cell(value_105)
                _stmt_stack[-1].append(value_106)
                value_107 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_103, value_106)
            except (_Return, _Thrown) as _stmt_error:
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
                value_108 = local_t2p_l69500_dc59c6c278_32.get()
                _stmt_stack[-1].append(value_108)
                value_109 = _Cell(value_108)
                _stmt_stack[-1].append(value_109)
                value_110 = local_t2p_l69495_cbd48c0e6b_16.get()
                _stmt_stack[-1].append(value_110)
                value_111 = _storage._copy_722c8d56560652(value_110, False)
                _stmt_stack[-1].append(value_111)
                value_112 = _Cell(value_111)
                _stmt_stack[-1].append(value_112)
                value_113 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_109, value_112)
            except (_Return, _Thrown) as _stmt_error:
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
                value_114 = local_t2p_l69501_28ac121d6a_41.get()
                _stmt_stack[-1].append(value_114)
                value_115 = _Cell(value_114)
                _stmt_stack[-1].append(value_115)
                value_116 = local_t2p_l69496_048a12b9d5_17.get()
                _stmt_stack[-1].append(value_116)
                value_117 = _storage._copy_722c8d56560652(value_116, False)
                _stmt_stack[-1].append(value_117)
                value_118 = _Cell(value_117)
                _stmt_stack[-1].append(value_118)
                value_119 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_115, value_118)
            except (_Return, _Thrown) as _stmt_error:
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
                value_120 = local_t2p_l69502_8958c2bb2d_50.get()
                _stmt_stack[-1].append(value_120)
                value_121 = _Cell(value_120)
                _stmt_stack[-1].append(value_121)
                value_122 = local_t2p_l69497_6ee5120bae_18.get()
                _stmt_stack[-1].append(value_122)
                value_123 = _storage._copy_722c8d56560652(value_122, False)
                _stmt_stack[-1].append(value_123)
                value_124 = _Cell(value_123)
                _stmt_stack[-1].append(value_124)
                value_125 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_121, value_124)
            except (_Return, _Thrown) as _stmt_error:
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
                value_126 = local_t2p_l69503_5a4e6a5a55_59.get()
                _stmt_stack[-1].append(value_126)
                value_127 = _Cell(value_126)
                _stmt_stack[-1].append(value_127)
                value_128 = local_t2p_l69498_28f203941c_19.get()
                _stmt_stack[-1].append(value_128)
                value_129 = _storage._copy_722c8d56560652(value_128, False)
                _stmt_stack[-1].append(value_129)
                value_130 = _Cell(value_129)
                _stmt_stack[-1].append(value_130)
                value_131 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_127, value_130)
            except (_Return, _Thrown) as _stmt_error:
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
                value_132 = local_t2p_l69504_475e36d13f_68.get()
                _stmt_stack[-1].append(value_132)
                value_133 = _Cell(value_132)
                _stmt_stack[-1].append(value_133)
                value_134 = local_t2p_l69499_1483ff2d70_23.get()
                _stmt_stack[-1].append(value_134)
                value_135 = _Cell(value_134)
                _stmt_stack[-1].append(value_135)
                value_136 = _Cell("children")
                _stmt_stack[-1].append(value_136)
                value_137 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_135, value_136)
                _stmt_stack[-1].append(value_137)
                value_138 = _Cell(value_137)
                _stmt_stack[-1].append(value_138)
                value_139 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTypeof_133334____fcc7812e26(state, value_138)
                value_140 = value_139
                value_141 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_140,))
                _stmt_stack[-1].append(value_141)
                value_142 = _Cell(value_141)
                _stmt_stack[-1].append(value_142)
                value_143 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_133, value_142)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_144 = "undefined"
                        value_145 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_144,))
                        _stmt_stack[-1].append(value_145)
                        value_146 = _Cell(value_145)
                        _stmt_stack[-1].append(value_146)
                        value_147 = local_t2p_l69504_475e36d13f_68.get()
                        _stmt_stack[-1].append(value_147)
                        value_148 = _Cell(value_147)
                        _stmt_stack[-1].append(value_148)
                        value_149 = _Cell("type")
                        _stmt_stack[-1].append(value_149)
                        value_150 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_148, value_149)
                        _stmt_stack[-1].append(value_150)
                        value_151 = _Cell(value_150)
                        _stmt_stack[-1].append(value_151)
                        value_152 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_146, value_151)
                        value_153 = value_152
                        value_154 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_153,))
                        _stmt_stack[-1].append(value_154)
                        local_t2p_l69508_ffe2a74dbf_154 = value_154
                        _roots.scopes[-1].append(local_t2p_l69508_ffe2a74dbf_154)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_156 = local_t2p_l69508_ffe2a74dbf_154
                    value_157 = _storage._copy_722c8d56560652(value_156, False)
                    _stmt_stack[-1].append(value_157)
                    value_158 = _Cell(value_157)
                    _stmt_stack[-1].append(value_158)
                    value_159 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_158)
                    if value_159:
                        value_161 = local_t2p_l69508_ffe2a74dbf_154
                        value_162 = _storage._copy_722c8d56560652(value_161, False)
                        _stmt_stack[-1].append(value_162)
                        value_160 = value_162
                    else:
                        value_163 = "boolean"
                        value_164 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_163,))
                        _stmt_stack[-1].append(value_164)
                        value_165 = _Cell(value_164)
                        _stmt_stack[-1].append(value_165)
                        value_166 = local_t2p_l69504_475e36d13f_68.get()
                        _stmt_stack[-1].append(value_166)
                        value_167 = _Cell(value_166)
                        _stmt_stack[-1].append(value_167)
                        value_168 = _Cell("type")
                        _stmt_stack[-1].append(value_168)
                        value_169 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_167, value_168)
                        _stmt_stack[-1].append(value_169)
                        value_170 = _Cell(value_169)
                        _stmt_stack[-1].append(value_170)
                        value_171 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_165, value_170)
                        value_172 = value_171
                        value_173 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_172,))
                        _stmt_stack[-1].append(value_173)
                        value_160 = value_173
                    value_174 = _roots.keep(value_160)
                value_175 = _Cell(value_174)
                _stmt_stack[-1].append(value_175)
                value_176 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_175)
                if value_176:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            with _roots.heap.scope_context:
                                try:
                                    value_177 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                                    local_t2p_l69509_466e114ebd_177 = value_177
                                    _roots.scopes[-1].append(local_t2p_l69509_466e114ebd_177)
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_179 = local_t2p_l69499_1483ff2d70_23.get()
                                    _stmt_stack[-1].append(value_179)
                                    value_180 = _Cell(value_179)
                                    _stmt_stack[-1].append(value_180)
                                    value_181 = local_t2p_l69509_466e114ebd_177
                                    value_182 = _storage._copy_722c8d56560652(value_181, False)
                                    _stmt_stack[-1].append(value_182)
                                    value_183 = _Cell(value_182)
                                    _stmt_stack[-1].append(value_183)
                                    value_184 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_180, value_183)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_185 = local_t2p_l69509_466e114ebd_177
                                value_186 = _storage._copy_722c8d56560652(value_185, False)
                                _stmt_stack[-1].append(value_186)
                                value_187 = value_186
                            value_188 = _roots.keep(value_187)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_189 = local_t2p_l69505_fc226e4be4_77.get()
                _stmt_stack[-1].append(value_189)
                value_190 = _Cell(value_189)
                _stmt_stack[-1].append(value_190)
                value_191 = 1.0
                value_192 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_191,))
                _stmt_stack[-1].append(value_192)
                value_193 = _Cell(value_192)
                _stmt_stack[-1].append(value_193)
                value_194 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_193)
                value_195 = not (value_194)
                value_196 = value_195
                value_197 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_196,))
                _stmt_stack[-1].append(value_197)
                value_198 = _Cell(value_197)
                _stmt_stack[-1].append(value_198)
                value_199 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_190, value_198)
            except (_Return, _Thrown) as _stmt_error:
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
                value_200 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                _stmt_stack[-1].append(value_200)
                value_201 = _Cell(value_200)
                _stmt_stack[-1].append(value_201)
                value_202 = local_t2p_l69499_1483ff2d70_23.get()
                _stmt_stack[-1].append(value_202)
                value_203 = _Cell(value_202)
                _stmt_stack[-1].append(value_203)
                value_204 = _Cell("children")
                _stmt_stack[-1].append(value_204)
                value_205 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_203, value_204)
                _stmt_stack[-1].append(value_205)
                value_206 = _Cell(value_205)
                _stmt_stack[-1].append(value_206)
                value_207 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_201, value_206)
                value_208 = value_207
                value_209 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_208,))
                _stmt_stack[-1].append(value_209)
                value_210 = _Cell(value_209)
                _stmt_stack[-1].append(value_210)
                value_211 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_210)
                if value_211:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_212 = 0.0
                                    value_213 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_212,))
                                    _stmt_stack[-1].append(value_213)
                                    value_214 = _Cell(value_213)
                                    _stmt_stack[-1].append(value_214)
                                    value_215 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_214)
                                    value_216 = not (value_215)
                                    value_217 = value_216
                                    value_218 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_217,))
                                    _stmt_stack[-1].append(value_218)
                                    local_t2p_l69510_2a36286248_218 = value_218
                                    _roots.scopes[-1].append(local_t2p_l69510_2a36286248_218)
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_220 = local_t2p_l69505_fc226e4be4_77.get()
                                    _stmt_stack[-1].append(value_220)
                                    value_221 = _Cell(value_220)
                                    _stmt_stack[-1].append(value_221)
                                    value_222 = local_t2p_l69510_2a36286248_218
                                    value_223 = _storage._copy_722c8d56560652(value_222, False)
                                    _stmt_stack[-1].append(value_223)
                                    value_224 = _Cell(value_223)
                                    _stmt_stack[-1].append(value_224)
                                    value_225 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_221, value_224)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_226 = local_t2p_l69510_2a36286248_218
                                value_227 = _storage._copy_722c8d56560652(value_226, False)
                                _stmt_stack[-1].append(value_227)
                                value_228 = value_227
                            value_229 = _roots.keep(value_228)
                    except (_Return, _Thrown) as _stmt_error:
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
                    with _roots.heap.statement_context:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_230 = local_t2p_l69504_475e36d13f_68.get()
                                _stmt_stack[-1].append(value_230)
                                value_231 = _Cell(value_230)
                                _stmt_stack[-1].append(value_231)
                                value_232 = _Cell("type")
                                _stmt_stack[-1].append(value_232)
                                value_233 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_231, value_232)
                                _stmt_stack[-1].append(value_233)
                                local_t2p_l69511_750108bb14_233 = _roots.bind(_Cell(value_233))
                            except (_Return, _Thrown) as _stmt_error:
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
                                local_t2p_l69512_c23d6389f9_234 = 4
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.statement_context:
                                value_236 = None
                                try:
                                    try:
                                        def value_238():
                                            nonlocal local_t2p_l69512_c23d6389f9_234
                                            with _roots.heap.statement_context:
                                                value_239 = local_t2p_l69512_c23d6389f9_234
                                                value_240 = value_239 == 4
                                                value_241 = value_240
                                                if value_240:
                                                    value_242 = local_t2p_l69511_750108bb14_233.get()
                                                    _stmt_stack[-1].append(value_242)
                                                    value_243 = _storage._copy_722c8d56560652(value_242, False)
                                                    _stmt_stack[-1].append(value_243)
                                                    value_244 = "bigint"
                                                    value_245 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_244,))
                                                    _stmt_stack[-1].append(value_245)
                                                    value_246 = _storage._equal_722c8d56560652(value_243, value_245)
                                                    value_241 = value_246
                                                if value_241:
                                                    try:
                                                        local_t2p_l69512_c23d6389f9_234 = 0
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                else:
                                                    pass
                                            with _roots.heap.statement_context:
                                                value_247 = local_t2p_l69512_c23d6389f9_234
                                                value_248 = value_247 == 4
                                                value_249 = value_248
                                                if value_248:
                                                    value_250 = local_t2p_l69511_750108bb14_233.get()
                                                    _stmt_stack[-1].append(value_250)
                                                    value_251 = _storage._copy_722c8d56560652(value_250, False)
                                                    _stmt_stack[-1].append(value_251)
                                                    value_252 = "string"
                                                    value_253 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_252,))
                                                    _stmt_stack[-1].append(value_253)
                                                    value_254 = _storage._equal_722c8d56560652(value_251, value_253)
                                                    value_249 = value_254
                                                if value_249:
                                                    try:
                                                        local_t2p_l69512_c23d6389f9_234 = 1
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                else:
                                                    pass
                                            with _roots.heap.statement_context:
                                                value_255 = local_t2p_l69512_c23d6389f9_234
                                                value_256 = value_255 == 4
                                                value_257 = value_256
                                                if value_256:
                                                    value_258 = local_t2p_l69511_750108bb14_233.get()
                                                    _stmt_stack[-1].append(value_258)
                                                    value_259 = _storage._copy_722c8d56560652(value_258, False)
                                                    _stmt_stack[-1].append(value_259)
                                                    value_260 = "number"
                                                    value_261 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_260,))
                                                    _stmt_stack[-1].append(value_261)
                                                    value_262 = _storage._equal_722c8d56560652(value_259, value_261)
                                                    value_257 = value_262
                                                if value_257:
                                                    try:
                                                        local_t2p_l69512_c23d6389f9_234 = 2
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                else:
                                                    pass
                                            with _roots.heap.statement_context:
                                                value_263 = local_t2p_l69512_c23d6389f9_234
                                                value_264 = value_263 == 4
                                                value_265 = value_264
                                                if value_264:
                                                    value_266 = local_t2p_l69511_750108bb14_233.get()
                                                    _stmt_stack[-1].append(value_266)
                                                    value_267 = _storage._copy_722c8d56560652(value_266, False)
                                                    _stmt_stack[-1].append(value_267)
                                                    value_268 = "object"
                                                    value_269 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_268,))
                                                    _stmt_stack[-1].append(value_269)
                                                    value_270 = _storage._equal_722c8d56560652(value_267, value_269)
                                                    value_265 = value_270
                                                if value_265:
                                                    try:
                                                        local_t2p_l69512_c23d6389f9_234 = 3
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                else:
                                                    pass
                                            _stmt_stack.append([])
                                            try:
                                                value_271 = local_t2p_l69512_c23d6389f9_234
                                                value_272 = value_271 <= 0
                                                if value_272:
                                                    pass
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
                                                value_273 = local_t2p_l69512_c23d6389f9_234
                                                value_274 = value_273 <= 1
                                                if value_274:
                                                    pass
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
                                                value_275 = local_t2p_l69512_c23d6389f9_234
                                                value_276 = value_275 <= 2
                                                if value_276:
                                                    with _roots.heap.statement_context:
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.statement_context:
                                                                    value_277 = 0.0
                                                                    value_278 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_277,))
                                                                    _stmt_stack[-1].append(value_278)
                                                                    value_279 = _Cell(value_278)
                                                                    _stmt_stack[-1].append(value_279)
                                                                    value_280 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_279)
                                                                    value_281 = not (value_280)
                                                                    value_282 = value_281
                                                                    value_283 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_282,))
                                                                    _stmt_stack[-1].append(value_283)
                                                                    local_t2p_l69513_9ece9d7145_283 = value_283
                                                                    _roots.scopes[-1].append(local_t2p_l69513_9ece9d7145_283)
                                                                with _roots.heap.statement_context:
                                                                    value_285 = local_t2p_l69505_fc226e4be4_77.get()
                                                                    _stmt_stack[-1].append(value_285)
                                                                    value_286 = _Cell(value_285)
                                                                    _stmt_stack[-1].append(value_286)
                                                                    value_287 = local_t2p_l69513_9ece9d7145_283
                                                                    value_288 = _storage._copy_722c8d56560652(value_287, False)
                                                                    _stmt_stack[-1].append(value_288)
                                                                    value_289 = _Cell(value_288)
                                                                    _stmt_stack[-1].append(value_289)
                                                                    value_290 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_286, value_289)
                                                                value_291 = local_t2p_l69513_9ece9d7145_283
                                                                value_292 = _storage._copy_722c8d56560652(value_291, False)
                                                                _stmt_stack[-1].append(value_292)
                                                                value_293 = value_292
                                                            value_294 = _roots.keep(value_293)
                                                    with _roots.heap.statement_context:
                                                        value_295 = unit_0560d0e00a89.Type____npm_cache_packages_40d85676dee7ae0556_3c610cfd37._empty_0
                                                        _stmt_stack[-1].append(value_295)
                                                        raise _Thrown("_exception_42765996707731", value_295, True)
                                                else:
                                                    pass
                                            with _roots.heap.statement_context:
                                                value_296 = local_t2p_l69512_c23d6389f9_234
                                                value_297 = value_296 <= 3
                                                if value_297:
                                                    with _roots.heap.statement_context:
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_298 = local_t2p_l69499_1483ff2d70_23.get()
                                                                _stmt_stack[-1].append(value_298)
                                                                value_299 = _Cell(value_298)
                                                                _stmt_stack[-1].append(value_299)
                                                                value_300 = _Cell("children")
                                                                _stmt_stack[-1].append(value_300)
                                                                value_301 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_299, value_300)
                                                                _stmt_stack[-1].append(value_301)
                                                                value_302 = _Cell(value_301)
                                                                _stmt_stack[-1].append(value_302)
                                                                value_303 = _Cell("$$typeof")
                                                                _stmt_stack[-1].append(value_303)
                                                                value_304 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_302, value_303)
                                                                _stmt_stack[-1].append(value_304)
                                                                local_t2p_l69514_fb5d69a202_304 = value_304
                                                                _roots.scopes[-1].append(local_t2p_l69514_fb5d69a202_304)
                                                            try:
                                                                local_t2p_l69515_3abeeccb87_305 = 3
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            with _roots.heap.statement_context:
                                                                value_307 = None
                                                                try:
                                                                    try:
                                                                        with _roots.heap.statement_context:
                                                                            value_309 = local_t2p_l69515_3abeeccb87_305
                                                                            value_310 = value_309 == 3
                                                                            value_311 = value_310
                                                                            if value_310:
                                                                                value_312 = local_t2p_l69514_fb5d69a202_304
                                                                                value_313 = _storage._copy_722c8d56560652(value_312, False)
                                                                                _stmt_stack[-1].append(value_313)
                                                                                value_314 = local_t2p_l69479_86b09f3829_0.get()
                                                                                _stmt_stack[-1].append(value_314)
                                                                                value_315 = _Cell(value_314)
                                                                                _stmt_stack[-1].append(value_315)
                                                                                value_316 = _Cell("REACT_ELEMENT_TYPE")
                                                                                _stmt_stack[-1].append(value_316)
                                                                                value_317 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_315, value_316)
                                                                                _stmt_stack[-1].append(value_317)
                                                                                value_318 = _storage._equal_722c8d56560652(value_313, value_317)
                                                                                value_311 = value_318
                                                                            if value_311:
                                                                                try:
                                                                                    local_t2p_l69515_3abeeccb87_305 = 0
                                                                                finally:
                                                                                    if _stmt_heap.tables:
                                                                                        _stmt_heap.work += 1
                                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                            _stmt_heap.collect()
                                                                            else:
                                                                                pass
                                                                        with _roots.heap.statement_context:
                                                                            value_319 = local_t2p_l69515_3abeeccb87_305
                                                                            value_320 = value_319 == 3
                                                                            value_321 = value_320
                                                                            if value_320:
                                                                                value_322 = local_t2p_l69514_fb5d69a202_304
                                                                                value_323 = _storage._copy_722c8d56560652(value_322, False)
                                                                                _stmt_stack[-1].append(value_323)
                                                                                value_324 = local_t2p_l69480_436cc5625d_1.get()
                                                                                _stmt_stack[-1].append(value_324)
                                                                                value_325 = _Cell(value_324)
                                                                                _stmt_stack[-1].append(value_325)
                                                                                value_326 = _Cell("REACT_PORTAL_TYPE")
                                                                                _stmt_stack[-1].append(value_326)
                                                                                value_327 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_325, value_326)
                                                                                _stmt_stack[-1].append(value_327)
                                                                                value_328 = _storage._equal_722c8d56560652(value_323, value_327)
                                                                                value_321 = value_328
                                                                            if value_321:
                                                                                try:
                                                                                    local_t2p_l69515_3abeeccb87_305 = 1
                                                                                finally:
                                                                                    if _stmt_heap.tables:
                                                                                        _stmt_heap.work += 1
                                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                            _stmt_heap.collect()
                                                                            else:
                                                                                pass
                                                                        with _roots.heap.statement_context:
                                                                            value_329 = local_t2p_l69515_3abeeccb87_305
                                                                            value_330 = value_329 == 3
                                                                            value_331 = value_330
                                                                            if value_330:
                                                                                value_332 = local_t2p_l69514_fb5d69a202_304
                                                                                value_333 = _storage._copy_722c8d56560652(value_332, False)
                                                                                _stmt_stack[-1].append(value_333)
                                                                                value_334 = local_t2p_l69481_65a28695bd_2.get()
                                                                                _stmt_stack[-1].append(value_334)
                                                                                value_335 = _Cell(value_334)
                                                                                _stmt_stack[-1].append(value_335)
                                                                                value_336 = _Cell("REACT_LAZY_TYPE")
                                                                                _stmt_stack[-1].append(value_336)
                                                                                value_337 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_335, value_336)
                                                                                _stmt_stack[-1].append(value_337)
                                                                                value_338 = _storage._equal_722c8d56560652(value_333, value_337)
                                                                                value_331 = value_338
                                                                            if value_331:
                                                                                try:
                                                                                    local_t2p_l69515_3abeeccb87_305 = 2
                                                                                finally:
                                                                                    if _stmt_heap.tables:
                                                                                        _stmt_heap.work += 1
                                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                            _stmt_heap.collect()
                                                                            else:
                                                                                pass
                                                                        with _roots.heap.statement_context:
                                                                            value_339 = local_t2p_l69515_3abeeccb87_305
                                                                            value_340 = value_339 <= 0
                                                                            if value_340:
                                                                                pass
                                                                            else:
                                                                                pass
                                                                        with _roots.heap.statement_context:
                                                                            value_341 = local_t2p_l69515_3abeeccb87_305
                                                                            value_342 = value_341 <= 1
                                                                            if value_342:
                                                                                with _roots.heap.statement_context:
                                                                                    def value_343():
                                                                                        nonlocal local_t2p_l69512_c23d6389f9_234, local_t2p_l69515_3abeeccb87_305
                                                                                        with _roots.heap.scope_context:
                                                                                            with _roots.heap.scope_context:
                                                                                                with _roots.heap.statement_context:
                                                                                                    value_344 = 0.0
                                                                                                    value_345 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_344,))
                                                                                                    _stmt_stack[-1].append(value_345)
                                                                                                    value_346 = _Cell(value_345)
                                                                                                    _stmt_stack[-1].append(value_346)
                                                                                                    value_347 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_346)
                                                                                                    value_348 = not (value_347)
                                                                                                    value_349 = value_348
                                                                                                    value_350 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_349,))
                                                                                                    _stmt_stack[-1].append(value_350)
                                                                                                    local_t2p_l69516_0f7488cd66_350 = value_350
                                                                                                    _roots.scopes[-1].append(local_t2p_l69516_0f7488cd66_350)
                                                                                                with _roots.heap.statement_context:
                                                                                                    value_352 = local_t2p_l69505_fc226e4be4_77.get()
                                                                                                    _stmt_stack[-1].append(value_352)
                                                                                                    value_353 = _Cell(value_352)
                                                                                                    _stmt_stack[-1].append(value_353)
                                                                                                    value_354 = local_t2p_l69516_0f7488cd66_350
                                                                                                    value_355 = _storage._copy_722c8d56560652(value_354, False)
                                                                                                    _stmt_stack[-1].append(value_355)
                                                                                                    value_356 = _Cell(value_355)
                                                                                                    _stmt_stack[-1].append(value_356)
                                                                                                    value_357 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_353, value_356)
                                                                                                value_358 = local_t2p_l69516_0f7488cd66_350
                                                                                                value_359 = _storage._copy_722c8d56560652(value_358, False)
                                                                                                _stmt_stack[-1].append(value_359)
                                                                                                value_360 = value_359
                                                                                            value_361 = _roots.keep(value_360)
                                                                                        return value_361
                                                                                    value_362 = _roots.keep(value_343())
                                                                                with _roots.heap.statement_context:
                                                                                    value_363 = unit_0560d0e00a89.Type____npm_cache_packages_40d85676dee7ae0556_60853a5640._empty_0
                                                                                    _stmt_stack[-1].append(value_363)
                                                                                    raise _Thrown("_exception_474962b4cbd7f3", value_363, True)
                                                                            else:
                                                                                pass
                                                                        with _roots.heap.statement_context:
                                                                            value_364 = local_t2p_l69515_3abeeccb87_305
                                                                            value_365 = value_364 <= 2
                                                                            if value_365:
                                                                                with _roots.heap.statement_context:
                                                                                    def value_366():
                                                                                        nonlocal local_t2p_l69512_c23d6389f9_234, local_t2p_l69515_3abeeccb87_305
                                                                                        with _roots.heap.scope_context:
                                                                                            with _roots.heap.statement_context:
                                                                                                with _roots.heap.scope_context:
                                                                                                    with _roots.heap.scope_context:
                                                                                                        with _roots.heap.statement_context:
                                                                                                            value_367 = local_t2p_l69499_1483ff2d70_23.get()
                                                                                                            _stmt_stack[-1].append(value_367)
                                                                                                            value_368 = _Cell(value_367)
                                                                                                            _stmt_stack[-1].append(value_368)
                                                                                                            value_369 = _Cell("children")
                                                                                                            _stmt_stack[-1].append(value_369)
                                                                                                            value_370 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_368, value_369)
                                                                                                            _stmt_stack[-1].append(value_370)
                                                                                                            value_371 = _Cell(value_370)
                                                                                                            _stmt_stack[-1].append(value_371)
                                                                                                            value_372 = _Cell("_init")
                                                                                                            _stmt_stack[-1].append(value_372)
                                                                                                            value_373 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_371, value_372)
                                                                                                            _stmt_stack[-1].append(value_373)
                                                                                                            local_t2p_l69517_b4a8ba9af0_373 = value_373
                                                                                                            _roots.scopes[-1].append(local_t2p_l69517_b4a8ba9af0_373)
                                                                                                        with _roots.heap.statement_context:
                                                                                                            value_375 = local_t2p_l69505_fc226e4be4_77.get()
                                                                                                            _stmt_stack[-1].append(value_375)
                                                                                                            value_376 = _Cell(value_375)
                                                                                                            _stmt_stack[-1].append(value_376)
                                                                                                            value_377 = local_t2p_l69517_b4a8ba9af0_373
                                                                                                            value_378 = _storage._copy_722c8d56560652(value_377, False)
                                                                                                            _stmt_stack[-1].append(value_378)
                                                                                                            value_379 = _Cell(value_378)
                                                                                                            _stmt_stack[-1].append(value_379)
                                                                                                            value_380 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_376, value_379)
                                                                                                        value_381 = local_t2p_l69517_b4a8ba9af0_373
                                                                                                        value_382 = _storage._copy_722c8d56560652(value_381, False)
                                                                                                        _stmt_stack[-1].append(value_382)
                                                                                                        value_383 = value_382
                                                                                                    value_384 = _roots.keep(value_383)
                                                                                            value_385 = local_t2p_l69482_ef744849cb_3.get()
                                                                                            _stmt_stack[-1].append(value_385)
                                                                                            value_386 = _Cell(value_385)
                                                                                            _stmt_stack[-1].append(value_386)
                                                                                            value_387 = _Cell("mapIntoArray")
                                                                                            _stmt_stack[-1].append(value_387)
                                                                                            value_388 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_386, value_387)
                                                                                            _stmt_stack[-1].append(value_388)
                                                                                            value_389 = _Cell(value_388)
                                                                                            _stmt_stack[-1].append(value_389)
                                                                                            value_390 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                                                            _stmt_stack[-1].append(value_390)
                                                                                            value_391 = _Cell(value_390)
                                                                                            _stmt_stack[-1].append(value_391)
                                                                                            with _roots.heap.scope_context:
                                                                                                with _roots.heap.statement_context:
                                                                                                    value_392 = local_t2p_l69505_fc226e4be4_77.get()
                                                                                                    _stmt_stack[-1].append(value_392)
                                                                                                    value_393 = _Cell(value_392)
                                                                                                    _stmt_stack[-1].append(value_393)
                                                                                                    value_394 = _Cell("invokeCallback")
                                                                                                    _stmt_stack[-1].append(value_394)
                                                                                                    value_395 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_393, value_394)
                                                                                                    _stmt_stack[-1].append(value_395)
                                                                                                    value_396 = _Cell(value_395)
                                                                                                    _stmt_stack[-1].append(value_396)
                                                                                                    value_397 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                                                                    _stmt_stack[-1].append(value_397)
                                                                                                    value_398 = _Cell(value_397)
                                                                                                    _stmt_stack[-1].append(value_398)
                                                                                                    with _roots.heap.scope_context:
                                                                                                        with _roots.heap.statement_context:
                                                                                                            value_399 = local_t2p_l69499_1483ff2d70_23.get()
                                                                                                            _stmt_stack[-1].append(value_399)
                                                                                                            value_400 = _Cell(value_399)
                                                                                                            _stmt_stack[-1].append(value_400)
                                                                                                            value_401 = _Cell("children")
                                                                                                            _stmt_stack[-1].append(value_401)
                                                                                                            value_402 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_400, value_401)
                                                                                                            _stmt_stack[-1].append(value_402)
                                                                                                            value_403 = _Cell(value_402)
                                                                                                            _stmt_stack[-1].append(value_403)
                                                                                                            value_404 = _Cell("_payload")
                                                                                                            _stmt_stack[-1].append(value_404)
                                                                                                            value_405 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_403, value_404)
                                                                                                            _stmt_stack[-1].append(value_405)
                                                                                                            value_406 = _Cell(value_405)
                                                                                                            _stmt_stack[-1].append(value_406)
                                                                                                            value_407 = _roots.keep(_Vector([value_406], 1))
                                                                                                            local_t2p_l69518_6eb505bbbc_407 = _roots.bind(_Cell(value_407))
                                                                                                        value_409 = _roots.keep(local_t2p_l69518_6eb505bbbc_407)
                                                                                                        value_410 = value_409
                                                                                                    value_411 = _Cell(value_410)
                                                                                                    _stmt_stack[-1].append(value_411)
                                                                                                    value_412 = _Cell("invokeCallback")
                                                                                                    _stmt_stack[-1].append(value_412)
                                                                                                    value_413 = _Cell(True)
                                                                                                    _stmt_stack[-1].append(value_413)
                                                                                                    value_414 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_396, value_398, value_411, value_412, value_413)
                                                                                                    _stmt_stack[-1].append(value_414)
                                                                                                    value_415 = _Cell(value_414)
                                                                                                    _stmt_stack[-1].append(value_415)
                                                                                                    value_416 = local_t2p_l69500_dc59c6c278_32.get()
                                                                                                    _stmt_stack[-1].append(value_416)
                                                                                                    value_417 = _Cell(value_416)
                                                                                                    _stmt_stack[-1].append(value_417)
                                                                                                    value_418 = _Cell("array")
                                                                                                    _stmt_stack[-1].append(value_418)
                                                                                                    value_419 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_417, value_418)
                                                                                                    _stmt_stack[-1].append(value_419)
                                                                                                    value_420 = _Cell(value_419)
                                                                                                    _stmt_stack[-1].append(value_420)
                                                                                                    value_421 = local_t2p_l69501_28ac121d6a_41.get()
                                                                                                    _stmt_stack[-1].append(value_421)
                                                                                                    value_422 = _Cell(value_421)
                                                                                                    _stmt_stack[-1].append(value_422)
                                                                                                    value_423 = _Cell("escapedPrefix")
                                                                                                    _stmt_stack[-1].append(value_423)
                                                                                                    value_424 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_422, value_423)
                                                                                                    _stmt_stack[-1].append(value_424)
                                                                                                    value_425 = _Cell(value_424)
                                                                                                    _stmt_stack[-1].append(value_425)
                                                                                                    value_426 = local_t2p_l69502_8958c2bb2d_50.get()
                                                                                                    _stmt_stack[-1].append(value_426)
                                                                                                    value_427 = _Cell(value_426)
                                                                                                    _stmt_stack[-1].append(value_427)
                                                                                                    value_428 = _Cell("nameSoFar")
                                                                                                    _stmt_stack[-1].append(value_428)
                                                                                                    value_429 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_427, value_428)
                                                                                                    _stmt_stack[-1].append(value_429)
                                                                                                    value_430 = _Cell(value_429)
                                                                                                    _stmt_stack[-1].append(value_430)
                                                                                                    value_431 = local_t2p_l69503_5a4e6a5a55_59.get()
                                                                                                    _stmt_stack[-1].append(value_431)
                                                                                                    value_432 = _Cell(value_431)
                                                                                                    _stmt_stack[-1].append(value_432)
                                                                                                    value_433 = _Cell("callback")
                                                                                                    _stmt_stack[-1].append(value_433)
                                                                                                    value_434 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_432, value_433)
                                                                                                    _stmt_stack[-1].append(value_434)
                                                                                                    value_435 = _Cell(value_434)
                                                                                                    _stmt_stack[-1].append(value_435)
                                                                                                    value_436 = _roots.keep(_Vector([value_415, value_420, value_425, value_430, value_435], 5))
                                                                                                    local_t2p_l69519_00ca2b27c3_436 = _roots.bind(_Cell(value_436))
                                                                                                value_438 = _roots.keep(local_t2p_l69519_00ca2b27c3_436)
                                                                                                value_439 = value_438
                                                                                            value_440 = _Cell(value_439)
                                                                                            _stmt_stack[-1].append(value_440)
                                                                                            value_441 = _Cell("mapIntoArray")
                                                                                            _stmt_stack[-1].append(value_441)
                                                                                            value_442 = _Cell(True)
                                                                                            _stmt_stack[-1].append(value_442)
                                                                                            value_443 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_389, value_391, value_440, value_441, value_442)
                                                                                            _stmt_stack[-1].append(value_443)
                                                                                            value_444 = value_443
                                                                                        return value_444
                                                                                    value_445 = _roots.keep(value_366())
                                                                                    raise _Return(value_445)
                                                                            else:
                                                                                pass
                                                                    except _Thrown as value_308:
                                                                        if value_308.type_key == "_exception_474962b4cbd7f3":
                                                                            with _roots.heap.scope_context:
                                                                                local_t2p_l69520_7102c2133b_445 = _roots.bind(_Cell(value_308.value))
                                                                        else:
                                                                            raise
                                                                except BaseException as value_308:
                                                                    value_307 = value_308
                                                                if not isinstance(value_307, (_Exit, _Abort)):
                                                                    try:
                                                                        with _Unwinding(state, value_307):
                                                                            pass
                                                                    except BaseException as value_308:
                                                                        value_307 = value_308
                                                                if value_307 is not None:
                                                                    raise value_307
                                                else:
                                                    pass
                                        value_238()
                                    except _Thrown as value_237:
                                        if value_237.type_key == "_exception_42765996707731":
                                            with _roots.heap.scope_context:
                                                local_t2p_l69521_250405f8cf_446 = _roots.bind(_Cell(value_237.value))
                                        else:
                                            raise
                                except BaseException as value_237:
                                    value_236 = value_237
                                if not isinstance(value_236, (_Exit, _Abort)):
                                    try:
                                        with _Unwinding(state, value_236):
                                            pass
                                    except BaseException as value_237:
                                        value_236 = value_237
                                if value_236 is not None:
                                    raise value_236
            with _roots.heap.statement_context:
                value_448 = local_t2p_l69505_fc226e4be4_77.get()
                _stmt_stack[-1].append(value_448)
                value_449 = _Cell(value_448)
                _stmt_stack[-1].append(value_449)
                value_450 = _Cell("invokeCallback")
                _stmt_stack[-1].append(value_450)
                value_451 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_449, value_450)
                _stmt_stack[-1].append(value_451)
                value_452 = _Cell(value_451)
                _stmt_stack[-1].append(value_452)
                value_453 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_452)
                if value_453:
                    with _roots.heap.statement_context:
                        with _roots.heap.scope_context:
                            with _roots.heap.statement_context:
                                with _roots.heap.scope_context:
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_454 = local_t2p_l69503_5a4e6a5a55_59.get()
                                            _stmt_stack[-1].append(value_454)
                                            value_455 = _Cell(value_454)
                                            _stmt_stack[-1].append(value_455)
                                            value_456 = _Cell("callback")
                                            _stmt_stack[-1].append(value_456)
                                            value_457 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_455, value_456)
                                            _stmt_stack[-1].append(value_457)
                                            value_458 = _Cell(value_457)
                                            _stmt_stack[-1].append(value_458)
                                            value_459 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                            _stmt_stack[-1].append(value_459)
                                            value_460 = _Cell(value_459)
                                            _stmt_stack[-1].append(value_460)
                                            def value_461():
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_462 = local_t2p_l69499_1483ff2d70_23.get()
                                                        _stmt_stack[-1].append(value_462)
                                                        value_463 = _Cell(value_462)
                                                        _stmt_stack[-1].append(value_463)
                                                        value_464 = _Cell("children")
                                                        _stmt_stack[-1].append(value_464)
                                                        value_465 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_463, value_464)
                                                        _stmt_stack[-1].append(value_465)
                                                        value_466 = _Cell(value_465)
                                                        _stmt_stack[-1].append(value_466)
                                                        value_467 = _roots.keep(_Vector([value_466], 1))
                                                        local_t2p_l69522_6041abd73e_467 = _roots.bind(_Cell(value_467))
                                                    value_469 = _roots.keep(local_t2p_l69522_6041abd73e_467)
                                                    value_470 = value_469
                                                return value_470
                                            value_471 = _roots.keep(value_461())
                                            value_472 = _Cell(value_471)
                                            _stmt_stack[-1].append(value_472)
                                            value_473 = _Cell("callback")
                                            _stmt_stack[-1].append(value_473)
                                            value_474 = _Cell(True)
                                            _stmt_stack[-1].append(value_474)
                                            value_475 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_458, value_460, value_472, value_473, value_474)
                                            _stmt_stack[-1].append(value_475)
                                            local_t2p_l69523_f098a0ad8d_475 = value_475
                                            _roots.scopes[-1].append(local_t2p_l69523_f098a0ad8d_475)
                                        _stmt_stack.append([])
                                        try:
                                            value_477 = local_t2p_l69503_5a4e6a5a55_59.get()
                                            _stmt_stack[-1].append(value_477)
                                            value_478 = _Cell(value_477)
                                            _stmt_stack[-1].append(value_478)
                                            value_479 = local_t2p_l69523_f098a0ad8d_475
                                            value_480 = _storage._copy_722c8d56560652(value_479, False)
                                            _stmt_stack[-1].append(value_480)
                                            value_481 = _Cell(value_480)
                                            _stmt_stack[-1].append(value_481)
                                            value_482 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_478, value_481)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_483 = local_t2p_l69523_f098a0ad8d_475
                                        value_484 = _storage._copy_722c8d56560652(value_483, False)
                                        _stmt_stack[-1].append(value_484)
                                        value_485 = value_484
                                    value_486 = _roots.keep(value_485)
                            with _roots.heap.statement_context:
                                with _roots.heap.scope_context:
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_487 = ""
                                            value_488 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_487,))
                                            _stmt_stack[-1].append(value_488)
                                            value_489 = _Cell(value_488)
                                            _stmt_stack[-1].append(value_489)
                                            value_490 = local_t2p_l69502_8958c2bb2d_50.get()
                                            _stmt_stack[-1].append(value_490)
                                            value_491 = _Cell(value_490)
                                            _stmt_stack[-1].append(value_491)
                                            value_492 = _Cell("nameSoFar")
                                            _stmt_stack[-1].append(value_492)
                                            value_493 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_491, value_492)
                                            _stmt_stack[-1].append(value_493)
                                            value_494 = _Cell(value_493)
                                            _stmt_stack[-1].append(value_494)
                                            value_495 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_489, value_494)
                                            value_496 = value_495
                                            value_497 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_496,))
                                            _stmt_stack[-1].append(value_497)
                                            value_498 = _Cell(value_497)
                                            _stmt_stack[-1].append(value_498)
                                            value_499 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_498)
                                            if value_499:
                                                value_501 = "."
                                                value_502 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_501,))
                                                _stmt_stack[-1].append(value_502)
                                                value_503 = _Cell(value_502)
                                                _stmt_stack[-1].append(value_503)
                                                value_504 = local_t2p_l69483_eef833e770_4.get()
                                                _stmt_stack[-1].append(value_504)
                                                value_505 = _Cell(value_504)
                                                _stmt_stack[-1].append(value_505)
                                                value_506 = _Cell("getElementKey")
                                                _stmt_stack[-1].append(value_506)
                                                value_507 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_505, value_506)
                                                _stmt_stack[-1].append(value_507)
                                                value_508 = _Cell(value_507)
                                                _stmt_stack[-1].append(value_508)
                                                value_509 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                _stmt_stack[-1].append(value_509)
                                                value_510 = _Cell(value_509)
                                                _stmt_stack[-1].append(value_510)
                                                def value_511():
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            value_512 = local_t2p_l69499_1483ff2d70_23.get()
                                                            _stmt_stack[-1].append(value_512)
                                                            value_513 = _Cell(value_512)
                                                            _stmt_stack[-1].append(value_513)
                                                            value_514 = _Cell("children")
                                                            _stmt_stack[-1].append(value_514)
                                                            value_515 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_513, value_514)
                                                            _stmt_stack[-1].append(value_515)
                                                            value_516 = _Cell(value_515)
                                                            _stmt_stack[-1].append(value_516)
                                                            value_517 = 0.0
                                                            value_518 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_517,))
                                                            _stmt_stack[-1].append(value_518)
                                                            value_519 = _Cell(value_518)
                                                            _stmt_stack[-1].append(value_519)
                                                            value_520 = _roots.keep(_Vector([value_516, value_519], 2))
                                                            local_t2p_l69524_44ce87468f_520 = _roots.bind(_Cell(value_520))
                                                        value_522 = _roots.keep(local_t2p_l69524_44ce87468f_520)
                                                        value_523 = value_522
                                                    return value_523
                                                value_524 = _roots.keep(value_511())
                                                value_525 = _Cell(value_524)
                                                _stmt_stack[-1].append(value_525)
                                                value_526 = _Cell("getElementKey")
                                                _stmt_stack[-1].append(value_526)
                                                value_527 = _Cell(True)
                                                _stmt_stack[-1].append(value_527)
                                                value_528 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_508, value_510, value_525, value_526, value_527)
                                                _stmt_stack[-1].append(value_528)
                                                value_529 = _Cell(value_528)
                                                _stmt_stack[-1].append(value_529)
                                                value_530 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_503, value_529)
                                                _stmt_stack[-1].append(value_530)
                                                value_500 = value_530
                                            else:
                                                value_531 = local_t2p_l69502_8958c2bb2d_50.get()
                                                _stmt_stack[-1].append(value_531)
                                                value_532 = _Cell(value_531)
                                                _stmt_stack[-1].append(value_532)
                                                value_533 = _Cell("nameSoFar")
                                                _stmt_stack[-1].append(value_533)
                                                value_534 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_532, value_533)
                                                _stmt_stack[-1].append(value_534)
                                                value_500 = value_534
                                            local_t2p_l69525_b9eee7020b_534 = value_500
                                            _roots.scopes[-1].append(local_t2p_l69525_b9eee7020b_534)
                                        _stmt_stack.append([])
                                        try:
                                            value_536 = local_t2p_l69505_fc226e4be4_77.get()
                                            _stmt_stack[-1].append(value_536)
                                            value_537 = _Cell(value_536)
                                            _stmt_stack[-1].append(value_537)
                                            value_538 = local_t2p_l69525_b9eee7020b_534
                                            value_539 = _storage._copy_722c8d56560652(value_538, False)
                                            _stmt_stack[-1].append(value_539)
                                            value_540 = _Cell(value_539)
                                            _stmt_stack[-1].append(value_540)
                                            value_541 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_537, value_540)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_542 = local_t2p_l69525_b9eee7020b_534
                                        value_543 = _storage._copy_722c8d56560652(value_542, False)
                                        _stmt_stack[-1].append(value_543)
                                        value_544 = value_543
                                    value_545 = _roots.keep(value_544)
                            with _roots.heap.statement_context:
                                value_546 = local_t2p_l69484_717bfe2865_5.get()
                                _stmt_stack[-1].append(value_546)
                                value_547 = _Cell(value_546)
                                _stmt_stack[-1].append(value_547)
                                value_548 = _Cell("isArrayImpl")
                                _stmt_stack[-1].append(value_548)
                                value_549 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_547, value_548)
                                _stmt_stack[-1].append(value_549)
                                value_550 = _Cell(value_549)
                                _stmt_stack[-1].append(value_550)
                                value_551 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                _stmt_stack[-1].append(value_551)
                                value_552 = _Cell(value_551)
                                _stmt_stack[-1].append(value_552)
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_553 = local_t2p_l69503_5a4e6a5a55_59.get()
                                        _stmt_stack[-1].append(value_553)
                                        value_554 = _Cell(value_553)
                                        _stmt_stack[-1].append(value_554)
                                        value_555 = _Cell("callback")
                                        _stmt_stack[-1].append(value_555)
                                        value_556 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_554, value_555)
                                        _stmt_stack[-1].append(value_556)
                                        value_557 = _Cell(value_556)
                                        _stmt_stack[-1].append(value_557)
                                        value_558 = _roots.keep(_Vector([value_557], 1))
                                        local_t2p_l69526_53bc62c5ef_558 = _roots.bind(_Cell(value_558))
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_560 = _roots.keep(local_t2p_l69526_53bc62c5ef_558)
                                    value_561 = value_560
                                value_562 = _Cell(value_561)
                                _stmt_stack[-1].append(value_562)
                                value_563 = _Cell("isArrayImpl")
                                _stmt_stack[-1].append(value_563)
                                value_564 = _Cell(True)
                                _stmt_stack[-1].append(value_564)
                                value_565 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_550, value_552, value_562, value_563, value_564)
                                _stmt_stack[-1].append(value_565)
                                value_566 = _Cell(value_565)
                                _stmt_stack[-1].append(value_566)
                                value_567 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_566)
                                if value_567:
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            def value_569():
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.scope_context:
                                                        try:
                                                            value_570 = ""
                                                            value_571 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_570,))
                                                            local_t2p_l69527_15d8b747ee_571 = value_571
                                                            _roots.scopes[-1].append(local_t2p_l69527_15d8b747ee_571)
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        with _roots.heap.statement_context:
                                                            value_573 = local_t2p_l69501_28ac121d6a_41.get()
                                                            _stmt_stack[-1].append(value_573)
                                                            value_574 = _Cell(value_573)
                                                            _stmt_stack[-1].append(value_574)
                                                            value_575 = local_t2p_l69527_15d8b747ee_571
                                                            value_576 = _storage._copy_722c8d56560652(value_575, False)
                                                            _stmt_stack[-1].append(value_576)
                                                            value_577 = _Cell(value_576)
                                                            _stmt_stack[-1].append(value_577)
                                                            value_578 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_574, value_577)
                                                        value_579 = local_t2p_l69527_15d8b747ee_571
                                                        value_580 = _storage._copy_722c8d56560652(value_579, False)
                                                        _stmt_stack[-1].append(value_580)
                                                        value_581 = value_580
                                                    value_582 = _roots.keep(value_581)
                                                return value_582
                                            value_583 = _roots.keep(value_569())
                                        with _roots.heap.statement_context:
                                            def value_584():
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_585 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                                                        _stmt_stack[-1].append(value_585)
                                                        value_586 = _Cell(value_585)
                                                        _stmt_stack[-1].append(value_586)
                                                        value_587 = local_t2p_l69505_fc226e4be4_77.get()
                                                        _stmt_stack[-1].append(value_587)
                                                        value_588 = _Cell(value_587)
                                                        _stmt_stack[-1].append(value_588)
                                                        value_589 = _Cell("invokeCallback")
                                                        _stmt_stack[-1].append(value_589)
                                                        value_590 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_588, value_589)
                                                        _stmt_stack[-1].append(value_590)
                                                        value_591 = _Cell(value_590)
                                                        _stmt_stack[-1].append(value_591)
                                                        value_592 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsLooseEqual_118140____381cfa57de(state, value_586, value_591)
                                                        value_593 = not (value_592)
                                                        value_594 = value_593
                                                        value_595 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_594,))
                                                        _stmt_stack[-1].append(value_595)
                                                        local_t2p_l69528_4ed40a2b02_595 = value_595
                                                        _roots.scopes[-1].append(local_t2p_l69528_4ed40a2b02_595)
                                                    value_597 = local_t2p_l69528_4ed40a2b02_595
                                                    value_598 = _storage._copy_722c8d56560652(value_597, False)
                                                    _stmt_stack[-1].append(value_598)
                                                    value_599 = _Cell(value_598)
                                                    _stmt_stack[-1].append(value_599)
                                                    value_600 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_599)
                                                    if value_600:
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.statement_context:
                                                                    with _roots.heap.scope_context:
                                                                        with _roots.heap.statement_context:
                                                                            value_602 = local_t2p_l69505_fc226e4be4_77.get()
                                                                            _stmt_stack[-1].append(value_602)
                                                                            value_603 = _Cell(value_602)
                                                                            _stmt_stack[-1].append(value_603)
                                                                            value_604 = _Cell("invokeCallback")
                                                                            _stmt_stack[-1].append(value_604)
                                                                            value_605 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_603, value_604)
                                                                            _stmt_stack[-1].append(value_605)
                                                                            local_t2p_l69529_b1bb4158a8_605 = value_605
                                                                            _roots.scopes[-1].append(local_t2p_l69529_b1bb4158a8_605)
                                                                        with _roots.heap.statement_context:
                                                                            value_607 = local_t2p_l69529_b1bb4158a8_605
                                                                            value_608 = _storage._copy_722c8d56560652(value_607, False)
                                                                            _stmt_stack[-1].append(value_608)
                                                                            value_609 = _Cell(value_608)
                                                                            _stmt_stack[-1].append(value_609)
                                                                            value_610 = "replace"
                                                                            value_611 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_610,))
                                                                            _stmt_stack[-1].append(value_611)
                                                                            value_612 = _Cell(value_611)
                                                                            _stmt_stack[-1].append(value_612)
                                                                            value_613 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_609, value_612)
                                                                            _stmt_stack[-1].append(value_613)
                                                                            local_t2p_l69530_ac8ad59e89_613 = value_613
                                                                            _roots.scopes[-1].append(local_t2p_l69530_ac8ad59e89_613)
                                                                        with _roots.heap.statement_context:
                                                                            value_615 = local_t2p_l69529_b1bb4158a8_605
                                                                            value_616 = _storage._copy_722c8d56560652(value_615, False)
                                                                            _stmt_stack[-1].append(value_616)
                                                                            value_617 = _Cell(value_616)
                                                                            _stmt_stack[-1].append(value_617)
                                                                            value_618 = local_t2p_l69530_ac8ad59e89_613
                                                                            value_619 = _storage._copy_722c8d56560652(value_618, False)
                                                                            _stmt_stack[-1].append(value_619)
                                                                            value_620 = _Cell(value_619)
                                                                            _stmt_stack[-1].append(value_620)
                                                                            value_621 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_617, value_620)
                                                                            _stmt_stack[-1].append(value_621)
                                                                            local_t2p_l69531_284ab0d603_621 = value_621
                                                                            _roots.scopes[-1].append(local_t2p_l69531_284ab0d603_621)
                                                                        value_623 = local_t2p_l69531_284ab0d603_621
                                                                        value_624 = _storage._copy_722c8d56560652(value_623, False)
                                                                        _stmt_stack[-1].append(value_624)
                                                                        value_625 = _Cell(value_624)
                                                                        _stmt_stack[-1].append(value_625)
                                                                        value_626 = local_t2p_l69529_b1bb4158a8_605
                                                                        value_627 = _storage._copy_722c8d56560652(value_626, False)
                                                                        _stmt_stack[-1].append(value_627)
                                                                        value_628 = _Cell(value_627)
                                                                        _stmt_stack[-1].append(value_628)
                                                                        value_629 = local_t2p_l69530_ac8ad59e89_613
                                                                        value_630 = _storage._copy_722c8d56560652(value_629, False)
                                                                        _stmt_stack[-1].append(value_630)
                                                                        value_631 = _Cell(value_630)
                                                                        _stmt_stack[-1].append(value_631)
                                                                        with _roots.heap.scope_context:
                                                                            with _roots.heap.statement_context:
                                                                                value_632 = local_t2p_l69485_ca8d2e190b_6.get()
                                                                                _stmt_stack[-1].append(value_632)
                                                                                value_633 = _Cell(value_632)
                                                                                _stmt_stack[-1].append(value_633)
                                                                                value_634 = _Cell("userProvidedKeyEscapeRegex")
                                                                                _stmt_stack[-1].append(value_634)
                                                                                value_635 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_633, value_634)
                                                                                _stmt_stack[-1].append(value_635)
                                                                                value_636 = _Cell(value_635)
                                                                                _stmt_stack[-1].append(value_636)
                                                                                value_637 = "$&/"
                                                                                value_638 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_637,))
                                                                                _stmt_stack[-1].append(value_638)
                                                                                value_639 = _Cell(value_638)
                                                                                _stmt_stack[-1].append(value_639)
                                                                                value_640 = _roots.keep(_Vector([value_636, value_639], 2))
                                                                                local_t2p_l69532_3ff09f1b8c_640 = _roots.bind(_Cell(value_640))
                                                                            value_642 = _roots.keep(local_t2p_l69532_3ff09f1b8c_640)
                                                                            value_643 = value_642
                                                                        value_644 = _Cell(value_643)
                                                                        _stmt_stack[-1].append(value_644)
                                                                        value_645 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_625, value_628, value_631, value_644)
                                                                        _stmt_stack[-1].append(value_645)
                                                                        value_646 = value_645
                                                                    value_647 = _Cell(value_646)
                                                                    _stmt_stack[-1].append(value_647)
                                                                    value_648 = "/"
                                                                    value_649 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_648,))
                                                                    _stmt_stack[-1].append(value_649)
                                                                    value_650 = _Cell(value_649)
                                                                    _stmt_stack[-1].append(value_650)
                                                                    value_651 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_647, value_650)
                                                                    _stmt_stack[-1].append(value_651)
                                                                    local_t2p_l69533_79840c5c0e_651 = value_651
                                                                    _roots.scopes[-1].append(local_t2p_l69533_79840c5c0e_651)
                                                                with _roots.heap.statement_context:
                                                                    value_653 = local_t2p_l69501_28ac121d6a_41.get()
                                                                    _stmt_stack[-1].append(value_653)
                                                                    value_654 = _Cell(value_653)
                                                                    _stmt_stack[-1].append(value_654)
                                                                    value_655 = local_t2p_l69533_79840c5c0e_651
                                                                    value_656 = _storage._copy_722c8d56560652(value_655, False)
                                                                    _stmt_stack[-1].append(value_656)
                                                                    value_657 = _Cell(value_656)
                                                                    _stmt_stack[-1].append(value_657)
                                                                    value_658 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_654, value_657)
                                                                value_659 = local_t2p_l69533_79840c5c0e_651
                                                                value_660 = _storage._copy_722c8d56560652(value_659, False)
                                                                _stmt_stack[-1].append(value_660)
                                                                value_661 = value_660
                                                            value_662 = _roots.keep(value_661)
                                                        value_601 = value_662
                                                    else:
                                                        value_663 = local_t2p_l69528_4ed40a2b02_595
                                                        value_664 = _storage._copy_722c8d56560652(value_663, False)
                                                        _stmt_stack[-1].append(value_664)
                                                        value_601 = value_664
                                                    value_665 = _roots.keep(value_601)
                                                return value_665
                                            value_666 = _roots.keep(value_584())
                                        value_667 = local_t2p_l69482_ef744849cb_3.get()
                                        _stmt_stack[-1].append(value_667)
                                        value_668 = _Cell(value_667)
                                        _stmt_stack[-1].append(value_668)
                                        value_669 = _Cell("mapIntoArray")
                                        _stmt_stack[-1].append(value_669)
                                        value_670 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_668, value_669)
                                        _stmt_stack[-1].append(value_670)
                                        value_671 = _Cell(value_670)
                                        _stmt_stack[-1].append(value_671)
                                        value_672 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        _stmt_stack[-1].append(value_672)
                                        value_673 = _Cell(value_672)
                                        _stmt_stack[-1].append(value_673)
                                        def value_674():
                                            with _roots.heap.scope_context:
                                                with _roots.heap.statement_context:
                                                    value_675 = local_t2p_l69503_5a4e6a5a55_59.get()
                                                    _stmt_stack[-1].append(value_675)
                                                    value_676 = _Cell(value_675)
                                                    _stmt_stack[-1].append(value_676)
                                                    value_677 = _Cell("callback")
                                                    _stmt_stack[-1].append(value_677)
                                                    value_678 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_676, value_677)
                                                    _stmt_stack[-1].append(value_678)
                                                    value_679 = _Cell(value_678)
                                                    _stmt_stack[-1].append(value_679)
                                                    value_680 = local_t2p_l69500_dc59c6c278_32.get()
                                                    _stmt_stack[-1].append(value_680)
                                                    value_681 = _Cell(value_680)
                                                    _stmt_stack[-1].append(value_681)
                                                    value_682 = _Cell("array")
                                                    _stmt_stack[-1].append(value_682)
                                                    value_683 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_681, value_682)
                                                    _stmt_stack[-1].append(value_683)
                                                    value_684 = _Cell(value_683)
                                                    _stmt_stack[-1].append(value_684)
                                                    value_685 = local_t2p_l69501_28ac121d6a_41.get()
                                                    _stmt_stack[-1].append(value_685)
                                                    value_686 = _Cell(value_685)
                                                    _stmt_stack[-1].append(value_686)
                                                    value_687 = _Cell("escapedPrefix")
                                                    _stmt_stack[-1].append(value_687)
                                                    value_688 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_686, value_687)
                                                    _stmt_stack[-1].append(value_688)
                                                    value_689 = _Cell(value_688)
                                                    _stmt_stack[-1].append(value_689)
                                                    value_690 = ""
                                                    value_691 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_690,))
                                                    _stmt_stack[-1].append(value_691)
                                                    value_692 = _Cell(value_691)
                                                    _stmt_stack[-1].append(value_692)
                                                    value_693 = _Cell("")
                                                    _stmt_stack[-1].append(value_693)
                                                    value_694 = _Cell(1.0)
                                                    _stmt_stack[-1].append(value_694)
                                                    value_695 = _Cell("")
                                                    _stmt_stack[-1].append(value_695)
                                                    value_696 = _Cell(True)
                                                    _stmt_stack[-1].append(value_696)
                                                    value_697 = _Cell(True)
                                                    _stmt_stack[-1].append(value_697)
                                                    def value_698():
                                                        def invoke(argument0, argument1, argument2, argument3):
                                                            return unit_4b9ea847849a.fn____npm_cache_packages_40d85676dee7ae0556_7e5659dac5(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                                        def clone():
                                                            return value_698()
                                                        return _Function(unit_4b9ea847849a.fn____npm_cache_packages_40d85676dee7ae0556_7e5659dac5, invoke, clone, state._function_code(unit_4b9ea847849a.fn____npm_cache_packages_40d85676dee7ae0556_7e5659dac5), (state, ))
                                                    value_699 = _roots.keep(value_698())
                                                    value_700 = _Cell(value_699)
                                                    _stmt_stack[-1].append(value_700)
                                                    value_701 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, value_693, value_694, value_695, value_696, value_697, value_700)
                                                    _stmt_stack[-1].append(value_701)
                                                    value_702 = _Cell(value_701)
                                                    _stmt_stack[-1].append(value_702)
                                                    value_703 = _roots.keep(_Vector([value_679, value_684, value_689, value_692, value_702], 5))
                                                    local_t2p_l69534_8ce7ef72a0_703 = _roots.bind(_Cell(value_703))
                                                value_705 = _roots.keep(local_t2p_l69534_8ce7ef72a0_703)
                                                value_706 = value_705
                                            return value_706
                                        value_707 = _roots.keep(value_674())
                                        value_708 = _Cell(value_707)
                                        _stmt_stack[-1].append(value_708)
                                        value_709 = _Cell("mapIntoArray")
                                        _stmt_stack[-1].append(value_709)
                                        value_710 = _Cell(True)
                                        _stmt_stack[-1].append(value_710)
                                        value_711 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_671, value_673, value_708, value_709, value_710)
                                        _stmt_stack[-1].append(value_711)
                                        value_712 = value_711
                                    value_568 = value_712
                                else:
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_713 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                                            _stmt_stack[-1].append(value_713)
                                            value_714 = _Cell(value_713)
                                            _stmt_stack[-1].append(value_714)
                                            value_715 = local_t2p_l69503_5a4e6a5a55_59.get()
                                            _stmt_stack[-1].append(value_715)
                                            value_716 = _Cell(value_715)
                                            _stmt_stack[-1].append(value_716)
                                            value_717 = _Cell("callback")
                                            _stmt_stack[-1].append(value_717)
                                            value_718 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_716, value_717)
                                            _stmt_stack[-1].append(value_718)
                                            value_719 = _Cell(value_718)
                                            _stmt_stack[-1].append(value_719)
                                            value_720 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsLooseEqual_118140____381cfa57de(state, value_714, value_719)
                                            value_721 = not (value_720)
                                            value_722 = value_721
                                            value_723 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_722,))
                                            _stmt_stack[-1].append(value_723)
                                            local_t2p_l69535_195dc3aa42_723 = value_723
                                            _roots.scopes[-1].append(local_t2p_l69535_195dc3aa42_723)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_725 = local_t2p_l69535_195dc3aa42_723
                                        value_726 = _storage._copy_722c8d56560652(value_725, False)
                                        _stmt_stack[-1].append(value_726)
                                        value_727 = _Cell(value_726)
                                        _stmt_stack[-1].append(value_727)
                                        value_728 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_727)
                                        if value_728:
                                            def value_730():
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_731 = local_t2p_l69486_cf6df47d57_7.get()
                                                                _stmt_stack[-1].append(value_731)
                                                                value_732 = _Cell(value_731)
                                                                _stmt_stack[-1].append(value_732)
                                                                value_733 = _Cell("isValidElement")
                                                                _stmt_stack[-1].append(value_733)
                                                                value_734 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_732, value_733)
                                                                _stmt_stack[-1].append(value_734)
                                                                value_735 = _Cell(value_734)
                                                                _stmt_stack[-1].append(value_735)
                                                                value_736 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                                _stmt_stack[-1].append(value_736)
                                                                value_737 = _Cell(value_736)
                                                                _stmt_stack[-1].append(value_737)
                                                                with _roots.heap.scope_context:
                                                                    with _roots.heap.statement_context:
                                                                        value_738 = local_t2p_l69503_5a4e6a5a55_59.get()
                                                                        _stmt_stack[-1].append(value_738)
                                                                        value_739 = _Cell(value_738)
                                                                        _stmt_stack[-1].append(value_739)
                                                                        value_740 = _Cell("callback")
                                                                        _stmt_stack[-1].append(value_740)
                                                                        value_741 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_739, value_740)
                                                                        _stmt_stack[-1].append(value_741)
                                                                        value_742 = _Cell(value_741)
                                                                        _stmt_stack[-1].append(value_742)
                                                                        value_743 = _roots.keep(_Vector([value_742], 1))
                                                                        local_t2p_l69536_a32a2f95d8_743 = _roots.bind(_Cell(value_743))
                                                                    value_745 = _roots.keep(local_t2p_l69536_a32a2f95d8_743)
                                                                    value_746 = value_745
                                                                value_747 = _Cell(value_746)
                                                                _stmt_stack[-1].append(value_747)
                                                                value_748 = _Cell("isValidElement")
                                                                _stmt_stack[-1].append(value_748)
                                                                value_749 = _Cell(True)
                                                                _stmt_stack[-1].append(value_749)
                                                                value_750 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_735, value_737, value_747, value_748, value_749)
                                                                _stmt_stack[-1].append(value_750)
                                                                local_t2p_l69537_f90dd6024e_750 = value_750
                                                                _roots.scopes[-1].append(local_t2p_l69537_f90dd6024e_750)
                                                            value_752 = local_t2p_l69537_f90dd6024e_750
                                                            value_753 = _storage._copy_722c8d56560652(value_752, False)
                                                            _stmt_stack[-1].append(value_753)
                                                            value_754 = _Cell(value_753)
                                                            _stmt_stack[-1].append(value_754)
                                                            value_755 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_754)
                                                            if value_755:
                                                                with _roots.heap.scope_context:
                                                                    with _roots.heap.scope_context:
                                                                        with _roots.heap.statement_context:
                                                                            value_757 = local_t2p_l69487_fbf5635a13_8.get()
                                                                            _stmt_stack[-1].append(value_757)
                                                                            value_758 = _Cell(value_757)
                                                                            _stmt_stack[-1].append(value_758)
                                                                            value_759 = _Cell("cloneAndReplaceKey")
                                                                            _stmt_stack[-1].append(value_759)
                                                                            value_760 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_758, value_759)
                                                                            _stmt_stack[-1].append(value_760)
                                                                            value_761 = _Cell(value_760)
                                                                            _stmt_stack[-1].append(value_761)
                                                                            value_762 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                                            _stmt_stack[-1].append(value_762)
                                                                            value_763 = _Cell(value_762)
                                                                            _stmt_stack[-1].append(value_763)
                                                                            with _roots.heap.scope_context:
                                                                                with _roots.heap.statement_context:
                                                                                    value_764 = local_t2p_l69503_5a4e6a5a55_59.get()
                                                                                    _stmt_stack[-1].append(value_764)
                                                                                    value_765 = _Cell(value_764)
                                                                                    _stmt_stack[-1].append(value_765)
                                                                                    value_766 = _Cell("callback")
                                                                                    _stmt_stack[-1].append(value_766)
                                                                                    value_767 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_765, value_766)
                                                                                    _stmt_stack[-1].append(value_767)
                                                                                    value_768 = _Cell(value_767)
                                                                                    _stmt_stack[-1].append(value_768)
                                                                                    value_769 = local_t2p_l69501_28ac121d6a_41.get()
                                                                                    _stmt_stack[-1].append(value_769)
                                                                                    value_770 = _Cell(value_769)
                                                                                    _stmt_stack[-1].append(value_770)
                                                                                    value_771 = _Cell("escapedPrefix")
                                                                                    _stmt_stack[-1].append(value_771)
                                                                                    value_772 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_770, value_771)
                                                                                    _stmt_stack[-1].append(value_772)
                                                                                    value_773 = _Cell(value_772)
                                                                                    _stmt_stack[-1].append(value_773)
                                                                                    with _roots.heap.scope_context:
                                                                                        with _roots.heap.statement_context:
                                                                                            value_774 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                                                                                            _stmt_stack[-1].append(value_774)
                                                                                            value_775 = _Cell(value_774)
                                                                                            _stmt_stack[-1].append(value_775)
                                                                                            value_776 = local_t2p_l69503_5a4e6a5a55_59.get()
                                                                                            _stmt_stack[-1].append(value_776)
                                                                                            value_777 = _Cell(value_776)
                                                                                            _stmt_stack[-1].append(value_777)
                                                                                            value_778 = _Cell("callback")
                                                                                            _stmt_stack[-1].append(value_778)
                                                                                            value_779 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_777, value_778)
                                                                                            _stmt_stack[-1].append(value_779)
                                                                                            value_780 = _Cell(value_779)
                                                                                            _stmt_stack[-1].append(value_780)
                                                                                            value_781 = _Cell("key")
                                                                                            _stmt_stack[-1].append(value_781)
                                                                                            value_782 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_780, value_781)
                                                                                            _stmt_stack[-1].append(value_782)
                                                                                            value_783 = _Cell(value_782)
                                                                                            _stmt_stack[-1].append(value_783)
                                                                                            value_784 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsLooseEqual_118140____381cfa57de(state, value_775, value_783)
                                                                                            value_785 = value_784
                                                                                            value_786 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_785,))
                                                                                            _stmt_stack[-1].append(value_786)
                                                                                            local_t2p_l69538_93174fbcdc_786 = value_786
                                                                                            _roots.scopes[-1].append(local_t2p_l69538_93174fbcdc_786)
                                                                                        value_788 = local_t2p_l69538_93174fbcdc_786
                                                                                        value_789 = _storage._copy_722c8d56560652(value_788, False)
                                                                                        _stmt_stack[-1].append(value_789)
                                                                                        value_790 = _Cell(value_789)
                                                                                        _stmt_stack[-1].append(value_790)
                                                                                        value_791 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_790)
                                                                                        if value_791:
                                                                                            value_793 = local_t2p_l69538_93174fbcdc_786
                                                                                            value_794 = _storage._copy_722c8d56560652(value_793, False)
                                                                                            _stmt_stack[-1].append(value_794)
                                                                                            value_792 = value_794
                                                                                        else:
                                                                                            def value_795():
                                                                                                with _roots.heap.scope_context:
                                                                                                    with _roots.heap.statement_context:
                                                                                                        value_796 = local_t2p_l69499_1483ff2d70_23.get()
                                                                                                        _stmt_stack[-1].append(value_796)
                                                                                                        value_797 = _Cell(value_796)
                                                                                                        _stmt_stack[-1].append(value_797)
                                                                                                        value_798 = _Cell("children")
                                                                                                        _stmt_stack[-1].append(value_798)
                                                                                                        value_799 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_797, value_798)
                                                                                                        _stmt_stack[-1].append(value_799)
                                                                                                        local_t2p_l69539_a6e1528926_799 = value_799
                                                                                                        _roots.scopes[-1].append(local_t2p_l69539_a6e1528926_799)
                                                                                                    value_801 = local_t2p_l69539_a6e1528926_799
                                                                                                    value_802 = _storage._copy_722c8d56560652(value_801, False)
                                                                                                    _stmt_stack[-1].append(value_802)
                                                                                                    value_803 = _Cell(value_802)
                                                                                                    _stmt_stack[-1].append(value_803)
                                                                                                    value_804 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_803)
                                                                                                    if value_804:
                                                                                                        value_806 = local_t2p_l69499_1483ff2d70_23.get()
                                                                                                        _stmt_stack[-1].append(value_806)
                                                                                                        value_807 = _Cell(value_806)
                                                                                                        _stmt_stack[-1].append(value_807)
                                                                                                        value_808 = _Cell("children")
                                                                                                        _stmt_stack[-1].append(value_808)
                                                                                                        value_809 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_807, value_808)
                                                                                                        _stmt_stack[-1].append(value_809)
                                                                                                        value_810 = _Cell(value_809)
                                                                                                        _stmt_stack[-1].append(value_810)
                                                                                                        value_811 = _Cell("key")
                                                                                                        _stmt_stack[-1].append(value_811)
                                                                                                        value_812 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_810, value_811)
                                                                                                        _stmt_stack[-1].append(value_812)
                                                                                                        value_813 = _Cell(value_812)
                                                                                                        _stmt_stack[-1].append(value_813)
                                                                                                        value_814 = local_t2p_l69503_5a4e6a5a55_59.get()
                                                                                                        _stmt_stack[-1].append(value_814)
                                                                                                        value_815 = _Cell(value_814)
                                                                                                        _stmt_stack[-1].append(value_815)
                                                                                                        value_816 = _Cell("callback")
                                                                                                        _stmt_stack[-1].append(value_816)
                                                                                                        value_817 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_815, value_816)
                                                                                                        _stmt_stack[-1].append(value_817)
                                                                                                        value_818 = _Cell(value_817)
                                                                                                        _stmt_stack[-1].append(value_818)
                                                                                                        value_819 = _Cell("key")
                                                                                                        _stmt_stack[-1].append(value_819)
                                                                                                        value_820 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_818, value_819)
                                                                                                        _stmt_stack[-1].append(value_820)
                                                                                                        value_821 = _Cell(value_820)
                                                                                                        _stmt_stack[-1].append(value_821)
                                                                                                        value_822 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_813, value_821)
                                                                                                        value_823 = value_822
                                                                                                        value_824 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_823,))
                                                                                                        _stmt_stack[-1].append(value_824)
                                                                                                        value_805 = value_824
                                                                                                    else:
                                                                                                        value_825 = local_t2p_l69539_a6e1528926_799
                                                                                                        value_826 = _storage._copy_722c8d56560652(value_825, False)
                                                                                                        _stmt_stack[-1].append(value_826)
                                                                                                        value_805 = value_826
                                                                                                    value_827 = _roots.keep(value_805)
                                                                                                return value_827
                                                                                            value_828 = _roots.keep(value_795())
                                                                                            value_792 = value_828
                                                                                        value_829 = _roots.keep(value_792)
                                                                                    value_830 = _Cell(value_829)
                                                                                    _stmt_stack[-1].append(value_830)
                                                                                    value_831 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_830)
                                                                                    if value_831:
                                                                                        value_833 = ""
                                                                                        value_834 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_833,))
                                                                                        _stmt_stack[-1].append(value_834)
                                                                                        value_832 = value_834
                                                                                    else:
                                                                                        def value_835():
                                                                                            with _roots.heap.scope_context:
                                                                                                with _roots.heap.statement_context:
                                                                                                    value_836 = ""
                                                                                                    value_837 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_836,))
                                                                                                    _stmt_stack[-1].append(value_837)
                                                                                                    value_838 = _Cell(value_837)
                                                                                                    _stmt_stack[-1].append(value_838)
                                                                                                    value_839 = local_t2p_l69503_5a4e6a5a55_59.get()
                                                                                                    _stmt_stack[-1].append(value_839)
                                                                                                    value_840 = _Cell(value_839)
                                                                                                    _stmt_stack[-1].append(value_840)
                                                                                                    value_841 = _Cell("callback")
                                                                                                    _stmt_stack[-1].append(value_841)
                                                                                                    value_842 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_840, value_841)
                                                                                                    _stmt_stack[-1].append(value_842)
                                                                                                    value_843 = _Cell(value_842)
                                                                                                    _stmt_stack[-1].append(value_843)
                                                                                                    value_844 = _Cell("key")
                                                                                                    _stmt_stack[-1].append(value_844)
                                                                                                    value_845 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_843, value_844)
                                                                                                    _stmt_stack[-1].append(value_845)
                                                                                                    value_846 = _Cell(value_845)
                                                                                                    _stmt_stack[-1].append(value_846)
                                                                                                    value_847 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_838, value_846)
                                                                                                    _stmt_stack[-1].append(value_847)
                                                                                                    local_t2p_l69540_33fa7914e5_847 = value_847
                                                                                                    _roots.scopes[-1].append(local_t2p_l69540_33fa7914e5_847)
                                                                                                with _roots.heap.statement_context:
                                                                                                    value_849 = local_t2p_l69540_33fa7914e5_847
                                                                                                    value_850 = _storage._copy_722c8d56560652(value_849, False)
                                                                                                    _stmt_stack[-1].append(value_850)
                                                                                                    value_851 = _Cell(value_850)
                                                                                                    _stmt_stack[-1].append(value_851)
                                                                                                    value_852 = "replace"
                                                                                                    value_853 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_852,))
                                                                                                    _stmt_stack[-1].append(value_853)
                                                                                                    value_854 = _Cell(value_853)
                                                                                                    _stmt_stack[-1].append(value_854)
                                                                                                    value_855 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_851, value_854)
                                                                                                    _stmt_stack[-1].append(value_855)
                                                                                                    local_t2p_l69541_e08ccc2091_855 = value_855
                                                                                                    _roots.scopes[-1].append(local_t2p_l69541_e08ccc2091_855)
                                                                                                with _roots.heap.statement_context:
                                                                                                    value_857 = local_t2p_l69540_33fa7914e5_847
                                                                                                    value_858 = _storage._copy_722c8d56560652(value_857, False)
                                                                                                    _stmt_stack[-1].append(value_858)
                                                                                                    value_859 = _Cell(value_858)
                                                                                                    _stmt_stack[-1].append(value_859)
                                                                                                    value_860 = local_t2p_l69541_e08ccc2091_855
                                                                                                    value_861 = _storage._copy_722c8d56560652(value_860, False)
                                                                                                    _stmt_stack[-1].append(value_861)
                                                                                                    value_862 = _Cell(value_861)
                                                                                                    _stmt_stack[-1].append(value_862)
                                                                                                    value_863 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_859, value_862)
                                                                                                    _stmt_stack[-1].append(value_863)
                                                                                                    local_t2p_l69542_a241d00317_863 = value_863
                                                                                                    _roots.scopes[-1].append(local_t2p_l69542_a241d00317_863)
                                                                                                value_865 = local_t2p_l69542_a241d00317_863
                                                                                                value_866 = _storage._copy_722c8d56560652(value_865, False)
                                                                                                _stmt_stack[-1].append(value_866)
                                                                                                value_867 = _Cell(value_866)
                                                                                                _stmt_stack[-1].append(value_867)
                                                                                                value_868 = local_t2p_l69540_33fa7914e5_847
                                                                                                value_869 = _storage._copy_722c8d56560652(value_868, False)
                                                                                                _stmt_stack[-1].append(value_869)
                                                                                                value_870 = _Cell(value_869)
                                                                                                _stmt_stack[-1].append(value_870)
                                                                                                value_871 = local_t2p_l69541_e08ccc2091_855
                                                                                                value_872 = _storage._copy_722c8d56560652(value_871, False)
                                                                                                _stmt_stack[-1].append(value_872)
                                                                                                value_873 = _Cell(value_872)
                                                                                                _stmt_stack[-1].append(value_873)
                                                                                                with _roots.heap.scope_context:
                                                                                                    with _roots.heap.statement_context:
                                                                                                        value_874 = local_t2p_l69485_ca8d2e190b_6.get()
                                                                                                        _stmt_stack[-1].append(value_874)
                                                                                                        value_875 = _Cell(value_874)
                                                                                                        _stmt_stack[-1].append(value_875)
                                                                                                        value_876 = _Cell("userProvidedKeyEscapeRegex")
                                                                                                        _stmt_stack[-1].append(value_876)
                                                                                                        value_877 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_875, value_876)
                                                                                                        _stmt_stack[-1].append(value_877)
                                                                                                        value_878 = _Cell(value_877)
                                                                                                        _stmt_stack[-1].append(value_878)
                                                                                                        value_879 = "$&/"
                                                                                                        value_880 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_879,))
                                                                                                        _stmt_stack[-1].append(value_880)
                                                                                                        value_881 = _Cell(value_880)
                                                                                                        _stmt_stack[-1].append(value_881)
                                                                                                        value_882 = _roots.keep(_Vector([value_878, value_881], 2))
                                                                                                        local_t2p_l69543_5283197bed_882 = _roots.bind(_Cell(value_882))
                                                                                                    value_884 = _roots.keep(local_t2p_l69543_5283197bed_882)
                                                                                                    value_885 = value_884
                                                                                                value_886 = _Cell(value_885)
                                                                                                _stmt_stack[-1].append(value_886)
                                                                                                value_887 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_867, value_870, value_873, value_886)
                                                                                                _stmt_stack[-1].append(value_887)
                                                                                                value_888 = value_887
                                                                                            return value_888
                                                                                        value_889 = _roots.keep(value_835())
                                                                                        value_890 = _Cell(value_889)
                                                                                        _stmt_stack[-1].append(value_890)
                                                                                        value_891 = "/"
                                                                                        value_892 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_891,))
                                                                                        _stmt_stack[-1].append(value_892)
                                                                                        value_893 = _Cell(value_892)
                                                                                        _stmt_stack[-1].append(value_893)
                                                                                        value_894 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_890, value_893)
                                                                                        _stmt_stack[-1].append(value_894)
                                                                                        value_832 = value_894
                                                                                    value_895 = _Cell(value_832)
                                                                                    _stmt_stack[-1].append(value_895)
                                                                                    value_896 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_773, value_895)
                                                                                    _stmt_stack[-1].append(value_896)
                                                                                    value_897 = _Cell(value_896)
                                                                                    _stmt_stack[-1].append(value_897)
                                                                                    value_898 = local_t2p_l69505_fc226e4be4_77.get()
                                                                                    _stmt_stack[-1].append(value_898)
                                                                                    value_899 = _Cell(value_898)
                                                                                    _stmt_stack[-1].append(value_899)
                                                                                    value_900 = _Cell("invokeCallback")
                                                                                    _stmt_stack[-1].append(value_900)
                                                                                    value_901 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_899, value_900)
                                                                                    _stmt_stack[-1].append(value_901)
                                                                                    value_902 = _Cell(value_901)
                                                                                    _stmt_stack[-1].append(value_902)
                                                                                    value_903 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_897, value_902)
                                                                                    _stmt_stack[-1].append(value_903)
                                                                                    value_904 = _Cell(value_903)
                                                                                    _stmt_stack[-1].append(value_904)
                                                                                    value_905 = _roots.keep(_Vector([value_768, value_904], 2))
                                                                                    local_t2p_l69544_96bd10441d_905 = _roots.bind(_Cell(value_905))
                                                                                value_907 = _roots.keep(local_t2p_l69544_96bd10441d_905)
                                                                                value_908 = value_907
                                                                            value_909 = _Cell(value_908)
                                                                            _stmt_stack[-1].append(value_909)
                                                                            value_910 = _Cell("cloneAndReplaceKey")
                                                                            _stmt_stack[-1].append(value_910)
                                                                            value_911 = _Cell(True)
                                                                            _stmt_stack[-1].append(value_911)
                                                                            value_912 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_761, value_763, value_909, value_910, value_911)
                                                                            _stmt_stack[-1].append(value_912)
                                                                            local_t2p_l69545_31a85d905e_912 = value_912
                                                                            _roots.scopes[-1].append(local_t2p_l69545_31a85d905e_912)
                                                                        with _roots.heap.statement_context:
                                                                            value_914 = local_t2p_l69503_5a4e6a5a55_59.get()
                                                                            _stmt_stack[-1].append(value_914)
                                                                            value_915 = _Cell(value_914)
                                                                            _stmt_stack[-1].append(value_915)
                                                                            value_916 = local_t2p_l69545_31a85d905e_912
                                                                            value_917 = _storage._copy_722c8d56560652(value_916, False)
                                                                            _stmt_stack[-1].append(value_917)
                                                                            value_918 = _Cell(value_917)
                                                                            _stmt_stack[-1].append(value_918)
                                                                            value_919 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_915, value_918)
                                                                        value_920 = local_t2p_l69545_31a85d905e_912
                                                                        value_921 = _storage._copy_722c8d56560652(value_920, False)
                                                                        _stmt_stack[-1].append(value_921)
                                                                        value_922 = value_921
                                                                    value_923 = _roots.keep(value_922)
                                                                value_756 = value_923
                                                            else:
                                                                value_924 = local_t2p_l69537_f90dd6024e_750
                                                                value_925 = _storage._copy_722c8d56560652(value_924, False)
                                                                _stmt_stack[-1].append(value_925)
                                                                value_756 = value_925
                                                            value_926 = _roots.keep(value_756)
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            value_927 = local_t2p_l69500_dc59c6c278_32.get()
                                                            _stmt_stack[-1].append(value_927)
                                                            value_928 = _Cell(value_927)
                                                            _stmt_stack[-1].append(value_928)
                                                            value_929 = _Cell("array")
                                                            _stmt_stack[-1].append(value_929)
                                                            value_930 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_928, value_929)
                                                            _stmt_stack[-1].append(value_930)
                                                            local_t2p_l69546_d5e0cde1b8_930 = value_930
                                                            _roots.scopes[-1].append(local_t2p_l69546_d5e0cde1b8_930)
                                                        with _roots.heap.statement_context:
                                                            value_932 = local_t2p_l69546_d5e0cde1b8_930
                                                            value_933 = _storage._copy_722c8d56560652(value_932, False)
                                                            _stmt_stack[-1].append(value_933)
                                                            value_934 = _Cell(value_933)
                                                            _stmt_stack[-1].append(value_934)
                                                            value_935 = "push"
                                                            value_936 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_935,))
                                                            _stmt_stack[-1].append(value_936)
                                                            value_937 = _Cell(value_936)
                                                            _stmt_stack[-1].append(value_937)
                                                            value_938 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_934, value_937)
                                                            _stmt_stack[-1].append(value_938)
                                                            local_t2p_l69547_217b27b043_938 = value_938
                                                            _roots.scopes[-1].append(local_t2p_l69547_217b27b043_938)
                                                        with _roots.heap.statement_context:
                                                            value_940 = local_t2p_l69546_d5e0cde1b8_930
                                                            value_941 = _storage._copy_722c8d56560652(value_940, False)
                                                            _stmt_stack[-1].append(value_941)
                                                            value_942 = _Cell(value_941)
                                                            _stmt_stack[-1].append(value_942)
                                                            value_943 = local_t2p_l69547_217b27b043_938
                                                            value_944 = _storage._copy_722c8d56560652(value_943, False)
                                                            _stmt_stack[-1].append(value_944)
                                                            value_945 = _Cell(value_944)
                                                            _stmt_stack[-1].append(value_945)
                                                            value_946 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_942, value_945)
                                                            _stmt_stack[-1].append(value_946)
                                                            local_t2p_l69548_552de72747_946 = value_946
                                                            _roots.scopes[-1].append(local_t2p_l69548_552de72747_946)
                                                        value_948 = local_t2p_l69548_552de72747_946
                                                        value_949 = _storage._copy_722c8d56560652(value_948, False)
                                                        _stmt_stack[-1].append(value_949)
                                                        value_950 = _Cell(value_949)
                                                        _stmt_stack[-1].append(value_950)
                                                        value_951 = local_t2p_l69546_d5e0cde1b8_930
                                                        value_952 = _storage._copy_722c8d56560652(value_951, False)
                                                        _stmt_stack[-1].append(value_952)
                                                        value_953 = _Cell(value_952)
                                                        _stmt_stack[-1].append(value_953)
                                                        value_954 = local_t2p_l69547_217b27b043_938
                                                        value_955 = _storage._copy_722c8d56560652(value_954, False)
                                                        _stmt_stack[-1].append(value_955)
                                                        value_956 = _Cell(value_955)
                                                        _stmt_stack[-1].append(value_956)
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_957 = local_t2p_l69503_5a4e6a5a55_59.get()
                                                                _stmt_stack[-1].append(value_957)
                                                                value_958 = _Cell(value_957)
                                                                _stmt_stack[-1].append(value_958)
                                                                value_959 = _Cell("callback")
                                                                _stmt_stack[-1].append(value_959)
                                                                value_960 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_958, value_959)
                                                                _stmt_stack[-1].append(value_960)
                                                                value_961 = _Cell(value_960)
                                                                _stmt_stack[-1].append(value_961)
                                                                value_962 = _roots.keep(_Vector([value_961], 1))
                                                                local_t2p_l69549_a68d5b7d00_962 = _roots.bind(_Cell(value_962))
                                                            value_964 = _roots.keep(local_t2p_l69549_a68d5b7d00_962)
                                                            value_965 = value_964
                                                        value_966 = _Cell(value_965)
                                                        _stmt_stack[-1].append(value_966)
                                                        value_967 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_950, value_953, value_956, value_966)
                                                        _stmt_stack[-1].append(value_967)
                                                        value_968 = value_967
                                                    value_969 = _roots.keep(value_968)
                                                return value_969
                                            value_970 = _roots.keep(value_730())
                                            value_729 = value_970
                                        else:
                                            value_971 = local_t2p_l69535_195dc3aa42_723
                                            value_972 = _storage._copy_722c8d56560652(value_971, False)
                                            _stmt_stack[-1].append(value_972)
                                            value_729 = value_972
                                        value_973 = _roots.keep(value_729)
                                    value_568 = value_973
                            value_974 = 1.0
                            value_975 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_974,))
                            _stmt_stack[-1].append(value_975)
                            value_976 = value_975
                        raise _Return(value_976)
                else:
                    pass
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    with _roots.heap.scope_context:
                        try:
                            value_977 = 0.0
                            value_978 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_977,))
                            local_t2p_l69550_e4004dc2bb_978 = value_978
                            _roots.scopes[-1].append(local_t2p_l69550_e4004dc2bb_978)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_980 = local_t2p_l69505_fc226e4be4_77.get()
                            _stmt_stack[-1].append(value_980)
                            value_981 = _Cell(value_980)
                            _stmt_stack[-1].append(value_981)
                            value_982 = local_t2p_l69550_e4004dc2bb_978
                            value_983 = _storage._copy_722c8d56560652(value_982, False)
                            _stmt_stack[-1].append(value_983)
                            value_984 = _Cell(value_983)
                            _stmt_stack[-1].append(value_984)
                            value_985 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_981, value_984)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_986 = local_t2p_l69550_e4004dc2bb_978
                        value_987 = _storage._copy_722c8d56560652(value_986, False)
                        _stmt_stack[-1].append(value_987)
                        value_988 = value_987
                    value_989 = _roots.keep(value_988)
            except (_Return, _Thrown) as _stmt_error:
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
                value_990 = local_t2p_l69506_c30c5775fa_86.get()
                _stmt_stack[-1].append(value_990)
                value_991 = _Cell(value_990)
                _stmt_stack[-1].append(value_991)
                value_992 = ""
                value_993 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_992,))
                _stmt_stack[-1].append(value_993)
                value_994 = _Cell(value_993)
                _stmt_stack[-1].append(value_994)
                value_995 = local_t2p_l69502_8958c2bb2d_50.get()
                _stmt_stack[-1].append(value_995)
                value_996 = _Cell(value_995)
                _stmt_stack[-1].append(value_996)
                value_997 = _Cell("nameSoFar")
                _stmt_stack[-1].append(value_997)
                value_998 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_996, value_997)
                _stmt_stack[-1].append(value_998)
                value_999 = _Cell(value_998)
                _stmt_stack[-1].append(value_999)
                value_1000 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_994, value_999)
                value_1001 = value_1000
                value_1002 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_1001,))
                _stmt_stack[-1].append(value_1002)
                value_1003 = _Cell(value_1002)
                _stmt_stack[-1].append(value_1003)
                value_1004 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_1003)
                if value_1004:
                    value_1006 = "."
                    value_1007 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1006,))
                    _stmt_stack[-1].append(value_1007)
                    value_1005 = value_1007
                else:
                    value_1008 = local_t2p_l69502_8958c2bb2d_50.get()
                    _stmt_stack[-1].append(value_1008)
                    value_1009 = _Cell(value_1008)
                    _stmt_stack[-1].append(value_1009)
                    value_1010 = _Cell("nameSoFar")
                    _stmt_stack[-1].append(value_1010)
                    value_1011 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_1009, value_1010)
                    _stmt_stack[-1].append(value_1011)
                    value_1012 = _Cell(value_1011)
                    _stmt_stack[-1].append(value_1012)
                    value_1013 = ":"
                    value_1014 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1013,))
                    _stmt_stack[-1].append(value_1014)
                    value_1015 = _Cell(value_1014)
                    _stmt_stack[-1].append(value_1015)
                    value_1016 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_1012, value_1015)
                    _stmt_stack[-1].append(value_1016)
                    value_1005 = value_1016
                value_1017 = _Cell(value_1005)
                _stmt_stack[-1].append(value_1017)
                value_1018 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_991, value_1017)
            except (_Return, _Thrown) as _stmt_error:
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
                value_1019 = local_t2p_l69484_717bfe2865_5.get()
                _stmt_stack[-1].append(value_1019)
                value_1020 = _Cell(value_1019)
                _stmt_stack[-1].append(value_1020)
                value_1021 = _Cell("isArrayImpl")
                _stmt_stack[-1].append(value_1021)
                value_1022 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_1020, value_1021)
                _stmt_stack[-1].append(value_1022)
                value_1023 = _Cell(value_1022)
                _stmt_stack[-1].append(value_1023)
                value_1024 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_1024)
                value_1025 = _Cell(value_1024)
                _stmt_stack[-1].append(value_1025)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_1026 = local_t2p_l69499_1483ff2d70_23.get()
                        _stmt_stack[-1].append(value_1026)
                        value_1027 = _Cell(value_1026)
                        _stmt_stack[-1].append(value_1027)
                        value_1028 = _Cell("children")
                        _stmt_stack[-1].append(value_1028)
                        value_1029 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_1027, value_1028)
                        _stmt_stack[-1].append(value_1029)
                        value_1030 = _Cell(value_1029)
                        _stmt_stack[-1].append(value_1030)
                        value_1031 = _roots.keep(_Vector([value_1030], 1))
                        local_t2p_l69551_35e46153e2_1031 = _roots.bind(_Cell(value_1031))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_1033 = _roots.keep(local_t2p_l69551_35e46153e2_1031)
                    value_1034 = value_1033
                value_1035 = _Cell(value_1034)
                _stmt_stack[-1].append(value_1035)
                value_1036 = _Cell("isArrayImpl")
                _stmt_stack[-1].append(value_1036)
                value_1037 = _Cell(True)
                _stmt_stack[-1].append(value_1037)
                value_1038 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_1023, value_1025, value_1035, value_1036, value_1037)
                _stmt_stack[-1].append(value_1038)
                value_1039 = _Cell(value_1038)
                _stmt_stack[-1].append(value_1039)
                value_1040 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_1039)
                if value_1040:
                    with _roots.heap.statement_context:
                        _stmt_stack.append([])
                        try:
                            value_1041 = local_t2p_l69507_ffdc2e4180_95.get()
                            _stmt_stack[-1].append(value_1041)
                            value_1042 = _Cell(value_1041)
                            _stmt_stack[-1].append(value_1042)
                            value_1043 = 0.0
                            value_1044 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_1043,))
                            _stmt_stack[-1].append(value_1044)
                            value_1045 = _Cell(value_1044)
                            _stmt_stack[-1].append(value_1045)
                            value_1046 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_1042, value_1045)
                        except (_Return, _Thrown) as _stmt_error:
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
                                    value_1047 = local_t2p_l69507_ffdc2e4180_95.get()
                                    _stmt_stack[-1].append(value_1047)
                                    value_1048 = _Cell(value_1047)
                                    _stmt_stack[-1].append(value_1048)
                                    value_1049 = _Cell("i")
                                    _stmt_stack[-1].append(value_1049)
                                    value_1050 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_1048, value_1049)
                                    _stmt_stack[-1].append(value_1050)
                                    value_1051 = _Cell(value_1050)
                                    _stmt_stack[-1].append(value_1051)
                                    value_1052 = local_t2p_l69499_1483ff2d70_23.get()
                                    _stmt_stack[-1].append(value_1052)
                                    value_1053 = _Cell(value_1052)
                                    _stmt_stack[-1].append(value_1053)
                                    value_1054 = _Cell("children")
                                    _stmt_stack[-1].append(value_1054)
                                    value_1055 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_1053, value_1054)
                                    _stmt_stack[-1].append(value_1055)
                                    value_1056 = _Cell(value_1055)
                                    _stmt_stack[-1].append(value_1056)
                                    value_1057 = _Cell("length")
                                    _stmt_stack[-1].append(value_1057)
                                    value_1058 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_1056, value_1057)
                                    _stmt_stack[-1].append(value_1058)
                                    value_1059 = _Cell(value_1058)
                                    _stmt_stack[-1].append(value_1059)
                                    value_1060 = _Cell("Lt")
                                    _stmt_stack[-1].append(value_1060)
                                    value_1061 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsRelational_371362____bcab9ade95(state, value_1051, value_1059, value_1060)
                                    value_1062 = value_1061
                                    value_1063 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_1062,))
                                    _stmt_stack[-1].append(value_1063)
                                    value_1064 = _Cell(value_1063)
                                    _stmt_stack[-1].append(value_1064)
                                    value_1065 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_1064)
                                    value_1066 = value_1065
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                if not value_1066:
                                    break
                                try:
                                    with _roots.heap.statement_context:
                                        def value_1067():
                                            with _roots.heap.scope_context:
                                                with _roots.heap.statement_context:
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_1068 = local_t2p_l69499_1483ff2d70_23.get()
                                                                _stmt_stack[-1].append(value_1068)
                                                                value_1069 = _Cell(value_1068)
                                                                _stmt_stack[-1].append(value_1069)
                                                                value_1070 = _Cell("children")
                                                                _stmt_stack[-1].append(value_1070)
                                                                value_1071 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_1069, value_1070)
                                                                _stmt_stack[-1].append(value_1071)
                                                                value_1072 = _Cell(value_1071)
                                                                _stmt_stack[-1].append(value_1072)
                                                                value_1073 = local_t2p_l69507_ffdc2e4180_95.get()
                                                                _stmt_stack[-1].append(value_1073)
                                                                value_1074 = _Cell(value_1073)
                                                                _stmt_stack[-1].append(value_1074)
                                                                value_1075 = _Cell("i")
                                                                _stmt_stack[-1].append(value_1075)
                                                                value_1076 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_1074, value_1075)
                                                                _stmt_stack[-1].append(value_1076)
                                                                value_1077 = _Cell(value_1076)
                                                                _stmt_stack[-1].append(value_1077)
                                                                value_1078 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_1072, value_1077)
                                                                _stmt_stack[-1].append(value_1078)
                                                                local_t2p_l69552_7f54e3b77a_1078 = value_1078
                                                                _roots.scopes[-1].append(local_t2p_l69552_7f54e3b77a_1078)
                                                            with _roots.heap.statement_context:
                                                                value_1080 = local_t2p_l69502_8958c2bb2d_50.get()
                                                                _stmt_stack[-1].append(value_1080)
                                                                value_1081 = _Cell(value_1080)
                                                                _stmt_stack[-1].append(value_1081)
                                                                value_1082 = local_t2p_l69552_7f54e3b77a_1078
                                                                value_1083 = _storage._copy_722c8d56560652(value_1082, False)
                                                                _stmt_stack[-1].append(value_1083)
                                                                value_1084 = _Cell(value_1083)
                                                                _stmt_stack[-1].append(value_1084)
                                                                value_1085 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_1081, value_1084)
                                                            value_1086 = local_t2p_l69552_7f54e3b77a_1078
                                                            value_1087 = _storage._copy_722c8d56560652(value_1086, False)
                                                            _stmt_stack[-1].append(value_1087)
                                                            value_1088 = value_1087
                                                        value_1089 = _roots.keep(value_1088)
                                                with _roots.heap.statement_context:
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_1090 = local_t2p_l69506_c30c5775fa_86.get()
                                                                _stmt_stack[-1].append(value_1090)
                                                                value_1091 = _Cell(value_1090)
                                                                _stmt_stack[-1].append(value_1091)
                                                                value_1092 = _Cell("nextNamePrefix")
                                                                _stmt_stack[-1].append(value_1092)
                                                                value_1093 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_1091, value_1092)
                                                                _stmt_stack[-1].append(value_1093)
                                                                value_1094 = _Cell(value_1093)
                                                                _stmt_stack[-1].append(value_1094)
                                                                value_1095 = local_t2p_l69483_eef833e770_4.get()
                                                                _stmt_stack[-1].append(value_1095)
                                                                value_1096 = _Cell(value_1095)
                                                                _stmt_stack[-1].append(value_1096)
                                                                value_1097 = _Cell("getElementKey")
                                                                _stmt_stack[-1].append(value_1097)
                                                                value_1098 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_1096, value_1097)
                                                                _stmt_stack[-1].append(value_1098)
                                                                value_1099 = _Cell(value_1098)
                                                                _stmt_stack[-1].append(value_1099)
                                                                value_1100 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                                _stmt_stack[-1].append(value_1100)
                                                                value_1101 = _Cell(value_1100)
                                                                _stmt_stack[-1].append(value_1101)
                                                                with _roots.heap.scope_context:
                                                                    with _roots.heap.statement_context:
                                                                        value_1102 = local_t2p_l69502_8958c2bb2d_50.get()
                                                                        _stmt_stack[-1].append(value_1102)
                                                                        value_1103 = _Cell(value_1102)
                                                                        _stmt_stack[-1].append(value_1103)
                                                                        value_1104 = _Cell("nameSoFar")
                                                                        _stmt_stack[-1].append(value_1104)
                                                                        value_1105 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_1103, value_1104)
                                                                        _stmt_stack[-1].append(value_1105)
                                                                        value_1106 = _Cell(value_1105)
                                                                        _stmt_stack[-1].append(value_1106)
                                                                        value_1107 = local_t2p_l69507_ffdc2e4180_95.get()
                                                                        _stmt_stack[-1].append(value_1107)
                                                                        value_1108 = _Cell(value_1107)
                                                                        _stmt_stack[-1].append(value_1108)
                                                                        value_1109 = _Cell("i")
                                                                        _stmt_stack[-1].append(value_1109)
                                                                        value_1110 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_1108, value_1109)
                                                                        _stmt_stack[-1].append(value_1110)
                                                                        value_1111 = _Cell(value_1110)
                                                                        _stmt_stack[-1].append(value_1111)
                                                                        value_1112 = _roots.keep(_Vector([value_1106, value_1111], 2))
                                                                        local_t2p_l69553_9ffd76ed6d_1112 = _roots.bind(_Cell(value_1112))
                                                                    value_1114 = _roots.keep(local_t2p_l69553_9ffd76ed6d_1112)
                                                                    value_1115 = value_1114
                                                                value_1116 = _Cell(value_1115)
                                                                _stmt_stack[-1].append(value_1116)
                                                                value_1117 = _Cell("getElementKey")
                                                                _stmt_stack[-1].append(value_1117)
                                                                value_1118 = _Cell(True)
                                                                _stmt_stack[-1].append(value_1118)
                                                                value_1119 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_1099, value_1101, value_1116, value_1117, value_1118)
                                                                _stmt_stack[-1].append(value_1119)
                                                                value_1120 = _Cell(value_1119)
                                                                _stmt_stack[-1].append(value_1120)
                                                                value_1121 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_1094, value_1120)
                                                                _stmt_stack[-1].append(value_1121)
                                                                local_t2p_l69554_7627a9ab65_1121 = value_1121
                                                                _roots.scopes[-1].append(local_t2p_l69554_7627a9ab65_1121)
                                                            with _roots.heap.statement_context:
                                                                value_1123 = local_t2p_l69504_475e36d13f_68.get()
                                                                _stmt_stack[-1].append(value_1123)
                                                                value_1124 = _Cell(value_1123)
                                                                _stmt_stack[-1].append(value_1124)
                                                                value_1125 = local_t2p_l69554_7627a9ab65_1121
                                                                value_1126 = _storage._copy_722c8d56560652(value_1125, False)
                                                                _stmt_stack[-1].append(value_1126)
                                                                value_1127 = _Cell(value_1126)
                                                                _stmt_stack[-1].append(value_1127)
                                                                value_1128 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_1124, value_1127)
                                                            value_1129 = local_t2p_l69554_7627a9ab65_1121
                                                            value_1130 = _storage._copy_722c8d56560652(value_1129, False)
                                                            _stmt_stack[-1].append(value_1130)
                                                            value_1131 = value_1130
                                                        value_1132 = _roots.keep(value_1131)
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            value_1133 = local_t2p_l69505_fc226e4be4_77.get()
                                                            _stmt_stack[-1].append(value_1133)
                                                            value_1134 = _Cell(value_1133)
                                                            _stmt_stack[-1].append(value_1134)
                                                            value_1135 = _Cell("invokeCallback")
                                                            _stmt_stack[-1].append(value_1135)
                                                            value_1136 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_1134, value_1135)
                                                            _stmt_stack[-1].append(value_1136)
                                                            local_t2p_l69555_faec3e8c42_1136 = value_1136
                                                            _roots.scopes[-1].append(local_t2p_l69555_faec3e8c42_1136)
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_1138 = local_t2p_l69555_faec3e8c42_1136
                                                                value_1139 = _storage._copy_722c8d56560652(value_1138, False)
                                                                _stmt_stack[-1].append(value_1139)
                                                                value_1140 = _Cell(value_1139)
                                                                _stmt_stack[-1].append(value_1140)
                                                                value_1141 = local_t2p_l69482_ef744849cb_3.get()
                                                                _stmt_stack[-1].append(value_1141)
                                                                value_1142 = _Cell(value_1141)
                                                                _stmt_stack[-1].append(value_1142)
                                                                value_1143 = _Cell("mapIntoArray")
                                                                _stmt_stack[-1].append(value_1143)
                                                                value_1144 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_1142, value_1143)
                                                                _stmt_stack[-1].append(value_1144)
                                                                value_1145 = _Cell(value_1144)
                                                                _stmt_stack[-1].append(value_1145)
                                                                value_1146 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                                _stmt_stack[-1].append(value_1146)
                                                                value_1147 = _Cell(value_1146)
                                                                _stmt_stack[-1].append(value_1147)
                                                                with _roots.heap.scope_context:
                                                                    with _roots.heap.statement_context:
                                                                        value_1148 = local_t2p_l69502_8958c2bb2d_50.get()
                                                                        _stmt_stack[-1].append(value_1148)
                                                                        value_1149 = _Cell(value_1148)
                                                                        _stmt_stack[-1].append(value_1149)
                                                                        value_1150 = _Cell("nameSoFar")
                                                                        _stmt_stack[-1].append(value_1150)
                                                                        value_1151 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_1149, value_1150)
                                                                        _stmt_stack[-1].append(value_1151)
                                                                        value_1152 = _Cell(value_1151)
                                                                        _stmt_stack[-1].append(value_1152)
                                                                        value_1153 = local_t2p_l69500_dc59c6c278_32.get()
                                                                        _stmt_stack[-1].append(value_1153)
                                                                        value_1154 = _Cell(value_1153)
                                                                        _stmt_stack[-1].append(value_1154)
                                                                        value_1155 = _Cell("array")
                                                                        _stmt_stack[-1].append(value_1155)
                                                                        value_1156 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_1154, value_1155)
                                                                        _stmt_stack[-1].append(value_1156)
                                                                        value_1157 = _Cell(value_1156)
                                                                        _stmt_stack[-1].append(value_1157)
                                                                        value_1158 = local_t2p_l69501_28ac121d6a_41.get()
                                                                        _stmt_stack[-1].append(value_1158)
                                                                        value_1159 = _Cell(value_1158)
                                                                        _stmt_stack[-1].append(value_1159)
                                                                        value_1160 = _Cell("escapedPrefix")
                                                                        _stmt_stack[-1].append(value_1160)
                                                                        value_1161 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_1159, value_1160)
                                                                        _stmt_stack[-1].append(value_1161)
                                                                        value_1162 = _Cell(value_1161)
                                                                        _stmt_stack[-1].append(value_1162)
                                                                        value_1163 = local_t2p_l69504_475e36d13f_68.get()
                                                                        _stmt_stack[-1].append(value_1163)
                                                                        value_1164 = _Cell(value_1163)
                                                                        _stmt_stack[-1].append(value_1164)
                                                                        value_1165 = _Cell("type")
                                                                        _stmt_stack[-1].append(value_1165)
                                                                        value_1166 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_1164, value_1165)
                                                                        _stmt_stack[-1].append(value_1166)
                                                                        value_1167 = _Cell(value_1166)
                                                                        _stmt_stack[-1].append(value_1167)
                                                                        value_1168 = local_t2p_l69503_5a4e6a5a55_59.get()
                                                                        _stmt_stack[-1].append(value_1168)
                                                                        value_1169 = _Cell(value_1168)
                                                                        _stmt_stack[-1].append(value_1169)
                                                                        value_1170 = _Cell("callback")
                                                                        _stmt_stack[-1].append(value_1170)
                                                                        value_1171 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_1169, value_1170)
                                                                        _stmt_stack[-1].append(value_1171)
                                                                        value_1172 = _Cell(value_1171)
                                                                        _stmt_stack[-1].append(value_1172)
                                                                        value_1173 = _roots.keep(_Vector([value_1152, value_1157, value_1162, value_1167, value_1172], 5))
                                                                        local_t2p_l69556_a57157031c_1173 = _roots.bind(_Cell(value_1173))
                                                                    value_1175 = _roots.keep(local_t2p_l69556_a57157031c_1173)
                                                                    value_1176 = value_1175
                                                                value_1177 = _Cell(value_1176)
                                                                _stmt_stack[-1].append(value_1177)
                                                                value_1178 = _Cell("mapIntoArray")
                                                                _stmt_stack[-1].append(value_1178)
                                                                value_1179 = _Cell(True)
                                                                _stmt_stack[-1].append(value_1179)
                                                                value_1180 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_1145, value_1147, value_1177, value_1178, value_1179)
                                                                _stmt_stack[-1].append(value_1180)
                                                                value_1181 = _Cell(value_1180)
                                                                _stmt_stack[-1].append(value_1181)
                                                                value_1182 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_1140, value_1181)
                                                                _stmt_stack[-1].append(value_1182)
                                                                local_t2p_l69557_f9ef816481_1182 = value_1182
                                                                _roots.scopes[-1].append(local_t2p_l69557_f9ef816481_1182)
                                                            with _roots.heap.statement_context:
                                                                value_1184 = local_t2p_l69505_fc226e4be4_77.get()
                                                                _stmt_stack[-1].append(value_1184)
                                                                value_1185 = _Cell(value_1184)
                                                                _stmt_stack[-1].append(value_1185)
                                                                value_1186 = local_t2p_l69557_f9ef816481_1182
                                                                value_1187 = _storage._copy_722c8d56560652(value_1186, False)
                                                                _stmt_stack[-1].append(value_1187)
                                                                value_1188 = _Cell(value_1187)
                                                                _stmt_stack[-1].append(value_1188)
                                                                value_1189 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_1185, value_1188)
                                                            value_1190 = local_t2p_l69557_f9ef816481_1182
                                                            value_1191 = _storage._copy_722c8d56560652(value_1190, False)
                                                            _stmt_stack[-1].append(value_1191)
                                                            value_1192 = value_1191
                                                        value_1193 = _roots.keep(value_1192)
                                                    value_1194 = _roots.keep(value_1193)
                                                value_1195 = _roots.keep(value_1194)
                                            return value_1195
                                        value_1196 = _roots.keep(value_1067())
                                except _Continue:
                                    pass
                                except _Break:
                                    break
                                try:
                                    _stmt_stack.append([])
                                    try:
                                        def value_1197():
                                            with _roots.heap.scope_context:
                                                _stmt_stack.append([])
                                                try:
                                                    value_1198 = local_t2p_l69507_ffdc2e4180_95.get()
                                                    _stmt_stack[-1].append(value_1198)
                                                    value_1199 = _Cell(value_1198)
                                                    _stmt_stack[-1].append(value_1199)
                                                    value_1200 = _Cell("i")
                                                    _stmt_stack[-1].append(value_1200)
                                                    value_1201 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_1199, value_1200)
                                                    _stmt_stack[-1].append(value_1201)
                                                    value_1202 = _Cell(value_1201)
                                                    _stmt_stack[-1].append(value_1202)
                                                    value_1203 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsToNumeric_156369____e775d3e885(state, value_1202)
                                                    _stmt_stack[-1].append(value_1203)
                                                    local_t2p_l69558_229cd21dd6_1203 = value_1203
                                                    _roots.scopes[-1].append(local_t2p_l69558_229cd21dd6_1203)
                                                except (_Return, _Thrown) as _stmt_error:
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
                                                    value_1205 = local_t2p_l69558_229cd21dd6_1203
                                                    value_1206 = _storage._copy_722c8d56560652(value_1205, False)
                                                    _stmt_stack[-1].append(value_1206)
                                                    value_1207 = _Cell(value_1206)
                                                    _stmt_stack[-1].append(value_1207)
                                                    value_1208 = _Cell(1.0)
                                                    _stmt_stack[-1].append(value_1208)
                                                    value_1209 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNumericStep_157564____6ce8b6abcb(state, value_1207, value_1208)
                                                    _stmt_stack[-1].append(value_1209)
                                                    local_t2p_l69559_ff345abc85_1209 = value_1209
                                                    _roots.scopes[-1].append(local_t2p_l69559_ff345abc85_1209)
                                                except (_Return, _Thrown) as _stmt_error:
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
                                                    value_1211 = local_t2p_l69507_ffdc2e4180_95.get()
                                                    _stmt_stack[-1].append(value_1211)
                                                    value_1212 = _Cell(value_1211)
                                                    _stmt_stack[-1].append(value_1212)
                                                    value_1213 = local_t2p_l69559_ff345abc85_1209
                                                    value_1214 = _storage._copy_722c8d56560652(value_1213, False)
                                                    _stmt_stack[-1].append(value_1214)
                                                    value_1215 = _Cell(value_1214)
                                                    _stmt_stack[-1].append(value_1215)
                                                    value_1216 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_1212, value_1215)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_1217 = local_t2p_l69558_229cd21dd6_1203
                                                value_1218 = _storage._copy_722c8d56560652(value_1217, False)
                                                _stmt_stack[-1].append(value_1218)
                                                value_1219 = value_1218
                                            return value_1219
                                        value_1220 = _roots.keep(value_1197())
                                    except (_Return, _Thrown) as _stmt_error:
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
                else:
                    with _roots.heap.statement_context:
                        with _roots.heap.scope_context:
                            with _roots.heap.statement_context:
                                with _roots.heap.scope_context:
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_1221 = local_t2p_l69488_77e2039952_9.get()
                                            _stmt_stack[-1].append(value_1221)
                                            value_1222 = _Cell(value_1221)
                                            _stmt_stack[-1].append(value_1222)
                                            value_1223 = _Cell("getIteratorFn")
                                            _stmt_stack[-1].append(value_1223)
                                            value_1224 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_1222, value_1223)
                                            _stmt_stack[-1].append(value_1224)
                                            value_1225 = _Cell(value_1224)
                                            _stmt_stack[-1].append(value_1225)
                                            value_1226 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                            _stmt_stack[-1].append(value_1226)
                                            value_1227 = _Cell(value_1226)
                                            _stmt_stack[-1].append(value_1227)
                                            def value_1228():
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_1229 = local_t2p_l69499_1483ff2d70_23.get()
                                                        _stmt_stack[-1].append(value_1229)
                                                        value_1230 = _Cell(value_1229)
                                                        _stmt_stack[-1].append(value_1230)
                                                        value_1231 = _Cell("children")
                                                        _stmt_stack[-1].append(value_1231)
                                                        value_1232 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_1230, value_1231)
                                                        _stmt_stack[-1].append(value_1232)
                                                        value_1233 = _Cell(value_1232)
                                                        _stmt_stack[-1].append(value_1233)
                                                        value_1234 = _roots.keep(_Vector([value_1233], 1))
                                                        local_t2p_l69560_503a56b00a_1234 = _roots.bind(_Cell(value_1234))
                                                    value_1236 = _roots.keep(local_t2p_l69560_503a56b00a_1234)
                                                    value_1237 = value_1236
                                                return value_1237
                                            value_1238 = _roots.keep(value_1228())
                                            value_1239 = _Cell(value_1238)
                                            _stmt_stack[-1].append(value_1239)
                                            value_1240 = _Cell("getIteratorFn")
                                            _stmt_stack[-1].append(value_1240)
                                            value_1241 = _Cell(True)
                                            _stmt_stack[-1].append(value_1241)
                                            value_1242 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_1225, value_1227, value_1239, value_1240, value_1241)
                                            _stmt_stack[-1].append(value_1242)
                                            local_t2p_l69561_3dd18a9528_1242 = value_1242
                                            _roots.scopes[-1].append(local_t2p_l69561_3dd18a9528_1242)
                                        _stmt_stack.append([])
                                        try:
                                            value_1244 = local_t2p_l69507_ffdc2e4180_95.get()
                                            _stmt_stack[-1].append(value_1244)
                                            value_1245 = _Cell(value_1244)
                                            _stmt_stack[-1].append(value_1245)
                                            value_1246 = local_t2p_l69561_3dd18a9528_1242
                                            value_1247 = _storage._copy_722c8d56560652(value_1246, False)
                                            _stmt_stack[-1].append(value_1247)
                                            value_1248 = _Cell(value_1247)
                                            _stmt_stack[-1].append(value_1248)
                                            value_1249 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_1245, value_1248)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_1250 = local_t2p_l69561_3dd18a9528_1242
                                        value_1251 = _storage._copy_722c8d56560652(value_1250, False)
                                        _stmt_stack[-1].append(value_1251)
                                        value_1252 = value_1251
                                    value_1253 = _roots.keep(value_1252)
                            value_1254 = "function"
                            value_1255 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1254,))
                            _stmt_stack[-1].append(value_1255)
                            value_1256 = _Cell(value_1255)
                            _stmt_stack[-1].append(value_1256)
                            value_1257 = local_t2p_l69507_ffdc2e4180_95.get()
                            _stmt_stack[-1].append(value_1257)
                            value_1258 = _Cell(value_1257)
                            _stmt_stack[-1].append(value_1258)
                            value_1259 = _Cell("i")
                            _stmt_stack[-1].append(value_1259)
                            value_1260 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_1258, value_1259)
                            _stmt_stack[-1].append(value_1260)
                            value_1261 = _Cell(value_1260)
                            _stmt_stack[-1].append(value_1261)
                            value_1262 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTypeof_133334____fcc7812e26(state, value_1261)
                            value_1263 = value_1262
                            value_1264 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1263,))
                            _stmt_stack[-1].append(value_1264)
                            value_1265 = _Cell(value_1264)
                            _stmt_stack[-1].append(value_1265)
                            value_1266 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_1256, value_1265)
                            value_1267 = value_1266
                            value_1268 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_1267,))
                            _stmt_stack[-1].append(value_1268)
                            value_1269 = value_1268
                        value_1270 = _Cell(value_1269)
                        _stmt_stack[-1].append(value_1270)
                        value_1271 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_1270)
                        if value_1271:
                            with _roots.heap.statement_context:
                                with _roots.heap.statement_context:
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            def value_1272():
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.statement_context:
                                                                    value_1273 = local_t2p_l69507_ffdc2e4180_95.get()
                                                                    _stmt_stack[-1].append(value_1273)
                                                                    value_1274 = _Cell(value_1273)
                                                                    _stmt_stack[-1].append(value_1274)
                                                                    value_1275 = _Cell("i")
                                                                    _stmt_stack[-1].append(value_1275)
                                                                    value_1276 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_1274, value_1275)
                                                                    _stmt_stack[-1].append(value_1276)
                                                                    local_t2p_l69562_ac1b891185_1276 = value_1276
                                                                    _roots.scopes[-1].append(local_t2p_l69562_ac1b891185_1276)
                                                                with _roots.heap.statement_context:
                                                                    value_1278 = local_t2p_l69562_ac1b891185_1276
                                                                    value_1279 = _storage._copy_722c8d56560652(value_1278, False)
                                                                    _stmt_stack[-1].append(value_1279)
                                                                    value_1280 = _Cell(value_1279)
                                                                    _stmt_stack[-1].append(value_1280)
                                                                    value_1281 = "call"
                                                                    value_1282 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1281,))
                                                                    _stmt_stack[-1].append(value_1282)
                                                                    value_1283 = _Cell(value_1282)
                                                                    _stmt_stack[-1].append(value_1283)
                                                                    value_1284 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_1280, value_1283)
                                                                    _stmt_stack[-1].append(value_1284)
                                                                    local_t2p_l69563_6618118d00_1284 = value_1284
                                                                    _roots.scopes[-1].append(local_t2p_l69563_6618118d00_1284)
                                                                with _roots.heap.statement_context:
                                                                    value_1286 = local_t2p_l69562_ac1b891185_1276
                                                                    value_1287 = _storage._copy_722c8d56560652(value_1286, False)
                                                                    _stmt_stack[-1].append(value_1287)
                                                                    value_1288 = _Cell(value_1287)
                                                                    _stmt_stack[-1].append(value_1288)
                                                                    value_1289 = local_t2p_l69563_6618118d00_1284
                                                                    value_1290 = _storage._copy_722c8d56560652(value_1289, False)
                                                                    _stmt_stack[-1].append(value_1290)
                                                                    value_1291 = _Cell(value_1290)
                                                                    _stmt_stack[-1].append(value_1291)
                                                                    value_1292 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_1288, value_1291)
                                                                    _stmt_stack[-1].append(value_1292)
                                                                    local_t2p_l69564_99f0130df7_1292 = value_1292
                                                                    _roots.scopes[-1].append(local_t2p_l69564_99f0130df7_1292)
                                                                value_1294 = local_t2p_l69564_99f0130df7_1292
                                                                value_1295 = _storage._copy_722c8d56560652(value_1294, False)
                                                                _stmt_stack[-1].append(value_1295)
                                                                value_1296 = _Cell(value_1295)
                                                                _stmt_stack[-1].append(value_1296)
                                                                value_1297 = local_t2p_l69562_ac1b891185_1276
                                                                value_1298 = _storage._copy_722c8d56560652(value_1297, False)
                                                                _stmt_stack[-1].append(value_1298)
                                                                value_1299 = _Cell(value_1298)
                                                                _stmt_stack[-1].append(value_1299)
                                                                value_1300 = local_t2p_l69563_6618118d00_1284
                                                                value_1301 = _storage._copy_722c8d56560652(value_1300, False)
                                                                _stmt_stack[-1].append(value_1301)
                                                                value_1302 = _Cell(value_1301)
                                                                _stmt_stack[-1].append(value_1302)
                                                                with _roots.heap.scope_context:
                                                                    with _roots.heap.statement_context:
                                                                        value_1303 = local_t2p_l69499_1483ff2d70_23.get()
                                                                        _stmt_stack[-1].append(value_1303)
                                                                        value_1304 = _Cell(value_1303)
                                                                        _stmt_stack[-1].append(value_1304)
                                                                        value_1305 = _Cell("children")
                                                                        _stmt_stack[-1].append(value_1305)
                                                                        value_1306 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_1304, value_1305)
                                                                        _stmt_stack[-1].append(value_1306)
                                                                        value_1307 = _Cell(value_1306)
                                                                        _stmt_stack[-1].append(value_1307)
                                                                        value_1308 = _roots.keep(_Vector([value_1307], 1))
                                                                        local_t2p_l69565_1c15f5b226_1308 = _roots.bind(_Cell(value_1308))
                                                                    value_1310 = _roots.keep(local_t2p_l69565_1c15f5b226_1308)
                                                                    value_1311 = value_1310
                                                                value_1312 = _Cell(value_1311)
                                                                _stmt_stack[-1].append(value_1312)
                                                                value_1313 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_1296, value_1299, value_1302, value_1312)
                                                                _stmt_stack[-1].append(value_1313)
                                                                value_1314 = value_1313
                                                            local_t2p_l69566_4aa73c18e8_1314 = value_1314
                                                            _roots.scopes[-1].append(local_t2p_l69566_4aa73c18e8_1314)
                                                        with _roots.heap.statement_context:
                                                            value_1316 = local_t2p_l69499_1483ff2d70_23.get()
                                                            _stmt_stack[-1].append(value_1316)
                                                            value_1317 = _Cell(value_1316)
                                                            _stmt_stack[-1].append(value_1317)
                                                            value_1318 = local_t2p_l69566_4aa73c18e8_1314
                                                            value_1319 = _storage._copy_722c8d56560652(value_1318, False)
                                                            _stmt_stack[-1].append(value_1319)
                                                            value_1320 = _Cell(value_1319)
                                                            _stmt_stack[-1].append(value_1320)
                                                            value_1321 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_1317, value_1320)
                                                        value_1322 = local_t2p_l69566_4aa73c18e8_1314
                                                        value_1323 = _storage._copy_722c8d56560652(value_1322, False)
                                                        _stmt_stack[-1].append(value_1323)
                                                        value_1324 = value_1323
                                                    value_1325 = _roots.keep(value_1324)
                                                return value_1325
                                            value_1326 = _roots.keep(value_1272())
                                        def value_1327():
                                            with _roots.heap.scope_context:
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_1328 = 0.0
                                                        value_1329 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_1328,))
                                                        local_t2p_l69567_300b90d25a_1329 = value_1329
                                                        _roots.scopes[-1].append(local_t2p_l69567_300b90d25a_1329)
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    with _roots.heap.statement_context:
                                                        value_1331 = local_t2p_l69507_ffdc2e4180_95.get()
                                                        _stmt_stack[-1].append(value_1331)
                                                        value_1332 = _Cell(value_1331)
                                                        _stmt_stack[-1].append(value_1332)
                                                        value_1333 = local_t2p_l69567_300b90d25a_1329
                                                        value_1334 = _storage._copy_722c8d56560652(value_1333, False)
                                                        _stmt_stack[-1].append(value_1334)
                                                        value_1335 = _Cell(value_1334)
                                                        _stmt_stack[-1].append(value_1335)
                                                        value_1336 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_1332, value_1335)
                                                    value_1337 = local_t2p_l69567_300b90d25a_1329
                                                    value_1338 = _storage._copy_722c8d56560652(value_1337, False)
                                                    _stmt_stack[-1].append(value_1338)
                                                    value_1339 = value_1338
                                                value_1340 = _roots.keep(value_1339)
                                            return value_1340
                                        value_1341 = _roots.keep(value_1327())
                                        value_1342 = value_1341
                                with _roots.heap.statement_context:
                                    while True:
                                        with _roots.heap.statement_context:
                                            def value_1343():
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.statement_context:
                                                                    value_1344 = local_t2p_l69499_1483ff2d70_23.get()
                                                                    _stmt_stack[-1].append(value_1344)
                                                                    value_1345 = _Cell(value_1344)
                                                                    _stmt_stack[-1].append(value_1345)
                                                                    value_1346 = _Cell("children")
                                                                    _stmt_stack[-1].append(value_1346)
                                                                    value_1347 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_1345, value_1346)
                                                                    _stmt_stack[-1].append(value_1347)
                                                                    local_t2p_l69568_437e2aab7a_1347 = value_1347
                                                                    _roots.scopes[-1].append(local_t2p_l69568_437e2aab7a_1347)
                                                                with _roots.heap.statement_context:
                                                                    value_1349 = local_t2p_l69568_437e2aab7a_1347
                                                                    value_1350 = _storage._copy_722c8d56560652(value_1349, False)
                                                                    _stmt_stack[-1].append(value_1350)
                                                                    value_1351 = _Cell(value_1350)
                                                                    _stmt_stack[-1].append(value_1351)
                                                                    value_1352 = "next"
                                                                    value_1353 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1352,))
                                                                    _stmt_stack[-1].append(value_1353)
                                                                    value_1354 = _Cell(value_1353)
                                                                    _stmt_stack[-1].append(value_1354)
                                                                    value_1355 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_1351, value_1354)
                                                                    _stmt_stack[-1].append(value_1355)
                                                                    local_t2p_l69569_01bbcd1994_1355 = value_1355
                                                                    _roots.scopes[-1].append(local_t2p_l69569_01bbcd1994_1355)
                                                                with _roots.heap.statement_context:
                                                                    value_1357 = local_t2p_l69568_437e2aab7a_1347
                                                                    value_1358 = _storage._copy_722c8d56560652(value_1357, False)
                                                                    _stmt_stack[-1].append(value_1358)
                                                                    value_1359 = _Cell(value_1358)
                                                                    _stmt_stack[-1].append(value_1359)
                                                                    value_1360 = local_t2p_l69569_01bbcd1994_1355
                                                                    value_1361 = _storage._copy_722c8d56560652(value_1360, False)
                                                                    _stmt_stack[-1].append(value_1361)
                                                                    value_1362 = _Cell(value_1361)
                                                                    _stmt_stack[-1].append(value_1362)
                                                                    value_1363 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_1359, value_1362)
                                                                    _stmt_stack[-1].append(value_1363)
                                                                    local_t2p_l69570_77440c8609_1363 = value_1363
                                                                    _roots.scopes[-1].append(local_t2p_l69570_77440c8609_1363)
                                                                value_1365 = local_t2p_l69570_77440c8609_1363
                                                                value_1366 = _storage._copy_722c8d56560652(value_1365, False)
                                                                _stmt_stack[-1].append(value_1366)
                                                                value_1367 = _Cell(value_1366)
                                                                _stmt_stack[-1].append(value_1367)
                                                                value_1368 = local_t2p_l69568_437e2aab7a_1347
                                                                value_1369 = _storage._copy_722c8d56560652(value_1368, False)
                                                                _stmt_stack[-1].append(value_1369)
                                                                value_1370 = _Cell(value_1369)
                                                                _stmt_stack[-1].append(value_1370)
                                                                value_1371 = local_t2p_l69569_01bbcd1994_1355
                                                                value_1372 = _storage._copy_722c8d56560652(value_1371, False)
                                                                _stmt_stack[-1].append(value_1372)
                                                                value_1373 = _Cell(value_1372)
                                                                _stmt_stack[-1].append(value_1373)
                                                                with _roots.heap.scope_context:
                                                                    try:
                                                                        value_1374 = _Vector([], 0)
                                                                        local_t2p_l69571_845dd27d5c_1374 = _roots.bind(_Cell(value_1374))
                                                                    finally:
                                                                        if _stmt_heap.tables:
                                                                            _stmt_heap.work += 1
                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                _stmt_heap.collect()
                                                                    value_1376 = _roots.keep(local_t2p_l69571_845dd27d5c_1374)
                                                                    value_1377 = value_1376
                                                                value_1378 = _Cell(value_1377)
                                                                _stmt_stack[-1].append(value_1378)
                                                                value_1379 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_1367, value_1370, value_1373, value_1378)
                                                                _stmt_stack[-1].append(value_1379)
                                                                value_1380 = value_1379
                                                            local_t2p_l69572_f3bddfe1b4_1380 = value_1380
                                                            _roots.scopes[-1].append(local_t2p_l69572_f3bddfe1b4_1380)
                                                        with _roots.heap.statement_context:
                                                            value_1382 = local_t2p_l69502_8958c2bb2d_50.get()
                                                            _stmt_stack[-1].append(value_1382)
                                                            value_1383 = _Cell(value_1382)
                                                            _stmt_stack[-1].append(value_1383)
                                                            value_1384 = local_t2p_l69572_f3bddfe1b4_1380
                                                            value_1385 = _storage._copy_722c8d56560652(value_1384, False)
                                                            _stmt_stack[-1].append(value_1385)
                                                            value_1386 = _Cell(value_1385)
                                                            _stmt_stack[-1].append(value_1386)
                                                            value_1387 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_1383, value_1386)
                                                        value_1388 = local_t2p_l69572_f3bddfe1b4_1380
                                                        value_1389 = _storage._copy_722c8d56560652(value_1388, False)
                                                        _stmt_stack[-1].append(value_1389)
                                                        value_1390 = value_1389
                                                    value_1391 = _roots.keep(value_1390)
                                                return value_1391
                                            value_1392 = _roots.keep(value_1343())
                                            value_1393 = _Cell(value_1392)
                                            _stmt_stack[-1].append(value_1393)
                                            value_1394 = _Cell("done")
                                            _stmt_stack[-1].append(value_1394)
                                            value_1395 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_1393, value_1394)
                                            _stmt_stack[-1].append(value_1395)
                                            value_1396 = _Cell(value_1395)
                                            _stmt_stack[-1].append(value_1396)
                                            value_1397 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_1396)
                                            value_1398 = not (value_1397)
                                            value_1399 = value_1398
                                            value_1400 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_1399,))
                                            _stmt_stack[-1].append(value_1400)
                                            value_1401 = _Cell(value_1400)
                                            _stmt_stack[-1].append(value_1401)
                                            value_1402 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_1401)
                                            value_1403 = value_1402
                                        if not value_1403:
                                            break
                                        try:
                                            def value_1404():
                                                with _roots.heap.statement_context:
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.scope_context:
                                                                    with _roots.heap.statement_context:
                                                                        value_1405 = local_t2p_l69502_8958c2bb2d_50.get()
                                                                        _stmt_stack[-1].append(value_1405)
                                                                        value_1406 = _Cell(value_1405)
                                                                        _stmt_stack[-1].append(value_1406)
                                                                        value_1407 = _Cell("nameSoFar")
                                                                        _stmt_stack[-1].append(value_1407)
                                                                        value_1408 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_1406, value_1407)
                                                                        _stmt_stack[-1].append(value_1408)
                                                                        value_1409 = _Cell(value_1408)
                                                                        _stmt_stack[-1].append(value_1409)
                                                                        value_1410 = _Cell("value")
                                                                        _stmt_stack[-1].append(value_1410)
                                                                        value_1411 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_1409, value_1410)
                                                                        _stmt_stack[-1].append(value_1411)
                                                                        local_t2p_l69573_5aa1aada94_1411 = value_1411
                                                                        _roots.scopes[-1].append(local_t2p_l69573_5aa1aada94_1411)
                                                                    with _roots.heap.statement_context:
                                                                        value_1413 = local_t2p_l69502_8958c2bb2d_50.get()
                                                                        _stmt_stack[-1].append(value_1413)
                                                                        value_1414 = _Cell(value_1413)
                                                                        _stmt_stack[-1].append(value_1414)
                                                                        value_1415 = local_t2p_l69573_5aa1aada94_1411
                                                                        value_1416 = _storage._copy_722c8d56560652(value_1415, False)
                                                                        _stmt_stack[-1].append(value_1416)
                                                                        value_1417 = _Cell(value_1416)
                                                                        _stmt_stack[-1].append(value_1417)
                                                                        value_1418 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_1414, value_1417)
                                                                    value_1419 = local_t2p_l69573_5aa1aada94_1411
                                                                    value_1420 = _storage._copy_722c8d56560652(value_1419, False)
                                                                    _stmt_stack[-1].append(value_1420)
                                                                    value_1421 = value_1420
                                                                value_1422 = _roots.keep(value_1421)
                                                        with _roots.heap.statement_context:
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.scope_context:
                                                                    with _roots.heap.statement_context:
                                                                        value_1423 = local_t2p_l69506_c30c5775fa_86.get()
                                                                        _stmt_stack[-1].append(value_1423)
                                                                        value_1424 = _Cell(value_1423)
                                                                        _stmt_stack[-1].append(value_1424)
                                                                        value_1425 = _Cell("nextNamePrefix")
                                                                        _stmt_stack[-1].append(value_1425)
                                                                        value_1426 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_1424, value_1425)
                                                                        _stmt_stack[-1].append(value_1426)
                                                                        value_1427 = _Cell(value_1426)
                                                                        _stmt_stack[-1].append(value_1427)
                                                                        value_1428 = local_t2p_l69483_eef833e770_4.get()
                                                                        _stmt_stack[-1].append(value_1428)
                                                                        value_1429 = _Cell(value_1428)
                                                                        _stmt_stack[-1].append(value_1429)
                                                                        value_1430 = _Cell("getElementKey")
                                                                        _stmt_stack[-1].append(value_1430)
                                                                        value_1431 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_1429, value_1430)
                                                                        _stmt_stack[-1].append(value_1431)
                                                                        value_1432 = _Cell(value_1431)
                                                                        _stmt_stack[-1].append(value_1432)
                                                                        value_1433 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                                        _stmt_stack[-1].append(value_1433)
                                                                        value_1434 = _Cell(value_1433)
                                                                        _stmt_stack[-1].append(value_1434)
                                                                        with _roots.heap.scope_context:
                                                                            with _roots.heap.statement_context:
                                                                                value_1435 = local_t2p_l69502_8958c2bb2d_50.get()
                                                                                _stmt_stack[-1].append(value_1435)
                                                                                value_1436 = _Cell(value_1435)
                                                                                _stmt_stack[-1].append(value_1436)
                                                                                value_1437 = _Cell("nameSoFar")
                                                                                _stmt_stack[-1].append(value_1437)
                                                                                value_1438 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_1436, value_1437)
                                                                                _stmt_stack[-1].append(value_1438)
                                                                                value_1439 = _Cell(value_1438)
                                                                                _stmt_stack[-1].append(value_1439)
                                                                                with _roots.heap.scope_context:
                                                                                    with _roots.heap.statement_context:
                                                                                        value_1440 = local_t2p_l69507_ffdc2e4180_95.get()
                                                                                        _stmt_stack[-1].append(value_1440)
                                                                                        value_1441 = _Cell(value_1440)
                                                                                        _stmt_stack[-1].append(value_1441)
                                                                                        value_1442 = _Cell("i")
                                                                                        _stmt_stack[-1].append(value_1442)
                                                                                        value_1443 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_1441, value_1442)
                                                                                        _stmt_stack[-1].append(value_1443)
                                                                                        value_1444 = _Cell(value_1443)
                                                                                        _stmt_stack[-1].append(value_1444)
                                                                                        value_1445 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsToNumeric_156369____e775d3e885(state, value_1444)
                                                                                        _stmt_stack[-1].append(value_1445)
                                                                                        local_t2p_l69574_0cc2a5b5db_1445 = value_1445
                                                                                        _roots.scopes[-1].append(local_t2p_l69574_0cc2a5b5db_1445)
                                                                                    with _roots.heap.statement_context:
                                                                                        value_1447 = local_t2p_l69574_0cc2a5b5db_1445
                                                                                        value_1448 = _storage._copy_722c8d56560652(value_1447, False)
                                                                                        _stmt_stack[-1].append(value_1448)
                                                                                        value_1449 = _Cell(value_1448)
                                                                                        _stmt_stack[-1].append(value_1449)
                                                                                        value_1450 = _Cell(1.0)
                                                                                        _stmt_stack[-1].append(value_1450)
                                                                                        value_1451 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNumericStep_157564____6ce8b6abcb(state, value_1449, value_1450)
                                                                                        _stmt_stack[-1].append(value_1451)
                                                                                        local_t2p_l69575_51cf3d230d_1451 = value_1451
                                                                                        _roots.scopes[-1].append(local_t2p_l69575_51cf3d230d_1451)
                                                                                    with _roots.heap.statement_context:
                                                                                        value_1453 = local_t2p_l69507_ffdc2e4180_95.get()
                                                                                        _stmt_stack[-1].append(value_1453)
                                                                                        value_1454 = _Cell(value_1453)
                                                                                        _stmt_stack[-1].append(value_1454)
                                                                                        value_1455 = local_t2p_l69575_51cf3d230d_1451
                                                                                        value_1456 = _storage._copy_722c8d56560652(value_1455, False)
                                                                                        _stmt_stack[-1].append(value_1456)
                                                                                        value_1457 = _Cell(value_1456)
                                                                                        _stmt_stack[-1].append(value_1457)
                                                                                        value_1458 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_1454, value_1457)
                                                                                    value_1459 = local_t2p_l69574_0cc2a5b5db_1445
                                                                                    value_1460 = _storage._copy_722c8d56560652(value_1459, False)
                                                                                    _stmt_stack[-1].append(value_1460)
                                                                                    value_1461 = value_1460
                                                                                value_1462 = _Cell(value_1461)
                                                                                _stmt_stack[-1].append(value_1462)
                                                                                value_1463 = _roots.keep(_Vector([value_1439, value_1462], 2))
                                                                                local_t2p_l69576_b813212c64_1463 = _roots.bind(_Cell(value_1463))
                                                                            value_1465 = _roots.keep(local_t2p_l69576_b813212c64_1463)
                                                                            value_1466 = value_1465
                                                                        value_1467 = _Cell(value_1466)
                                                                        _stmt_stack[-1].append(value_1467)
                                                                        value_1468 = _Cell("getElementKey")
                                                                        _stmt_stack[-1].append(value_1468)
                                                                        value_1469 = _Cell(True)
                                                                        _stmt_stack[-1].append(value_1469)
                                                                        value_1470 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_1432, value_1434, value_1467, value_1468, value_1469)
                                                                        _stmt_stack[-1].append(value_1470)
                                                                        value_1471 = _Cell(value_1470)
                                                                        _stmt_stack[-1].append(value_1471)
                                                                        value_1472 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_1427, value_1471)
                                                                        _stmt_stack[-1].append(value_1472)
                                                                        local_t2p_l69577_c4502988d8_1472 = value_1472
                                                                        _roots.scopes[-1].append(local_t2p_l69577_c4502988d8_1472)
                                                                    with _roots.heap.statement_context:
                                                                        value_1474 = local_t2p_l69504_475e36d13f_68.get()
                                                                        _stmt_stack[-1].append(value_1474)
                                                                        value_1475 = _Cell(value_1474)
                                                                        _stmt_stack[-1].append(value_1475)
                                                                        value_1476 = local_t2p_l69577_c4502988d8_1472
                                                                        value_1477 = _storage._copy_722c8d56560652(value_1476, False)
                                                                        _stmt_stack[-1].append(value_1477)
                                                                        value_1478 = _Cell(value_1477)
                                                                        _stmt_stack[-1].append(value_1478)
                                                                        value_1479 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_1475, value_1478)
                                                                    value_1480 = local_t2p_l69577_c4502988d8_1472
                                                                    value_1481 = _storage._copy_722c8d56560652(value_1480, False)
                                                                    _stmt_stack[-1].append(value_1481)
                                                                    value_1482 = value_1481
                                                                value_1483 = _roots.keep(value_1482)
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.statement_context:
                                                                    value_1484 = local_t2p_l69505_fc226e4be4_77.get()
                                                                    _stmt_stack[-1].append(value_1484)
                                                                    value_1485 = _Cell(value_1484)
                                                                    _stmt_stack[-1].append(value_1485)
                                                                    value_1486 = _Cell("invokeCallback")
                                                                    _stmt_stack[-1].append(value_1486)
                                                                    value_1487 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_1485, value_1486)
                                                                    _stmt_stack[-1].append(value_1487)
                                                                    local_t2p_l69578_46c89b0884_1487 = value_1487
                                                                    _roots.scopes[-1].append(local_t2p_l69578_46c89b0884_1487)
                                                                with _roots.heap.scope_context:
                                                                    with _roots.heap.statement_context:
                                                                        value_1489 = local_t2p_l69578_46c89b0884_1487
                                                                        value_1490 = _storage._copy_722c8d56560652(value_1489, False)
                                                                        _stmt_stack[-1].append(value_1490)
                                                                        value_1491 = _Cell(value_1490)
                                                                        _stmt_stack[-1].append(value_1491)
                                                                        value_1492 = local_t2p_l69482_ef744849cb_3.get()
                                                                        _stmt_stack[-1].append(value_1492)
                                                                        value_1493 = _Cell(value_1492)
                                                                        _stmt_stack[-1].append(value_1493)
                                                                        value_1494 = _Cell("mapIntoArray")
                                                                        _stmt_stack[-1].append(value_1494)
                                                                        value_1495 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_1493, value_1494)
                                                                        _stmt_stack[-1].append(value_1495)
                                                                        value_1496 = _Cell(value_1495)
                                                                        _stmt_stack[-1].append(value_1496)
                                                                        value_1497 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                                        _stmt_stack[-1].append(value_1497)
                                                                        value_1498 = _Cell(value_1497)
                                                                        _stmt_stack[-1].append(value_1498)
                                                                        with _roots.heap.scope_context:
                                                                            with _roots.heap.statement_context:
                                                                                value_1499 = local_t2p_l69502_8958c2bb2d_50.get()
                                                                                _stmt_stack[-1].append(value_1499)
                                                                                value_1500 = _Cell(value_1499)
                                                                                _stmt_stack[-1].append(value_1500)
                                                                                value_1501 = _Cell("nameSoFar")
                                                                                _stmt_stack[-1].append(value_1501)
                                                                                value_1502 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_1500, value_1501)
                                                                                _stmt_stack[-1].append(value_1502)
                                                                                value_1503 = _Cell(value_1502)
                                                                                _stmt_stack[-1].append(value_1503)
                                                                                value_1504 = local_t2p_l69500_dc59c6c278_32.get()
                                                                                _stmt_stack[-1].append(value_1504)
                                                                                value_1505 = _Cell(value_1504)
                                                                                _stmt_stack[-1].append(value_1505)
                                                                                value_1506 = _Cell("array")
                                                                                _stmt_stack[-1].append(value_1506)
                                                                                value_1507 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_1505, value_1506)
                                                                                _stmt_stack[-1].append(value_1507)
                                                                                value_1508 = _Cell(value_1507)
                                                                                _stmt_stack[-1].append(value_1508)
                                                                                value_1509 = local_t2p_l69501_28ac121d6a_41.get()
                                                                                _stmt_stack[-1].append(value_1509)
                                                                                value_1510 = _Cell(value_1509)
                                                                                _stmt_stack[-1].append(value_1510)
                                                                                value_1511 = _Cell("escapedPrefix")
                                                                                _stmt_stack[-1].append(value_1511)
                                                                                value_1512 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_1510, value_1511)
                                                                                _stmt_stack[-1].append(value_1512)
                                                                                value_1513 = _Cell(value_1512)
                                                                                _stmt_stack[-1].append(value_1513)
                                                                                value_1514 = local_t2p_l69504_475e36d13f_68.get()
                                                                                _stmt_stack[-1].append(value_1514)
                                                                                value_1515 = _Cell(value_1514)
                                                                                _stmt_stack[-1].append(value_1515)
                                                                                value_1516 = _Cell("type")
                                                                                _stmt_stack[-1].append(value_1516)
                                                                                value_1517 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_1515, value_1516)
                                                                                _stmt_stack[-1].append(value_1517)
                                                                                value_1518 = _Cell(value_1517)
                                                                                _stmt_stack[-1].append(value_1518)
                                                                                value_1519 = local_t2p_l69503_5a4e6a5a55_59.get()
                                                                                _stmt_stack[-1].append(value_1519)
                                                                                value_1520 = _Cell(value_1519)
                                                                                _stmt_stack[-1].append(value_1520)
                                                                                value_1521 = _Cell("callback")
                                                                                _stmt_stack[-1].append(value_1521)
                                                                                value_1522 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_1520, value_1521)
                                                                                _stmt_stack[-1].append(value_1522)
                                                                                value_1523 = _Cell(value_1522)
                                                                                _stmt_stack[-1].append(value_1523)
                                                                                value_1524 = _roots.keep(_Vector([value_1503, value_1508, value_1513, value_1518, value_1523], 5))
                                                                                local_t2p_l69579_f1df0ae3cb_1524 = _roots.bind(_Cell(value_1524))
                                                                            value_1526 = _roots.keep(local_t2p_l69579_f1df0ae3cb_1524)
                                                                            value_1527 = value_1526
                                                                        value_1528 = _Cell(value_1527)
                                                                        _stmt_stack[-1].append(value_1528)
                                                                        value_1529 = _Cell("mapIntoArray")
                                                                        _stmt_stack[-1].append(value_1529)
                                                                        value_1530 = _Cell(True)
                                                                        _stmt_stack[-1].append(value_1530)
                                                                        value_1531 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_1496, value_1498, value_1528, value_1529, value_1530)
                                                                        _stmt_stack[-1].append(value_1531)
                                                                        value_1532 = _Cell(value_1531)
                                                                        _stmt_stack[-1].append(value_1532)
                                                                        value_1533 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_1491, value_1532)
                                                                        _stmt_stack[-1].append(value_1533)
                                                                        local_t2p_l69580_3d507ecda0_1533 = value_1533
                                                                        _roots.scopes[-1].append(local_t2p_l69580_3d507ecda0_1533)
                                                                    with _roots.heap.statement_context:
                                                                        value_1535 = local_t2p_l69505_fc226e4be4_77.get()
                                                                        _stmt_stack[-1].append(value_1535)
                                                                        value_1536 = _Cell(value_1535)
                                                                        _stmt_stack[-1].append(value_1536)
                                                                        value_1537 = local_t2p_l69580_3d507ecda0_1533
                                                                        value_1538 = _storage._copy_722c8d56560652(value_1537, False)
                                                                        _stmt_stack[-1].append(value_1538)
                                                                        value_1539 = _Cell(value_1538)
                                                                        _stmt_stack[-1].append(value_1539)
                                                                        value_1540 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_1536, value_1539)
                                                                    value_1541 = local_t2p_l69580_3d507ecda0_1533
                                                                    value_1542 = _storage._copy_722c8d56560652(value_1541, False)
                                                                    _stmt_stack[-1].append(value_1542)
                                                                    value_1543 = value_1542
                                                                value_1544 = _roots.keep(value_1543)
                                                            value_1545 = _roots.keep(value_1544)
                                                        value_1546 = _roots.keep(value_1545)
                                            value_1404()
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
                            with _roots.heap.statement_context:
                                value_1547 = "object"
                                value_1548 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1547,))
                                _stmt_stack[-1].append(value_1548)
                                value_1549 = _Cell(value_1548)
                                _stmt_stack[-1].append(value_1549)
                                value_1550 = local_t2p_l69504_475e36d13f_68.get()
                                _stmt_stack[-1].append(value_1550)
                                value_1551 = _Cell(value_1550)
                                _stmt_stack[-1].append(value_1551)
                                value_1552 = _Cell("type")
                                _stmt_stack[-1].append(value_1552)
                                value_1553 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_1551, value_1552)
                                _stmt_stack[-1].append(value_1553)
                                value_1554 = _Cell(value_1553)
                                _stmt_stack[-1].append(value_1554)
                                value_1555 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_1549, value_1554)
                                value_1556 = value_1555
                                value_1557 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_1556,))
                                _stmt_stack[-1].append(value_1557)
                                value_1558 = _Cell(value_1557)
                                _stmt_stack[-1].append(value_1558)
                                value_1559 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_1558)
                                if value_1559:
                                    with _roots.heap.statement_context:
                                        value_1560 = "function"
                                        value_1561 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1560,))
                                        _stmt_stack[-1].append(value_1561)
                                        value_1562 = _Cell(value_1561)
                                        _stmt_stack[-1].append(value_1562)
                                        value_1563 = local_t2p_l69499_1483ff2d70_23.get()
                                        _stmt_stack[-1].append(value_1563)
                                        value_1564 = _Cell(value_1563)
                                        _stmt_stack[-1].append(value_1564)
                                        value_1565 = _Cell("children")
                                        _stmt_stack[-1].append(value_1565)
                                        value_1566 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_1564, value_1565)
                                        _stmt_stack[-1].append(value_1566)
                                        value_1567 = _Cell(value_1566)
                                        _stmt_stack[-1].append(value_1567)
                                        value_1568 = _Cell("then")
                                        _stmt_stack[-1].append(value_1568)
                                        value_1569 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_1567, value_1568)
                                        _stmt_stack[-1].append(value_1569)
                                        value_1570 = _Cell(value_1569)
                                        _stmt_stack[-1].append(value_1570)
                                        value_1571 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTypeof_133334____fcc7812e26(state, value_1570)
                                        value_1572 = value_1571
                                        value_1573 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1572,))
                                        _stmt_stack[-1].append(value_1573)
                                        value_1574 = _Cell(value_1573)
                                        _stmt_stack[-1].append(value_1574)
                                        value_1575 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_1562, value_1574)
                                        value_1576 = value_1575
                                        value_1577 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_1576,))
                                        _stmt_stack[-1].append(value_1577)
                                        value_1578 = _Cell(value_1577)
                                        _stmt_stack[-1].append(value_1578)
                                        value_1579 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_1578)
                                        if value_1579:
                                            def value_1580():
                                                with _roots.heap.statement_context:
                                                    value_1581 = local_t2p_l69482_ef744849cb_3.get()
                                                    _stmt_stack[-1].append(value_1581)
                                                    value_1582 = _Cell(value_1581)
                                                    _stmt_stack[-1].append(value_1582)
                                                    value_1583 = _Cell("mapIntoArray")
                                                    _stmt_stack[-1].append(value_1583)
                                                    value_1584 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_1582, value_1583)
                                                    _stmt_stack[-1].append(value_1584)
                                                    value_1585 = _Cell(value_1584)
                                                    _stmt_stack[-1].append(value_1585)
                                                    value_1586 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                    _stmt_stack[-1].append(value_1586)
                                                    value_1587 = _Cell(value_1586)
                                                    _stmt_stack[-1].append(value_1587)
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            value_1588 = local_t2p_l69489_6b67f7f676_10.get()
                                                            _stmt_stack[-1].append(value_1588)
                                                            value_1589 = _Cell(value_1588)
                                                            _stmt_stack[-1].append(value_1589)
                                                            value_1590 = _Cell("resolveThenable")
                                                            _stmt_stack[-1].append(value_1590)
                                                            value_1591 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_1589, value_1590)
                                                            _stmt_stack[-1].append(value_1591)
                                                            value_1592 = _Cell(value_1591)
                                                            _stmt_stack[-1].append(value_1592)
                                                            value_1593 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                            _stmt_stack[-1].append(value_1593)
                                                            value_1594 = _Cell(value_1593)
                                                            _stmt_stack[-1].append(value_1594)
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.statement_context:
                                                                    value_1595 = local_t2p_l69499_1483ff2d70_23.get()
                                                                    _stmt_stack[-1].append(value_1595)
                                                                    value_1596 = _Cell(value_1595)
                                                                    _stmt_stack[-1].append(value_1596)
                                                                    value_1597 = _Cell("children")
                                                                    _stmt_stack[-1].append(value_1597)
                                                                    value_1598 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_1596, value_1597)
                                                                    _stmt_stack[-1].append(value_1598)
                                                                    value_1599 = _Cell(value_1598)
                                                                    _stmt_stack[-1].append(value_1599)
                                                                    value_1600 = _roots.keep(_Vector([value_1599], 1))
                                                                    local_t2p_l69581_fc0fbd40ef_1600 = _roots.bind(_Cell(value_1600))
                                                                value_1602 = _roots.keep(local_t2p_l69581_fc0fbd40ef_1600)
                                                                value_1603 = value_1602
                                                            value_1604 = _Cell(value_1603)
                                                            _stmt_stack[-1].append(value_1604)
                                                            value_1605 = _Cell("resolveThenable")
                                                            _stmt_stack[-1].append(value_1605)
                                                            value_1606 = _Cell(True)
                                                            _stmt_stack[-1].append(value_1606)
                                                            value_1607 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_1592, value_1594, value_1604, value_1605, value_1606)
                                                            _stmt_stack[-1].append(value_1607)
                                                            value_1608 = _Cell(value_1607)
                                                            _stmt_stack[-1].append(value_1608)
                                                            value_1609 = local_t2p_l69500_dc59c6c278_32.get()
                                                            _stmt_stack[-1].append(value_1609)
                                                            value_1610 = _Cell(value_1609)
                                                            _stmt_stack[-1].append(value_1610)
                                                            value_1611 = _Cell("array")
                                                            _stmt_stack[-1].append(value_1611)
                                                            value_1612 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_1610, value_1611)
                                                            _stmt_stack[-1].append(value_1612)
                                                            value_1613 = _Cell(value_1612)
                                                            _stmt_stack[-1].append(value_1613)
                                                            value_1614 = local_t2p_l69501_28ac121d6a_41.get()
                                                            _stmt_stack[-1].append(value_1614)
                                                            value_1615 = _Cell(value_1614)
                                                            _stmt_stack[-1].append(value_1615)
                                                            value_1616 = _Cell("escapedPrefix")
                                                            _stmt_stack[-1].append(value_1616)
                                                            value_1617 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_1615, value_1616)
                                                            _stmt_stack[-1].append(value_1617)
                                                            value_1618 = _Cell(value_1617)
                                                            _stmt_stack[-1].append(value_1618)
                                                            value_1619 = local_t2p_l69502_8958c2bb2d_50.get()
                                                            _stmt_stack[-1].append(value_1619)
                                                            value_1620 = _Cell(value_1619)
                                                            _stmt_stack[-1].append(value_1620)
                                                            value_1621 = _Cell("nameSoFar")
                                                            _stmt_stack[-1].append(value_1621)
                                                            value_1622 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_1620, value_1621)
                                                            _stmt_stack[-1].append(value_1622)
                                                            value_1623 = _Cell(value_1622)
                                                            _stmt_stack[-1].append(value_1623)
                                                            value_1624 = local_t2p_l69503_5a4e6a5a55_59.get()
                                                            _stmt_stack[-1].append(value_1624)
                                                            value_1625 = _Cell(value_1624)
                                                            _stmt_stack[-1].append(value_1625)
                                                            value_1626 = _Cell("callback")
                                                            _stmt_stack[-1].append(value_1626)
                                                            value_1627 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_1625, value_1626)
                                                            _stmt_stack[-1].append(value_1627)
                                                            value_1628 = _Cell(value_1627)
                                                            _stmt_stack[-1].append(value_1628)
                                                            value_1629 = _roots.keep(_Vector([value_1608, value_1613, value_1618, value_1623, value_1628], 5))
                                                            local_t2p_l69582_03810c8a74_1629 = _roots.bind(_Cell(value_1629))
                                                        value_1631 = _roots.keep(local_t2p_l69582_03810c8a74_1629)
                                                        value_1632 = value_1631
                                                    value_1633 = _Cell(value_1632)
                                                    _stmt_stack[-1].append(value_1633)
                                                    value_1634 = _Cell("mapIntoArray")
                                                    _stmt_stack[-1].append(value_1634)
                                                    value_1635 = _Cell(True)
                                                    _stmt_stack[-1].append(value_1635)
                                                    value_1636 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_1585, value_1587, value_1633, value_1634, value_1635)
                                                    _stmt_stack[-1].append(value_1636)
                                                    raise _Return(value_1636)
                                            value_1580()
                                        else:
                                            pass
                                    with _roots.heap.statement_context:
                                        def value_1637():
                                            with _roots.heap.scope_context:
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_1638 = _Cell("String")
                                                        _stmt_stack[-1].append(value_1638)
                                                        value_1639 = _Cell(True)
                                                        _stmt_stack[-1].append(value_1639)
                                                        value_1640 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_39_1a52f8e818(state, value_1638, value_1639)
                                                        _stmt_stack[-1].append(value_1640)
                                                        value_1641 = _Cell(value_1640)
                                                        _stmt_stack[-1].append(value_1641)
                                                        value_1642 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                        _stmt_stack[-1].append(value_1642)
                                                        value_1643 = _Cell(value_1642)
                                                        _stmt_stack[-1].append(value_1643)
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_1644 = local_t2p_l69499_1483ff2d70_23.get()
                                                                _stmt_stack[-1].append(value_1644)
                                                                value_1645 = _Cell(value_1644)
                                                                _stmt_stack[-1].append(value_1645)
                                                                value_1646 = _Cell("children")
                                                                _stmt_stack[-1].append(value_1646)
                                                                value_1647 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_1645, value_1646)
                                                                _stmt_stack[-1].append(value_1647)
                                                                value_1648 = _Cell(value_1647)
                                                                _stmt_stack[-1].append(value_1648)
                                                                value_1649 = _roots.keep(_Vector([value_1648], 1))
                                                                local_t2p_l69583_78c50e5f23_1649 = _roots.bind(_Cell(value_1649))
                                                            value_1651 = _roots.keep(local_t2p_l69583_78c50e5f23_1649)
                                                            value_1652 = value_1651
                                                        value_1653 = _Cell(value_1652)
                                                        _stmt_stack[-1].append(value_1653)
                                                        value_1654 = _Cell("String")
                                                        _stmt_stack[-1].append(value_1654)
                                                        value_1655 = _Cell(True)
                                                        _stmt_stack[-1].append(value_1655)
                                                        value_1656 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_1641, value_1643, value_1653, value_1654, value_1655)
                                                        _stmt_stack[-1].append(value_1656)
                                                        local_t2p_l69584_505c8f647c_1656 = value_1656
                                                        _roots.scopes[-1].append(local_t2p_l69584_505c8f647c_1656)
                                                    with _roots.heap.statement_context:
                                                        value_1658 = local_t2p_l69500_dc59c6c278_32.get()
                                                        _stmt_stack[-1].append(value_1658)
                                                        value_1659 = _Cell(value_1658)
                                                        _stmt_stack[-1].append(value_1659)
                                                        value_1660 = local_t2p_l69584_505c8f647c_1656
                                                        value_1661 = _storage._copy_722c8d56560652(value_1660, False)
                                                        _stmt_stack[-1].append(value_1661)
                                                        value_1662 = _Cell(value_1661)
                                                        _stmt_stack[-1].append(value_1662)
                                                        value_1663 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_1659, value_1662)
                                                    value_1664 = local_t2p_l69584_505c8f647c_1656
                                                    value_1665 = _storage._copy_722c8d56560652(value_1664, False)
                                                    _stmt_stack[-1].append(value_1665)
                                                    value_1666 = value_1665
                                                value_1667 = _roots.keep(value_1666)
                                            return value_1667
                                        value_1668 = _roots.keep(value_1637())
                                    with _roots.heap.statement_context:
                                        value_1669 = _Cell("Error")
                                        _stmt_stack[-1].append(value_1669)
                                        value_1670 = _Cell(True)
                                        _stmt_stack[-1].append(value_1670)
                                        value_1671 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_39_1a52f8e818(state, value_1669, value_1670)
                                        _stmt_stack[-1].append(value_1671)
                                        value_1672 = _Cell(value_1671)
                                        _stmt_stack[-1].append(value_1672)
                                        value_1673 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        _stmt_stack[-1].append(value_1673)
                                        value_1674 = _Cell(value_1673)
                                        _stmt_stack[-1].append(value_1674)
                                        def value_1675():
                                            with _roots.heap.scope_context:
                                                with _roots.heap.statement_context:
                                                    value_1676 = "Objects are not valid as a React child (found: "
                                                    value_1677 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1676,))
                                                    _stmt_stack[-1].append(value_1677)
                                                    value_1678 = _Cell(value_1677)
                                                    _stmt_stack[-1].append(value_1678)
                                                    value_1679 = "[object Object]"
                                                    value_1680 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1679,))
                                                    _stmt_stack[-1].append(value_1680)
                                                    value_1681 = _Cell(value_1680)
                                                    _stmt_stack[-1].append(value_1681)
                                                    value_1682 = local_t2p_l69500_dc59c6c278_32.get()
                                                    _stmt_stack[-1].append(value_1682)
                                                    value_1683 = _Cell(value_1682)
                                                    _stmt_stack[-1].append(value_1683)
                                                    value_1684 = _Cell("array")
                                                    _stmt_stack[-1].append(value_1684)
                                                    value_1685 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_1683, value_1684)
                                                    _stmt_stack[-1].append(value_1685)
                                                    value_1686 = _Cell(value_1685)
                                                    _stmt_stack[-1].append(value_1686)
                                                    value_1687 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_1681, value_1686)
                                                    value_1688 = value_1687
                                                    value_1689 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_1688,))
                                                    _stmt_stack[-1].append(value_1689)
                                                    value_1690 = _Cell(value_1689)
                                                    _stmt_stack[-1].append(value_1690)
                                                    value_1691 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_1690)
                                                    if value_1691:
                                                        value_1693 = "object with keys {"
                                                        value_1694 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1693,))
                                                        _stmt_stack[-1].append(value_1694)
                                                        value_1695 = _Cell(value_1694)
                                                        _stmt_stack[-1].append(value_1695)
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                with _roots.heap.scope_context:
                                                                    with _roots.heap.statement_context:
                                                                        value_1696 = _Cell("Object")
                                                                        _stmt_stack[-1].append(value_1696)
                                                                        value_1697 = _Cell(True)
                                                                        _stmt_stack[-1].append(value_1697)
                                                                        value_1698 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_39_1a52f8e818(state, value_1696, value_1697)
                                                                        _stmt_stack[-1].append(value_1698)
                                                                        local_t2p_l69585_42195f9416_1698 = value_1698
                                                                        _roots.scopes[-1].append(local_t2p_l69585_42195f9416_1698)
                                                                    with _roots.heap.statement_context:
                                                                        value_1700 = local_t2p_l69585_42195f9416_1698
                                                                        value_1701 = _storage._copy_722c8d56560652(value_1700, False)
                                                                        _stmt_stack[-1].append(value_1701)
                                                                        value_1702 = _Cell(value_1701)
                                                                        _stmt_stack[-1].append(value_1702)
                                                                        value_1703 = "keys"
                                                                        value_1704 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1703,))
                                                                        _stmt_stack[-1].append(value_1704)
                                                                        value_1705 = _Cell(value_1704)
                                                                        _stmt_stack[-1].append(value_1705)
                                                                        value_1706 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_1702, value_1705)
                                                                        _stmt_stack[-1].append(value_1706)
                                                                        local_t2p_l69586_3594eac9c6_1706 = value_1706
                                                                        _roots.scopes[-1].append(local_t2p_l69586_3594eac9c6_1706)
                                                                    with _roots.heap.statement_context:
                                                                        value_1708 = local_t2p_l69585_42195f9416_1698
                                                                        value_1709 = _storage._copy_722c8d56560652(value_1708, False)
                                                                        _stmt_stack[-1].append(value_1709)
                                                                        value_1710 = _Cell(value_1709)
                                                                        _stmt_stack[-1].append(value_1710)
                                                                        value_1711 = local_t2p_l69586_3594eac9c6_1706
                                                                        value_1712 = _storage._copy_722c8d56560652(value_1711, False)
                                                                        _stmt_stack[-1].append(value_1712)
                                                                        value_1713 = _Cell(value_1712)
                                                                        _stmt_stack[-1].append(value_1713)
                                                                        value_1714 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_1710, value_1713)
                                                                        _stmt_stack[-1].append(value_1714)
                                                                        local_t2p_l69587_2addab942a_1714 = value_1714
                                                                        _roots.scopes[-1].append(local_t2p_l69587_2addab942a_1714)
                                                                    value_1716 = local_t2p_l69587_2addab942a_1714
                                                                    value_1717 = _storage._copy_722c8d56560652(value_1716, False)
                                                                    _stmt_stack[-1].append(value_1717)
                                                                    value_1718 = _Cell(value_1717)
                                                                    _stmt_stack[-1].append(value_1718)
                                                                    value_1719 = local_t2p_l69585_42195f9416_1698
                                                                    value_1720 = _storage._copy_722c8d56560652(value_1719, False)
                                                                    _stmt_stack[-1].append(value_1720)
                                                                    value_1721 = _Cell(value_1720)
                                                                    _stmt_stack[-1].append(value_1721)
                                                                    value_1722 = local_t2p_l69586_3594eac9c6_1706
                                                                    value_1723 = _storage._copy_722c8d56560652(value_1722, False)
                                                                    _stmt_stack[-1].append(value_1723)
                                                                    value_1724 = _Cell(value_1723)
                                                                    _stmt_stack[-1].append(value_1724)
                                                                    with _roots.heap.scope_context:
                                                                        with _roots.heap.statement_context:
                                                                            value_1725 = local_t2p_l69499_1483ff2d70_23.get()
                                                                            _stmt_stack[-1].append(value_1725)
                                                                            value_1726 = _Cell(value_1725)
                                                                            _stmt_stack[-1].append(value_1726)
                                                                            value_1727 = _Cell("children")
                                                                            _stmt_stack[-1].append(value_1727)
                                                                            value_1728 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_1726, value_1727)
                                                                            _stmt_stack[-1].append(value_1728)
                                                                            value_1729 = _Cell(value_1728)
                                                                            _stmt_stack[-1].append(value_1729)
                                                                            value_1730 = _roots.keep(_Vector([value_1729], 1))
                                                                            local_t2p_l69588_9aac42e8a7_1730 = _roots.bind(_Cell(value_1730))
                                                                        value_1732 = _roots.keep(local_t2p_l69588_9aac42e8a7_1730)
                                                                        value_1733 = value_1732
                                                                    value_1734 = _Cell(value_1733)
                                                                    _stmt_stack[-1].append(value_1734)
                                                                    value_1735 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_1718, value_1721, value_1724, value_1734)
                                                                    _stmt_stack[-1].append(value_1735)
                                                                    value_1736 = value_1735
                                                                local_t2p_l69589_c1fa9cafe7_1736 = value_1736
                                                                _roots.scopes[-1].append(local_t2p_l69589_c1fa9cafe7_1736)
                                                            with _roots.heap.statement_context:
                                                                value_1738 = local_t2p_l69589_c1fa9cafe7_1736
                                                                value_1739 = _storage._copy_722c8d56560652(value_1738, False)
                                                                _stmt_stack[-1].append(value_1739)
                                                                value_1740 = _Cell(value_1739)
                                                                _stmt_stack[-1].append(value_1740)
                                                                value_1741 = "join"
                                                                value_1742 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1741,))
                                                                _stmt_stack[-1].append(value_1742)
                                                                value_1743 = _Cell(value_1742)
                                                                _stmt_stack[-1].append(value_1743)
                                                                value_1744 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_1740, value_1743)
                                                                _stmt_stack[-1].append(value_1744)
                                                                local_t2p_l69590_e5ae9e91a8_1744 = value_1744
                                                                _roots.scopes[-1].append(local_t2p_l69590_e5ae9e91a8_1744)
                                                            with _roots.heap.statement_context:
                                                                value_1746 = local_t2p_l69589_c1fa9cafe7_1736
                                                                value_1747 = _storage._copy_722c8d56560652(value_1746, False)
                                                                _stmt_stack[-1].append(value_1747)
                                                                value_1748 = _Cell(value_1747)
                                                                _stmt_stack[-1].append(value_1748)
                                                                value_1749 = local_t2p_l69590_e5ae9e91a8_1744
                                                                value_1750 = _storage._copy_722c8d56560652(value_1749, False)
                                                                _stmt_stack[-1].append(value_1750)
                                                                value_1751 = _Cell(value_1750)
                                                                _stmt_stack[-1].append(value_1751)
                                                                value_1752 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_1748, value_1751)
                                                                _stmt_stack[-1].append(value_1752)
                                                                local_t2p_l69591_55af087b1e_1752 = value_1752
                                                                _roots.scopes[-1].append(local_t2p_l69591_55af087b1e_1752)
                                                            value_1754 = local_t2p_l69591_55af087b1e_1752
                                                            value_1755 = _storage._copy_722c8d56560652(value_1754, False)
                                                            _stmt_stack[-1].append(value_1755)
                                                            value_1756 = _Cell(value_1755)
                                                            _stmt_stack[-1].append(value_1756)
                                                            value_1757 = local_t2p_l69589_c1fa9cafe7_1736
                                                            value_1758 = _storage._copy_722c8d56560652(value_1757, False)
                                                            _stmt_stack[-1].append(value_1758)
                                                            value_1759 = _Cell(value_1758)
                                                            _stmt_stack[-1].append(value_1759)
                                                            value_1760 = local_t2p_l69590_e5ae9e91a8_1744
                                                            value_1761 = _storage._copy_722c8d56560652(value_1760, False)
                                                            _stmt_stack[-1].append(value_1761)
                                                            value_1762 = _Cell(value_1761)
                                                            _stmt_stack[-1].append(value_1762)
                                                            with _roots.heap.scope_context:
                                                                try:
                                                                    value_1763 = ", "
                                                                    value_1764 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1763,))
                                                                    value_1765 = _Cell(value_1764)
                                                                    value_1766 = _Vector([value_1765], 1)
                                                                    local_t2p_l69592_b843d8ca63_1766 = _roots.bind(_Cell(value_1766))
                                                                finally:
                                                                    if _stmt_heap.tables:
                                                                        _stmt_heap.work += 1
                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                            _stmt_heap.collect()
                                                                value_1768 = _roots.keep(local_t2p_l69592_b843d8ca63_1766)
                                                                value_1769 = value_1768
                                                            value_1770 = _Cell(value_1769)
                                                            _stmt_stack[-1].append(value_1770)
                                                            value_1771 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_1756, value_1759, value_1762, value_1770)
                                                            _stmt_stack[-1].append(value_1771)
                                                            value_1772 = value_1771
                                                        value_1773 = _Cell(value_1772)
                                                        _stmt_stack[-1].append(value_1773)
                                                        value_1774 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_1695, value_1773)
                                                        _stmt_stack[-1].append(value_1774)
                                                        value_1775 = _Cell(value_1774)
                                                        _stmt_stack[-1].append(value_1775)
                                                        value_1776 = "}"
                                                        value_1777 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1776,))
                                                        _stmt_stack[-1].append(value_1777)
                                                        value_1778 = _Cell(value_1777)
                                                        _stmt_stack[-1].append(value_1778)
                                                        value_1779 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_1775, value_1778)
                                                        _stmt_stack[-1].append(value_1779)
                                                        value_1692 = value_1779
                                                    else:
                                                        value_1780 = local_t2p_l69500_dc59c6c278_32.get()
                                                        _stmt_stack[-1].append(value_1780)
                                                        value_1781 = _Cell(value_1780)
                                                        _stmt_stack[-1].append(value_1781)
                                                        value_1782 = _Cell("array")
                                                        _stmt_stack[-1].append(value_1782)
                                                        value_1783 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_1781, value_1782)
                                                        _stmt_stack[-1].append(value_1783)
                                                        value_1692 = value_1783
                                                    value_1784 = _Cell(value_1692)
                                                    _stmt_stack[-1].append(value_1784)
                                                    value_1785 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_1678, value_1784)
                                                    _stmt_stack[-1].append(value_1785)
                                                    value_1786 = _Cell(value_1785)
                                                    _stmt_stack[-1].append(value_1786)
                                                    value_1787 = "). If you meant to render a collection of children, use an array instead."
                                                    value_1788 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1787,))
                                                    _stmt_stack[-1].append(value_1788)
                                                    value_1789 = _Cell(value_1788)
                                                    _stmt_stack[-1].append(value_1789)
                                                    value_1790 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_1786, value_1789)
                                                    _stmt_stack[-1].append(value_1790)
                                                    value_1791 = _Cell(value_1790)
                                                    _stmt_stack[-1].append(value_1791)
                                                    value_1792 = _roots.keep(_Vector([value_1791], 1))
                                                    local_t2p_l69593_21ea571220_1792 = _roots.bind(_Cell(value_1792))
                                                value_1794 = _roots.keep(local_t2p_l69593_21ea571220_1792)
                                                value_1795 = value_1794
                                            return value_1795
                                        value_1796 = _roots.keep(value_1675())
                                        value_1797 = _Cell(value_1796)
                                        _stmt_stack[-1].append(value_1797)
                                        value_1798 = _Cell("Error")
                                        _stmt_stack[-1].append(value_1798)
                                        value_1799 = _Cell(True)
                                        _stmt_stack[-1].append(value_1799)
                                        value_1800 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_1672, value_1674, value_1797, value_1798, value_1799)
                                        _stmt_stack[-1].append(value_1800)
                                        raise _Thrown("_exception_722c8d56560652", value_1800, True)
                                else:
                                    pass
            _stmt_stack.append([])
            try:
                value_1801 = local_t2p_l69505_fc226e4be4_77.get()
                _stmt_stack[-1].append(value_1801)
                value_1802 = _Cell(value_1801)
                _stmt_stack[-1].append(value_1802)
                value_1803 = _Cell("invokeCallback")
                _stmt_stack[-1].append(value_1803)
                value_1804 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_1802, value_1803)
                _stmt_stack[-1].append(value_1804)
                raise _Return(value_1804)
            except (_Return, _Thrown) as _stmt_error:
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
                value_1805 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_1805)
                raise _Return(value_1805)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_40d85676dee7ae0556_1a9be9338c = False
def fn____npm_cache_packages_40d85676dee7ae0556_1a9be9338c(state, local_t2p_l69594_3188dd69ed_0, local_t2p_l69595_7eb3b3e907_1, local_t2p_l69596_36f56a1905_2, local_t2p_l69597_5f03ed747e_3, local_t2p_l69598_f506e86405_4, local_t2p_l69599_8983181e12_5, local_t2p_l69600_12822fb3f5_6, local_t2p_l69601_aa6b722345_7, local_t2p_l69602_43e8d20817_8, local_t2p_l69603_096923ac57_9, local_t2p_l69604_db767a0b8a_10, local_t2p_l69605_3545cfbc09_11, local_t2p_l69606_ecc8cc0376_12, local_t2p_l69607_537899ea31_13, local_t2p_l69608_2cdbb8a7eb_14):
    "Generated function: fn____npm_cache_packages_40d85676dee7ae0556_1a9be9338c"
    global _linked_fn____npm_cache_packages_40d85676dee7ae0556_1a9be9338c, unit_51fda80c043a
    if not _linked_fn____npm_cache_packages_40d85676dee7ae0556_1a9be9338c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn____npm_cache_packages_40d85676dee7ae0556_1a9be9338c = True
    with state._heap.frame(state, (local_t2p_l69594_3188dd69ed_0, local_t2p_l69595_7eb3b3e907_1, local_t2p_l69596_36f56a1905_2, local_t2p_l69597_5f03ed747e_3, local_t2p_l69598_f506e86405_4, local_t2p_l69599_8983181e12_5, local_t2p_l69600_12822fb3f5_6, local_t2p_l69601_aa6b722345_7, local_t2p_l69602_43e8d20817_8, local_t2p_l69603_096923ac57_9, local_t2p_l69604_db767a0b8a_10, local_t2p_l69605_3545cfbc09_11, local_t2p_l69606_ecc8cc0376_12, local_t2p_l69607_537899ea31_13, local_t2p_l69608_2cdbb8a7eb_14,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_16 = local_t2p_l69594_3188dd69ed_0.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l69595_7eb3b3e907_1.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l69596_36f56a1905_2.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l69597_5f03ed747e_3.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l69598_f506e86405_4.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l69599_8983181e12_5.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = local_t2p_l69600_12822fb3f5_6.get()
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = local_t2p_l69601_aa6b722345_7.get()
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = local_t2p_l69602_43e8d20817_8.get()
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = local_t2p_l69603_096923ac57_9.get()
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = local_t2p_l69604_db767a0b8a_10.get()
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell(value_36)
                _stmt_stack[-1].append(value_37)
                value_38 = local_t2p_l69608_2cdbb8a7eb_14.get()
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = local_t2p_l69605_3545cfbc09_11.get()
                _stmt_stack[-1].append(value_40)
                value_41 = _storage._copy_722c8d56560652(value_40, False)
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = local_t2p_l69606_ecc8cc0376_12.get()
                _stmt_stack[-1].append(value_43)
                value_44 = _storage._copy_722c8d56560652(value_43, False)
                _stmt_stack[-1].append(value_44)
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = local_t2p_l69607_537899ea31_13.get()
                _stmt_stack[-1].append(value_46)
                value_47 = _storage._copy_722c8d56560652(value_46, False)
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = local_t2p_l69608_2cdbb8a7eb_14.get()
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = _Cell(0.0)
                _stmt_stack[-1].append(value_51)
                value_52 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_50, value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = _Cell(value_52)
                _stmt_stack[-1].append(value_53)
                value_54 = local_t2p_l69608_2cdbb8a7eb_14.get()
                _stmt_stack[-1].append(value_54)
                value_55 = _Cell(value_54)
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell(1.0)
                _stmt_stack[-1].append(value_56)
                value_57 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_55, value_56)
                _stmt_stack[-1].append(value_57)
                value_58 = _Cell(value_57)
                _stmt_stack[-1].append(value_58)
                value_59 = local_t2p_l69608_2cdbb8a7eb_14.get()
                _stmt_stack[-1].append(value_59)
                value_60 = _Cell(value_59)
                _stmt_stack[-1].append(value_60)
                value_61 = _Cell(2.0)
                _stmt_stack[-1].append(value_61)
                value_62 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_60, value_61)
                _stmt_stack[-1].append(value_62)
                value_63 = _Cell(value_62)
                _stmt_stack[-1].append(value_63)
                value_64 = local_t2p_l69608_2cdbb8a7eb_14.get()
                _stmt_stack[-1].append(value_64)
                value_65 = _Cell(value_64)
                _stmt_stack[-1].append(value_65)
                value_66 = _Cell(3.0)
                _stmt_stack[-1].append(value_66)
                value_67 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_65, value_66)
                _stmt_stack[-1].append(value_67)
                value_68 = _Cell(value_67)
                _stmt_stack[-1].append(value_68)
                value_69 = local_t2p_l69608_2cdbb8a7eb_14.get()
                _stmt_stack[-1].append(value_69)
                value_70 = _Cell(value_69)
                _stmt_stack[-1].append(value_70)
                value_71 = _Cell(4.0)
                _stmt_stack[-1].append(value_71)
                value_72 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_70, value_71)
                _stmt_stack[-1].append(value_72)
                value_73 = _Cell(value_72)
                _stmt_stack[-1].append(value_73)
                value_74 = fn____npm_cache_packages_40d85676dee7ae0556_7eba988593(state, value_17, value_19, value_21, value_23, value_25, value_27, value_29, value_31, value_33, value_35, value_37, value_39, value_42, value_45, value_48, value_53, value_58, value_63, value_68, value_73)
                _stmt_stack[-1].append(value_74)
                _roots.operands[0].append(value_74)
                return value_74
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_40d85676dee7ae0556_8954204faf = False
def fn____npm_cache_packages_40d85676dee7ae0556_8954204faf(state, local_t2p_l69964_794cf8a9c9_0, local_t2p_l69965_74969dfcf7_1, local_t2p_l69966_c75a9d74eb_2, local_t2p_l69967_85067c50cf_3, local_t2p_l69968_2cfe6d426c_4):
    "Generated function: fn____npm_cache_packages_40d85676dee7ae0556_8954204faf"
    global _linked_fn____npm_cache_packages_40d85676dee7ae0556_8954204faf, unit_a28d0c353178, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_40d85676dee7ae0556_8954204faf:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_40d85676dee7ae0556_8954204faf = True
    with state._heap.frame(state, (local_t2p_l69964_794cf8a9c9_0, local_t2p_l69965_74969dfcf7_1, local_t2p_l69966_c75a9d74eb_2, local_t2p_l69967_85067c50cf_3, local_t2p_l69968_2cfe6d426c_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = _Cell("child")
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(True)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_6, value_7)
                _stmt_stack[-1].append(value_8)
                local_t2p_l69969_1bb78a088e_8 = value_8
                _roots.scopes[-1].append(local_t2p_l69969_1bb78a088e_8)
            except (_Return, _Thrown) as _stmt_error:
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
                value_10 = local_t2p_l69969_1bb78a088e_8
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_11, value_13)
            except (_Return, _Thrown) as _stmt_error:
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
                value_15 = local_t2p_l69969_1bb78a088e_8
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l69968_2cfe6d426c_4.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _storage._copy_722c8d56560652(value_17, False)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_16, value_19)
            except (_Return, _Thrown) as _stmt_error:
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
                value_21 = local_t2p_l69969_1bb78a088e_8
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell("child")
                _stmt_stack[-1].append(value_23)
                value_24 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_22, value_23)
                _stmt_stack[-1].append(value_24)
                _roots.operands[0].append(value_24)
                return value_24
            except (_Return, _Thrown) as _stmt_error:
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
                value_25 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_25)
                return value_25
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_40d85676dee7ae0556_4dbde74a50 = False
def fn____npm_cache_packages_40d85676dee7ae0556_4dbde74a50(state, local_t2p_l70053_a09c1c9aa5_0, local_t2p_l70054_24b82408a6_1, local_t2p_l70055_613e2c753e_2, local_t2p_l70056_01c6a09eb9_3, local_t2p_l70057_1b4285a9df_4, local_t2p_l70058_2392e52556_5, local_t2p_l70059_b038967700_6, local_t2p_l70060_9a54366751_7, local_t2p_l70061_29a720d8c3_8, local_t2p_l70062_9b6ab2121a_9):
    "Generated function: fn____npm_cache_packages_40d85676dee7ae0556_4dbde74a50"
    global _linked_fn____npm_cache_packages_40d85676dee7ae0556_4dbde74a50, unit_232313f05355, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_51fda80c043a, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_e6a74994bc62, unit_f27a6b9cd6f7, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_40d85676dee7ae0556_4dbde74a50:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import arguments_676cb3286c as unit_e6a74994bc62
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_40d85676dee7ae0556_4dbde74a50 = True
    with state._heap.frame(state, (local_t2p_l70053_a09c1c9aa5_0, local_t2p_l70054_24b82408a6_1, local_t2p_l70055_613e2c753e_2, local_t2p_l70056_01c6a09eb9_3, local_t2p_l70057_1b4285a9df_4, local_t2p_l70058_2392e52556_5, local_t2p_l70059_b038967700_6, local_t2p_l70060_9a54366751_7, local_t2p_l70061_29a720d8c3_8, local_t2p_l70062_9b6ab2121a_9,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_11 = _Cell("element")
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(True)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_11, value_12)
                _stmt_stack[-1].append(value_13)
                local_t2p_l70063_e321fe9dc2_13 = value_13
                _roots.scopes[-1].append(local_t2p_l70063_e321fe9dc2_13)
            except (_Return, _Thrown) as _stmt_error:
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
                value_15 = local_t2p_l70063_e321fe9dc2_13
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_16, value_18)
            except (_Return, _Thrown) as _stmt_error:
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
                value_20 = _Cell("config")
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(True)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_20, value_21)
                _stmt_stack[-1].append(value_22)
                local_t2p_l70064_6b7b286156_22 = _roots.bind(_Cell(value_22))
            except (_Return, _Thrown) as _stmt_error:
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
                value_24 = local_t2p_l70064_6b7b286156_22.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_25, value_27)
            except (_Return, _Thrown) as _stmt_error:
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
                value_29 = _Cell("children")
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(True)
                _stmt_stack[-1].append(value_30)
                value_31 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_29, value_30)
                _stmt_stack[-1].append(value_31)
                local_t2p_l70065_34ad45e937_31 = value_31
                _roots.scopes[-1].append(local_t2p_l70065_34ad45e937_31)
            except (_Return, _Thrown) as _stmt_error:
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
                value_33 = local_t2p_l70065_34ad45e937_31
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_34, value_36)
            except (_Return, _Thrown) as _stmt_error:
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
                value_38 = _Cell("props")
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell(True)
                _stmt_stack[-1].append(value_39)
                value_40 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_38, value_39)
                _stmt_stack[-1].append(value_40)
                local_t2p_l70066_13875e5c3a_40 = _roots.bind(_Cell(value_40))
            except (_Return, _Thrown) as _stmt_error:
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
                value_42 = local_t2p_l70066_13875e5c3a_40.get()
                _stmt_stack[-1].append(value_42)
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_44)
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_43, value_45)
            except (_Return, _Thrown) as _stmt_error:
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
                value_47 = _Cell("key")
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(True)
                _stmt_stack[-1].append(value_48)
                value_49 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_47, value_48)
                _stmt_stack[-1].append(value_49)
                local_t2p_l70067_862b9f8582_49 = _roots.bind(_Cell(value_49))
            except (_Return, _Thrown) as _stmt_error:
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
                value_51 = local_t2p_l70067_862b9f8582_49.get()
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_52, value_54)
            except (_Return, _Thrown) as _stmt_error:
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
                value_56 = _Cell("propName")
                _stmt_stack[-1].append(value_56)
                value_57 = _Cell(True)
                _stmt_stack[-1].append(value_57)
                value_58 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_56, value_57)
                _stmt_stack[-1].append(value_58)
                local_t2p_l70068_bab277b19a_58 = _roots.bind(_Cell(value_58))
            except (_Return, _Thrown) as _stmt_error:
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
                value_60 = local_t2p_l70068_bab277b19a_58.get()
                _stmt_stack[-1].append(value_60)
                value_61 = _Cell(value_60)
                _stmt_stack[-1].append(value_61)
                value_62 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_62)
                value_63 = _Cell(value_62)
                _stmt_stack[-1].append(value_63)
                value_64 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_61, value_63)
            except (_Return, _Thrown) as _stmt_error:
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
                value_65 = _Cell("childArray")
                _stmt_stack[-1].append(value_65)
                value_66 = _Cell(True)
                _stmt_stack[-1].append(value_66)
                value_67 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_65, value_66)
                _stmt_stack[-1].append(value_67)
                local_t2p_l70069_98cebf1f29_67 = _roots.bind(_Cell(value_67))
            except (_Return, _Thrown) as _stmt_error:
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
                value_69 = local_t2p_l70069_98cebf1f29_67.get()
                _stmt_stack[-1].append(value_69)
                value_70 = _Cell(value_69)
                _stmt_stack[-1].append(value_70)
                value_71 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_71)
                value_72 = _Cell(value_71)
                _stmt_stack[-1].append(value_72)
                value_73 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_70, value_72)
            except (_Return, _Thrown) as _stmt_error:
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
                value_74 = _Cell("i")
                _stmt_stack[-1].append(value_74)
                value_75 = _Cell(True)
                _stmt_stack[-1].append(value_75)
                value_76 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_74, value_75)
                _stmt_stack[-1].append(value_76)
                local_t2p_l70070_41d9e5c6c6_76 = _roots.bind(_Cell(value_76))
            except (_Return, _Thrown) as _stmt_error:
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
                value_78 = local_t2p_l70070_41d9e5c6c6_76.get()
                _stmt_stack[-1].append(value_78)
                value_79 = _Cell(value_78)
                _stmt_stack[-1].append(value_79)
                value_80 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_80)
                value_81 = _Cell(value_80)
                _stmt_stack[-1].append(value_81)
                value_82 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_79, value_81)
            except (_Return, _Thrown) as _stmt_error:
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
                value_83 = _Cell("arguments")
                _stmt_stack[-1].append(value_83)
                value_84 = _Cell(True)
                _stmt_stack[-1].append(value_84)
                value_85 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_83, value_84)
                _stmt_stack[-1].append(value_85)
                local_t2p_l70071_c6354078a5_85 = _roots.bind(_Cell(value_85))
            except (_Return, _Thrown) as _stmt_error:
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
                value_87 = local_t2p_l70063_e321fe9dc2_13
                value_88 = _Cell(value_87)
                _stmt_stack[-1].append(value_88)
                value_89 = local_t2p_l70060_9a54366751_7.get()
                _stmt_stack[-1].append(value_89)
                value_90 = _storage._copy_722c8d56560652(value_89, False)
                _stmt_stack[-1].append(value_90)
                value_91 = _Cell(value_90)
                _stmt_stack[-1].append(value_91)
                value_92 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_88, value_91)
            except (_Return, _Thrown) as _stmt_error:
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
                value_93 = local_t2p_l70064_6b7b286156_22.get()
                _stmt_stack[-1].append(value_93)
                value_94 = _Cell(value_93)
                _stmt_stack[-1].append(value_94)
                value_95 = local_t2p_l70061_29a720d8c3_8.get()
                _stmt_stack[-1].append(value_95)
                value_96 = _storage._copy_722c8d56560652(value_95, False)
                _stmt_stack[-1].append(value_96)
                value_97 = _Cell(value_96)
                _stmt_stack[-1].append(value_97)
                value_98 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_94, value_97)
            except (_Return, _Thrown) as _stmt_error:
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
                value_99 = local_t2p_l70065_34ad45e937_31
                value_100 = _Cell(value_99)
                _stmt_stack[-1].append(value_100)
                value_101 = local_t2p_l70062_9b6ab2121a_9.get()
                _stmt_stack[-1].append(value_101)
                value_102 = _storage._copy_722c8d56560652(value_101, False)
                _stmt_stack[-1].append(value_102)
                value_103 = _Cell(value_102)
                _stmt_stack[-1].append(value_103)
                value_104 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_100, value_103)
            except (_Return, _Thrown) as _stmt_error:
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
                value_105 = local_t2p_l70071_c6354078a5_85.get()
                _stmt_stack[-1].append(value_105)
                value_106 = _Cell(value_105)
                _stmt_stack[-1].append(value_106)
                value_107 = local_t2p_l70056_01c6a09eb9_3.get()
                _stmt_stack[-1].append(value_107)
                value_108 = _Cell(value_107)
                _stmt_stack[-1].append(value_108)
                with _roots.heap.scope_context:
                    try:
                        value_109 = local_t2p_l70063_e321fe9dc2_13
                        value_110 = _Cell(value_109)
                        value_111 = local_t2p_l70064_6b7b286156_22.get()
                        value_112 = _Cell(value_111)
                        value_113 = local_t2p_l70065_34ad45e937_31
                        value_114 = _Cell(value_113)
                        value_115 = _Vector([value_110, value_112, value_114], 3)
                        local_t2p_l70072_7c0f4c72d4_115 = _roots.bind(_Cell(value_115))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_117 = _roots.keep(local_t2p_l70072_7c0f4c72d4_115)
                    value_118 = value_117
                value_119 = _Cell(value_118)
                _stmt_stack[-1].append(value_119)
                value_120 = _Cell(True)
                _stmt_stack[-1].append(value_120)
                value_121 = local_t2p_l70057_1b4285a9df_4.get()
                _stmt_stack[-1].append(value_121)
                value_122 = _storage._copy_722c8d56560652(value_121, False)
                _stmt_stack[-1].append(value_122)
                value_123 = _Cell(value_122)
                _stmt_stack[-1].append(value_123)
                value_124 = unit_e6a74994bc62.fn_t2p_rt_arguments_ts_jsArgumentsNew_423___80573e0885(state, value_108, value_119, value_120, value_123)
                _stmt_stack[-1].append(value_124)
                value_125 = _Cell(value_124)
                _stmt_stack[-1].append(value_125)
                value_126 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_106, value_125)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_127 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                        _stmt_stack[-1].append(value_127)
                        value_128 = _Cell(value_127)
                        _stmt_stack[-1].append(value_128)
                        value_129 = local_t2p_l70063_e321fe9dc2_13
                        value_130 = _Cell(value_129)
                        _stmt_stack[-1].append(value_130)
                        value_131 = _Cell("element")
                        _stmt_stack[-1].append(value_131)
                        value_132 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_130, value_131)
                        _stmt_stack[-1].append(value_132)
                        value_133 = _Cell(value_132)
                        _stmt_stack[-1].append(value_133)
                        value_134 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_128, value_133)
                        value_135 = value_134
                        value_136 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_135,))
                        _stmt_stack[-1].append(value_136)
                        local_t2p_l70073_f7e5cd0d6f_136 = value_136
                        _roots.scopes[-1].append(local_t2p_l70073_f7e5cd0d6f_136)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_138 = local_t2p_l70073_f7e5cd0d6f_136
                    value_139 = _storage._copy_722c8d56560652(value_138, False)
                    _stmt_stack[-1].append(value_139)
                    value_140 = _Cell(value_139)
                    _stmt_stack[-1].append(value_140)
                    value_141 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_140)
                    if value_141:
                        value_143 = local_t2p_l70073_f7e5cd0d6f_136
                        value_144 = _storage._copy_722c8d56560652(value_143, False)
                        _stmt_stack[-1].append(value_144)
                        value_142 = value_144
                    else:
                        with _roots.heap.scope_context:
                            try:
                                value_145 = 0.0
                                value_146 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_145,))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_147 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                            _stmt_stack[-1].append(value_147)
                            value_148 = value_147
                        value_149 = _Cell(value_148)
                        _stmt_stack[-1].append(value_149)
                        value_150 = local_t2p_l70063_e321fe9dc2_13
                        value_151 = _Cell(value_150)
                        _stmt_stack[-1].append(value_151)
                        value_152 = _Cell("element")
                        _stmt_stack[-1].append(value_152)
                        value_153 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_151, value_152)
                        _stmt_stack[-1].append(value_153)
                        value_154 = _Cell(value_153)
                        _stmt_stack[-1].append(value_154)
                        value_155 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_149, value_154)
                        value_156 = value_155
                        value_157 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_156,))
                        _stmt_stack[-1].append(value_157)
                        value_142 = value_157
                    value_158 = _roots.keep(value_142)
                value_159 = _Cell(value_158)
                _stmt_stack[-1].append(value_159)
                value_160 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_159)
                if value_160:
                    _stmt_stack.append([])
                    try:
                        value_161 = _Cell("Error")
                        _stmt_stack[-1].append(value_161)
                        value_162 = _Cell(True)
                        _stmt_stack[-1].append(value_162)
                        value_163 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_39_1a52f8e818(state, value_161, value_162)
                        _stmt_stack[-1].append(value_163)
                        value_164 = _Cell(value_163)
                        _stmt_stack[-1].append(value_164)
                        value_165 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_165)
                        value_166 = _Cell(value_165)
                        _stmt_stack[-1].append(value_166)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_167 = "The argument must be a React element, but you passed "
                                value_168 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_167,))
                                _stmt_stack[-1].append(value_168)
                                value_169 = _Cell(value_168)
                                _stmt_stack[-1].append(value_169)
                                value_170 = local_t2p_l70063_e321fe9dc2_13
                                value_171 = _Cell(value_170)
                                _stmt_stack[-1].append(value_171)
                                value_172 = _Cell("element")
                                _stmt_stack[-1].append(value_172)
                                value_173 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_171, value_172)
                                _stmt_stack[-1].append(value_173)
                                value_174 = _Cell(value_173)
                                _stmt_stack[-1].append(value_174)
                                value_175 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_169, value_174)
                                _stmt_stack[-1].append(value_175)
                                value_176 = _Cell(value_175)
                                _stmt_stack[-1].append(value_176)
                                value_177 = "."
                                value_178 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_177,))
                                _stmt_stack[-1].append(value_178)
                                value_179 = _Cell(value_178)
                                _stmt_stack[-1].append(value_179)
                                value_180 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_176, value_179)
                                _stmt_stack[-1].append(value_180)
                                value_181 = _Cell(value_180)
                                _stmt_stack[-1].append(value_181)
                                value_182 = _roots.keep(_Vector([value_181], 1))
                                local_t2p_l70074_53afaf722d_182 = _roots.bind(_Cell(value_182))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_184 = _roots.keep(local_t2p_l70074_53afaf722d_182)
                            value_185 = value_184
                        value_186 = _Cell(value_185)
                        _stmt_stack[-1].append(value_186)
                        value_187 = _Cell("Error")
                        _stmt_stack[-1].append(value_187)
                        value_188 = _Cell(True)
                        _stmt_stack[-1].append(value_188)
                        value_189 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_164, value_166, value_186, value_187, value_188)
                        _stmt_stack[-1].append(value_189)
                        raise _Thrown("_exception_722c8d56560652", value_189, True)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_190 = local_t2p_l70066_13875e5c3a_40.get()
                _stmt_stack[-1].append(value_190)
                value_191 = _Cell(value_190)
                _stmt_stack[-1].append(value_191)
                value_192 = local_t2p_l70053_a09c1c9aa5_0.get()
                _stmt_stack[-1].append(value_192)
                value_193 = _Cell(value_192)
                _stmt_stack[-1].append(value_193)
                value_194 = _Cell("assign")
                _stmt_stack[-1].append(value_194)
                value_195 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_193, value_194)
                _stmt_stack[-1].append(value_195)
                value_196 = _Cell(value_195)
                _stmt_stack[-1].append(value_196)
                value_197 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_197)
                value_198 = _Cell(value_197)
                _stmt_stack[-1].append(value_198)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_199 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
                                _stmt_stack[-1].append(value_199)
                                local_t2p_l70075_147dfa0613_199 = value_199
                                _roots.scopes[-1].append(local_t2p_l70075_147dfa0613_199)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_201 = local_t2p_l70075_147dfa0613_199
                            value_202 = _storage._copy_722c8d56560652(value_201, False)
                            _stmt_stack[-1].append(value_202)
                            value_203 = value_202
                        value_204 = _Cell(value_203)
                        _stmt_stack[-1].append(value_204)
                        value_205 = local_t2p_l70063_e321fe9dc2_13
                        value_206 = _Cell(value_205)
                        _stmt_stack[-1].append(value_206)
                        value_207 = _Cell("element")
                        _stmt_stack[-1].append(value_207)
                        value_208 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_206, value_207)
                        _stmt_stack[-1].append(value_208)
                        value_209 = _Cell(value_208)
                        _stmt_stack[-1].append(value_209)
                        value_210 = _Cell("props")
                        _stmt_stack[-1].append(value_210)
                        value_211 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_209, value_210)
                        _stmt_stack[-1].append(value_211)
                        value_212 = _Cell(value_211)
                        _stmt_stack[-1].append(value_212)
                        value_213 = _roots.keep(_Vector([value_204, value_212], 2))
                        local_t2p_l70076_b40c37df15_213 = _roots.bind(_Cell(value_213))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_215 = _roots.keep(local_t2p_l70076_b40c37df15_213)
                    value_216 = value_215
                value_217 = _Cell(value_216)
                _stmt_stack[-1].append(value_217)
                value_218 = _Cell("assign")
                _stmt_stack[-1].append(value_218)
                value_219 = _Cell(True)
                _stmt_stack[-1].append(value_219)
                value_220 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_196, value_198, value_217, value_218, value_219)
                _stmt_stack[-1].append(value_220)
                value_221 = _Cell(value_220)
                _stmt_stack[-1].append(value_221)
                value_222 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_191, value_221)
            except (_Return, _Thrown) as _stmt_error:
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
                value_223 = local_t2p_l70067_862b9f8582_49.get()
                _stmt_stack[-1].append(value_223)
                value_224 = _Cell(value_223)
                _stmt_stack[-1].append(value_224)
                value_225 = local_t2p_l70063_e321fe9dc2_13
                value_226 = _Cell(value_225)
                _stmt_stack[-1].append(value_226)
                value_227 = _Cell("element")
                _stmt_stack[-1].append(value_227)
                value_228 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_226, value_227)
                _stmt_stack[-1].append(value_228)
                value_229 = _Cell(value_228)
                _stmt_stack[-1].append(value_229)
                value_230 = _Cell("key")
                _stmt_stack[-1].append(value_230)
                value_231 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_229, value_230)
                _stmt_stack[-1].append(value_231)
                value_232 = _Cell(value_231)
                _stmt_stack[-1].append(value_232)
                value_233 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_224, value_232)
            except (_Return, _Thrown) as _stmt_error:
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
                value_234 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                _stmt_stack[-1].append(value_234)
                value_235 = _Cell(value_234)
                _stmt_stack[-1].append(value_235)
                value_236 = local_t2p_l70064_6b7b286156_22.get()
                _stmt_stack[-1].append(value_236)
                value_237 = _Cell(value_236)
                _stmt_stack[-1].append(value_237)
                value_238 = _Cell("config")
                _stmt_stack[-1].append(value_238)
                value_239 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_237, value_238)
                _stmt_stack[-1].append(value_239)
                value_240 = _Cell(value_239)
                _stmt_stack[-1].append(value_240)
                value_241 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsLooseEqual_118140____381cfa57de(state, value_235, value_240)
                value_242 = not (value_241)
                value_243 = value_242
                value_244 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_243,))
                _stmt_stack[-1].append(value_244)
                value_245 = _Cell(value_244)
                _stmt_stack[-1].append(value_245)
                value_246 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_245)
                if value_246:
                    with _roots.heap.statement_context:
                        with _roots.heap.scope_context:
                            with _roots.heap.statement_context:
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        def value_247():
                                            with _roots.heap.scope_context:
                                                with _roots.heap.statement_context:
                                                    with _roots.heap.scope_context:
                                                        try:
                                                            value_248 = 0.0
                                                            value_249 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_248,))
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        value_250 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                        _stmt_stack[-1].append(value_250)
                                                        value_251 = value_250
                                                    value_252 = _Cell(value_251)
                                                    _stmt_stack[-1].append(value_252)
                                                    value_253 = local_t2p_l70064_6b7b286156_22.get()
                                                    _stmt_stack[-1].append(value_253)
                                                    value_254 = _Cell(value_253)
                                                    _stmt_stack[-1].append(value_254)
                                                    value_255 = _Cell("config")
                                                    _stmt_stack[-1].append(value_255)
                                                    value_256 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_254, value_255)
                                                    _stmt_stack[-1].append(value_256)
                                                    value_257 = _Cell(value_256)
                                                    _stmt_stack[-1].append(value_257)
                                                    value_258 = _Cell("key")
                                                    _stmt_stack[-1].append(value_258)
                                                    value_259 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_257, value_258)
                                                    _stmt_stack[-1].append(value_259)
                                                    value_260 = _Cell(value_259)
                                                    _stmt_stack[-1].append(value_260)
                                                    value_261 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_252, value_260)
                                                    value_262 = not (value_261)
                                                    value_263 = value_262
                                                    value_264 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_263,))
                                                    _stmt_stack[-1].append(value_264)
                                                    local_t2p_l70077_73b7f94d7f_264 = value_264
                                                    _roots.scopes[-1].append(local_t2p_l70077_73b7f94d7f_264)
                                                value_266 = local_t2p_l70077_73b7f94d7f_264
                                                value_267 = _storage._copy_722c8d56560652(value_266, False)
                                                _stmt_stack[-1].append(value_267)
                                                value_268 = _Cell(value_267)
                                                _stmt_stack[-1].append(value_268)
                                                value_269 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_268)
                                                if value_269:
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_271 = ""
                                                                value_272 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_271,))
                                                                _stmt_stack[-1].append(value_272)
                                                                value_273 = _Cell(value_272)
                                                                _stmt_stack[-1].append(value_273)
                                                                value_274 = local_t2p_l70064_6b7b286156_22.get()
                                                                _stmt_stack[-1].append(value_274)
                                                                value_275 = _Cell(value_274)
                                                                _stmt_stack[-1].append(value_275)
                                                                value_276 = _Cell("config")
                                                                _stmt_stack[-1].append(value_276)
                                                                value_277 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_275, value_276)
                                                                _stmt_stack[-1].append(value_277)
                                                                value_278 = _Cell(value_277)
                                                                _stmt_stack[-1].append(value_278)
                                                                value_279 = _Cell("key")
                                                                _stmt_stack[-1].append(value_279)
                                                                value_280 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_278, value_279)
                                                                _stmt_stack[-1].append(value_280)
                                                                value_281 = _Cell(value_280)
                                                                _stmt_stack[-1].append(value_281)
                                                                value_282 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_273, value_281)
                                                                _stmt_stack[-1].append(value_282)
                                                                local_t2p_l70078_46541e6c39_282 = value_282
                                                                _roots.scopes[-1].append(local_t2p_l70078_46541e6c39_282)
                                                            with _roots.heap.statement_context:
                                                                value_284 = local_t2p_l70067_862b9f8582_49.get()
                                                                _stmt_stack[-1].append(value_284)
                                                                value_285 = _Cell(value_284)
                                                                _stmt_stack[-1].append(value_285)
                                                                value_286 = local_t2p_l70078_46541e6c39_282
                                                                value_287 = _storage._copy_722c8d56560652(value_286, False)
                                                                _stmt_stack[-1].append(value_287)
                                                                value_288 = _Cell(value_287)
                                                                _stmt_stack[-1].append(value_288)
                                                                value_289 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_285, value_288)
                                                            value_290 = local_t2p_l70078_46541e6c39_282
                                                            value_291 = _storage._copy_722c8d56560652(value_290, False)
                                                            _stmt_stack[-1].append(value_291)
                                                            value_292 = value_291
                                                        value_293 = _roots.keep(value_292)
                                                    value_270 = value_293
                                                else:
                                                    value_294 = local_t2p_l70077_73b7f94d7f_264
                                                    value_295 = _storage._copy_722c8d56560652(value_294, False)
                                                    _stmt_stack[-1].append(value_295)
                                                    value_270 = value_295
                                                value_296 = _roots.keep(value_270)
                                            return value_296
                                        value_297 = _roots.keep(value_247())
                                    value_298 = local_t2p_l70064_6b7b286156_22.get()
                                    _stmt_stack[-1].append(value_298)
                                    value_299 = _Cell(value_298)
                                    _stmt_stack[-1].append(value_299)
                                    value_300 = _Cell("config")
                                    _stmt_stack[-1].append(value_300)
                                    value_301 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_299, value_300)
                                    _stmt_stack[-1].append(value_301)
                                    value_302 = value_301
                                value_303 = _Cell(value_302)
                                _stmt_stack[-1].append(value_303)
                                value_304 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsForInStart_315618____9b34f5d60d(state, value_303)
                                _stmt_stack[-1].append(value_304)
                                local_t2p_l70079_a61d3df191_304 = _roots.bind(_Cell(value_304))
                            with _roots.heap.statement_context:
                                while True:
                                    _stmt_stack.append([])
                                    try:
                                        value_306 = local_t2p_l70079_a61d3df191_304.get()
                                        _stmt_stack[-1].append(value_306)
                                        value_307 = _storage._copy_722c8d56560652(value_306, False)
                                        _stmt_stack[-1].append(value_307)
                                        value_308 = _Cell(value_307)
                                        _stmt_stack[-1].append(value_308)
                                        value_309 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsForInNext_319420____b5da7105ac(state, value_308)
                                        value_310 = value_309
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    if not value_310:
                                        break
                                    try:
                                        def value_311():
                                            _stmt_stack.append([])
                                            try:
                                                value_312 = local_t2p_l70068_bab277b19a_58.get()
                                                _stmt_stack[-1].append(value_312)
                                                value_313 = _Cell(value_312)
                                                _stmt_stack[-1].append(value_313)
                                                value_314 = local_t2p_l70079_a61d3df191_304.get()
                                                _stmt_stack[-1].append(value_314)
                                                value_315 = _storage._copy_722c8d56560652(value_314, False)
                                                _stmt_stack[-1].append(value_315)
                                                value_316 = _Cell(value_315)
                                                _stmt_stack[-1].append(value_316)
                                                value_317 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsForInValue_319996____3dbe6c9bc2(state, value_316)
                                                _stmt_stack[-1].append(value_317)
                                                value_318 = _Cell(value_317)
                                                _stmt_stack[-1].append(value_318)
                                                value_319 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_313, value_318)
                                            except (_Return, _Thrown) as _stmt_error:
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
                                                    with _roots.heap.statement_context:
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_320 = local_t2p_l70054_24b82408a6_1.get()
                                                                _stmt_stack[-1].append(value_320)
                                                                value_321 = _Cell(value_320)
                                                                _stmt_stack[-1].append(value_321)
                                                                value_322 = _Cell("hasOwnProperty")
                                                                _stmt_stack[-1].append(value_322)
                                                                value_323 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_321, value_322)
                                                                _stmt_stack[-1].append(value_323)
                                                                local_t2p_l70080_c4764e3f80_323 = value_323
                                                                _roots.scopes[-1].append(local_t2p_l70080_c4764e3f80_323)
                                                            with _roots.heap.statement_context:
                                                                value_325 = local_t2p_l70080_c4764e3f80_323
                                                                value_326 = _storage._copy_722c8d56560652(value_325, False)
                                                                _stmt_stack[-1].append(value_326)
                                                                value_327 = _Cell(value_326)
                                                                _stmt_stack[-1].append(value_327)
                                                                value_328 = "call"
                                                                value_329 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_328,))
                                                                _stmt_stack[-1].append(value_329)
                                                                value_330 = _Cell(value_329)
                                                                _stmt_stack[-1].append(value_330)
                                                                value_331 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_327, value_330)
                                                                _stmt_stack[-1].append(value_331)
                                                                local_t2p_l70081_b7898d8ac1_331 = value_331
                                                                _roots.scopes[-1].append(local_t2p_l70081_b7898d8ac1_331)
                                                            with _roots.heap.statement_context:
                                                                value_333 = local_t2p_l70080_c4764e3f80_323
                                                                value_334 = _storage._copy_722c8d56560652(value_333, False)
                                                                _stmt_stack[-1].append(value_334)
                                                                value_335 = _Cell(value_334)
                                                                _stmt_stack[-1].append(value_335)
                                                                value_336 = local_t2p_l70081_b7898d8ac1_331
                                                                value_337 = _storage._copy_722c8d56560652(value_336, False)
                                                                _stmt_stack[-1].append(value_337)
                                                                value_338 = _Cell(value_337)
                                                                _stmt_stack[-1].append(value_338)
                                                                value_339 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_335, value_338)
                                                                _stmt_stack[-1].append(value_339)
                                                                local_t2p_l70082_3f48ec589b_339 = value_339
                                                                _roots.scopes[-1].append(local_t2p_l70082_3f48ec589b_339)
                                                            value_341 = local_t2p_l70082_3f48ec589b_339
                                                            value_342 = _storage._copy_722c8d56560652(value_341, False)
                                                            _stmt_stack[-1].append(value_342)
                                                            value_343 = _Cell(value_342)
                                                            _stmt_stack[-1].append(value_343)
                                                            value_344 = local_t2p_l70080_c4764e3f80_323
                                                            value_345 = _storage._copy_722c8d56560652(value_344, False)
                                                            _stmt_stack[-1].append(value_345)
                                                            value_346 = _Cell(value_345)
                                                            _stmt_stack[-1].append(value_346)
                                                            value_347 = local_t2p_l70081_b7898d8ac1_331
                                                            value_348 = _storage._copy_722c8d56560652(value_347, False)
                                                            _stmt_stack[-1].append(value_348)
                                                            value_349 = _Cell(value_348)
                                                            _stmt_stack[-1].append(value_349)
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.statement_context:
                                                                    value_350 = local_t2p_l70064_6b7b286156_22.get()
                                                                    _stmt_stack[-1].append(value_350)
                                                                    value_351 = _Cell(value_350)
                                                                    _stmt_stack[-1].append(value_351)
                                                                    value_352 = _Cell("config")
                                                                    _stmt_stack[-1].append(value_352)
                                                                    value_353 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_351, value_352)
                                                                    _stmt_stack[-1].append(value_353)
                                                                    value_354 = _Cell(value_353)
                                                                    _stmt_stack[-1].append(value_354)
                                                                    value_355 = local_t2p_l70068_bab277b19a_58.get()
                                                                    _stmt_stack[-1].append(value_355)
                                                                    value_356 = _Cell(value_355)
                                                                    _stmt_stack[-1].append(value_356)
                                                                    value_357 = _Cell("propName")
                                                                    _stmt_stack[-1].append(value_357)
                                                                    value_358 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_356, value_357)
                                                                    _stmt_stack[-1].append(value_358)
                                                                    value_359 = _Cell(value_358)
                                                                    _stmt_stack[-1].append(value_359)
                                                                    value_360 = _roots.keep(_Vector([value_354, value_359], 2))
                                                                    local_t2p_l70083_12d88601cf_360 = _roots.bind(_Cell(value_360))
                                                                value_362 = _roots.keep(local_t2p_l70083_12d88601cf_360)
                                                                value_363 = value_362
                                                            value_364 = _Cell(value_363)
                                                            _stmt_stack[-1].append(value_364)
                                                            value_365 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_343, value_346, value_349, value_364)
                                                            _stmt_stack[-1].append(value_365)
                                                            value_366 = value_365
                                                        value_367 = _Cell(value_366)
                                                        _stmt_stack[-1].append(value_367)
                                                        value_368 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_367)
                                                        value_369 = not (value_368)
                                                        value_370 = value_369
                                                        value_371 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_370,))
                                                        _stmt_stack[-1].append(value_371)
                                                        local_t2p_l70084_c165c049a5_371 = _roots.bind(_Cell(value_371))
                                                    with _roots.heap.statement_context:
                                                        while True:
                                                            try:
                                                                value_373 = True
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            if not value_373:
                                                                break
                                                            try:
                                                                with _roots.heap.statement_context:
                                                                    value_374 = local_t2p_l70084_c165c049a5_371.get()
                                                                    _stmt_stack[-1].append(value_374)
                                                                    value_375 = _storage._copy_722c8d56560652(value_374, False)
                                                                    _stmt_stack[-1].append(value_375)
                                                                    value_376 = _Cell(value_375)
                                                                    _stmt_stack[-1].append(value_376)
                                                                    value_377 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_376)
                                                                    value_378 = not (value_377)
                                                                    if value_378:
                                                                        with _roots.heap.statement_context:
                                                                            value_379 = "key"
                                                                            value_380 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_379,))
                                                                            _stmt_stack[-1].append(value_380)
                                                                            value_381 = _Cell(value_380)
                                                                            _stmt_stack[-1].append(value_381)
                                                                            value_382 = local_t2p_l70068_bab277b19a_58.get()
                                                                            _stmt_stack[-1].append(value_382)
                                                                            value_383 = _Cell(value_382)
                                                                            _stmt_stack[-1].append(value_383)
                                                                            value_384 = _Cell("propName")
                                                                            _stmt_stack[-1].append(value_384)
                                                                            value_385 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_383, value_384)
                                                                            _stmt_stack[-1].append(value_385)
                                                                            value_386 = _Cell(value_385)
                                                                            _stmt_stack[-1].append(value_386)
                                                                            value_387 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_381, value_386)
                                                                            value_388 = value_387
                                                                            value_389 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_388,))
                                                                            _stmt_stack[-1].append(value_389)
                                                                            local_t2p_l70084_c165c049a5_371.value = _storage._store_722c8d56560652(local_t2p_l70084_c165c049a5_371.value, value_389)
                                                                    else:
                                                                        with _roots.heap.statement_context:
                                                                            raise _Break()
                                                                with _roots.heap.statement_context:
                                                                    value_390 = local_t2p_l70084_c165c049a5_371.get()
                                                                    _stmt_stack[-1].append(value_390)
                                                                    value_391 = _storage._copy_722c8d56560652(value_390, False)
                                                                    _stmt_stack[-1].append(value_391)
                                                                    value_392 = _Cell(value_391)
                                                                    _stmt_stack[-1].append(value_392)
                                                                    value_393 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_392)
                                                                    value_394 = not (value_393)
                                                                    if value_394:
                                                                        with _roots.heap.statement_context:
                                                                            value_395 = "__self"
                                                                            value_396 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_395,))
                                                                            _stmt_stack[-1].append(value_396)
                                                                            value_397 = _Cell(value_396)
                                                                            _stmt_stack[-1].append(value_397)
                                                                            value_398 = local_t2p_l70068_bab277b19a_58.get()
                                                                            _stmt_stack[-1].append(value_398)
                                                                            value_399 = _Cell(value_398)
                                                                            _stmt_stack[-1].append(value_399)
                                                                            value_400 = _Cell("propName")
                                                                            _stmt_stack[-1].append(value_400)
                                                                            value_401 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_399, value_400)
                                                                            _stmt_stack[-1].append(value_401)
                                                                            value_402 = _Cell(value_401)
                                                                            _stmt_stack[-1].append(value_402)
                                                                            value_403 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_397, value_402)
                                                                            value_404 = value_403
                                                                            value_405 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_404,))
                                                                            _stmt_stack[-1].append(value_405)
                                                                            local_t2p_l70084_c165c049a5_371.value = _storage._store_722c8d56560652(local_t2p_l70084_c165c049a5_371.value, value_405)
                                                                    else:
                                                                        with _roots.heap.statement_context:
                                                                            raise _Break()
                                                                with _roots.heap.statement_context:
                                                                    value_406 = local_t2p_l70084_c165c049a5_371.get()
                                                                    _stmt_stack[-1].append(value_406)
                                                                    value_407 = _storage._copy_722c8d56560652(value_406, False)
                                                                    _stmt_stack[-1].append(value_407)
                                                                    value_408 = _Cell(value_407)
                                                                    _stmt_stack[-1].append(value_408)
                                                                    value_409 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_408)
                                                                    value_410 = not (value_409)
                                                                    if value_410:
                                                                        with _roots.heap.statement_context:
                                                                            value_411 = "__source"
                                                                            value_412 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_411,))
                                                                            _stmt_stack[-1].append(value_412)
                                                                            value_413 = _Cell(value_412)
                                                                            _stmt_stack[-1].append(value_413)
                                                                            value_414 = local_t2p_l70068_bab277b19a_58.get()
                                                                            _stmt_stack[-1].append(value_414)
                                                                            value_415 = _Cell(value_414)
                                                                            _stmt_stack[-1].append(value_415)
                                                                            value_416 = _Cell("propName")
                                                                            _stmt_stack[-1].append(value_416)
                                                                            value_417 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_415, value_416)
                                                                            _stmt_stack[-1].append(value_417)
                                                                            value_418 = _Cell(value_417)
                                                                            _stmt_stack[-1].append(value_418)
                                                                            value_419 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_413, value_418)
                                                                            value_420 = value_419
                                                                            value_421 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_420,))
                                                                            _stmt_stack[-1].append(value_421)
                                                                            local_t2p_l70084_c165c049a5_371.value = _storage._store_722c8d56560652(local_t2p_l70084_c165c049a5_371.value, value_421)
                                                                    else:
                                                                        with _roots.heap.statement_context:
                                                                            raise _Break()
                                                                with _roots.heap.statement_context:
                                                                    value_422 = local_t2p_l70084_c165c049a5_371.get()
                                                                    _stmt_stack[-1].append(value_422)
                                                                    value_423 = _storage._copy_722c8d56560652(value_422, False)
                                                                    _stmt_stack[-1].append(value_423)
                                                                    value_424 = _Cell(value_423)
                                                                    _stmt_stack[-1].append(value_424)
                                                                    value_425 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_424)
                                                                    value_426 = not (value_425)
                                                                    if value_426:
                                                                        with _roots.heap.statement_context:
                                                                            with _roots.heap.scope_context:
                                                                                with _roots.heap.statement_context:
                                                                                    value_427 = "ref"
                                                                                    value_428 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_427,))
                                                                                    _stmt_stack[-1].append(value_428)
                                                                                    value_429 = _Cell(value_428)
                                                                                    _stmt_stack[-1].append(value_429)
                                                                                    value_430 = local_t2p_l70068_bab277b19a_58.get()
                                                                                    _stmt_stack[-1].append(value_430)
                                                                                    value_431 = _Cell(value_430)
                                                                                    _stmt_stack[-1].append(value_431)
                                                                                    value_432 = _Cell("propName")
                                                                                    _stmt_stack[-1].append(value_432)
                                                                                    value_433 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_431, value_432)
                                                                                    _stmt_stack[-1].append(value_433)
                                                                                    value_434 = _Cell(value_433)
                                                                                    _stmt_stack[-1].append(value_434)
                                                                                    value_435 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_429, value_434)
                                                                                    value_436 = value_435
                                                                                    value_437 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_436,))
                                                                                    _stmt_stack[-1].append(value_437)
                                                                                    local_t2p_l70085_c7d95a2170_437 = value_437
                                                                                    _roots.scopes[-1].append(local_t2p_l70085_c7d95a2170_437)
                                                                                value_439 = local_t2p_l70085_c7d95a2170_437
                                                                                value_440 = _storage._copy_722c8d56560652(value_439, False)
                                                                                _stmt_stack[-1].append(value_440)
                                                                                value_441 = _Cell(value_440)
                                                                                _stmt_stack[-1].append(value_441)
                                                                                value_442 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_441)
                                                                                if value_442:
                                                                                    def value_444():
                                                                                        with _roots.heap.scope_context:
                                                                                            try:
                                                                                                value_445 = 0.0
                                                                                                value_446 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_445,))
                                                                                            finally:
                                                                                                if _stmt_heap.tables:
                                                                                                    _stmt_heap.work += 1
                                                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                        _stmt_heap.collect()
                                                                                            value_447 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                                                            _stmt_stack[-1].append(value_447)
                                                                                            value_448 = value_447
                                                                                        return value_448
                                                                                    value_449 = _roots.keep(value_444())
                                                                                    value_450 = _Cell(value_449)
                                                                                    _stmt_stack[-1].append(value_450)
                                                                                    value_451 = local_t2p_l70064_6b7b286156_22.get()
                                                                                    _stmt_stack[-1].append(value_451)
                                                                                    value_452 = _Cell(value_451)
                                                                                    _stmt_stack[-1].append(value_452)
                                                                                    value_453 = _Cell("config")
                                                                                    _stmt_stack[-1].append(value_453)
                                                                                    value_454 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_452, value_453)
                                                                                    _stmt_stack[-1].append(value_454)
                                                                                    value_455 = _Cell(value_454)
                                                                                    _stmt_stack[-1].append(value_455)
                                                                                    value_456 = _Cell("ref")
                                                                                    _stmt_stack[-1].append(value_456)
                                                                                    value_457 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_455, value_456)
                                                                                    _stmt_stack[-1].append(value_457)
                                                                                    value_458 = _Cell(value_457)
                                                                                    _stmt_stack[-1].append(value_458)
                                                                                    value_459 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_450, value_458)
                                                                                    value_460 = value_459
                                                                                    value_461 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_460,))
                                                                                    _stmt_stack[-1].append(value_461)
                                                                                    value_443 = value_461
                                                                                else:
                                                                                    value_462 = local_t2p_l70085_c7d95a2170_437
                                                                                    value_463 = _storage._copy_722c8d56560652(value_462, False)
                                                                                    _stmt_stack[-1].append(value_463)
                                                                                    value_443 = value_463
                                                                                value_464 = _roots.keep(value_443)
                                                                            local_t2p_l70084_c165c049a5_371.value = _storage._store_722c8d56560652(local_t2p_l70084_c165c049a5_371.value, value_464)
                                                                    else:
                                                                        with _roots.heap.statement_context:
                                                                            raise _Break()
                                                                with _roots.heap.statement_context:
                                                                    value_465 = local_t2p_l70084_c165c049a5_371.get()
                                                                    _stmt_stack[-1].append(value_465)
                                                                    value_466 = _storage._copy_722c8d56560652(value_465, False)
                                                                    _stmt_stack[-1].append(value_466)
                                                                    value_467 = _Cell(value_466)
                                                                    _stmt_stack[-1].append(value_467)
                                                                    value_468 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_467)
                                                                    value_469 = not (value_468)
                                                                    if value_469:
                                                                        with _roots.heap.statement_context:
                                                                            with _roots.heap.scope_context:
                                                                                with _roots.heap.statement_context:
                                                                                    value_470 = local_t2p_l70066_13875e5c3a_40.get()
                                                                                    _stmt_stack[-1].append(value_470)
                                                                                    value_471 = _Cell(value_470)
                                                                                    _stmt_stack[-1].append(value_471)
                                                                                    value_472 = _Cell("props")
                                                                                    _stmt_stack[-1].append(value_472)
                                                                                    value_473 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_471, value_472)
                                                                                    _stmt_stack[-1].append(value_473)
                                                                                    local_t2p_l70086_b19dab5d12_473 = value_473
                                                                                    _roots.scopes[-1].append(local_t2p_l70086_b19dab5d12_473)
                                                                                with _roots.heap.statement_context:
                                                                                    value_475 = local_t2p_l70068_bab277b19a_58.get()
                                                                                    _stmt_stack[-1].append(value_475)
                                                                                    value_476 = _Cell(value_475)
                                                                                    _stmt_stack[-1].append(value_476)
                                                                                    value_477 = _Cell("propName")
                                                                                    _stmt_stack[-1].append(value_477)
                                                                                    value_478 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_476, value_477)
                                                                                    _stmt_stack[-1].append(value_478)
                                                                                    local_t2p_l70087_9c1ec48767_478 = value_478
                                                                                    _roots.scopes[-1].append(local_t2p_l70087_9c1ec48767_478)
                                                                                with _roots.heap.scope_context:
                                                                                    with _roots.heap.statement_context:
                                                                                        value_480 = local_t2p_l70064_6b7b286156_22.get()
                                                                                        _stmt_stack[-1].append(value_480)
                                                                                        value_481 = _Cell(value_480)
                                                                                        _stmt_stack[-1].append(value_481)
                                                                                        value_482 = _Cell("config")
                                                                                        _stmt_stack[-1].append(value_482)
                                                                                        value_483 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_481, value_482)
                                                                                        _stmt_stack[-1].append(value_483)
                                                                                        value_484 = _Cell(value_483)
                                                                                        _stmt_stack[-1].append(value_484)
                                                                                        value_485 = local_t2p_l70068_bab277b19a_58.get()
                                                                                        _stmt_stack[-1].append(value_485)
                                                                                        value_486 = _Cell(value_485)
                                                                                        _stmt_stack[-1].append(value_486)
                                                                                        value_487 = _Cell("propName")
                                                                                        _stmt_stack[-1].append(value_487)
                                                                                        value_488 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_486, value_487)
                                                                                        _stmt_stack[-1].append(value_488)
                                                                                        value_489 = _Cell(value_488)
                                                                                        _stmt_stack[-1].append(value_489)
                                                                                        value_490 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_484, value_489)
                                                                                        _stmt_stack[-1].append(value_490)
                                                                                        local_t2p_l70088_d4c7ee52dc_490 = value_490
                                                                                        _roots.scopes[-1].append(local_t2p_l70088_d4c7ee52dc_490)
                                                                                    with _roots.heap.statement_context:
                                                                                        value_492 = local_t2p_l70086_b19dab5d12_473
                                                                                        value_493 = _storage._copy_722c8d56560652(value_492, False)
                                                                                        _stmt_stack[-1].append(value_493)
                                                                                        value_494 = _Cell(value_493)
                                                                                        _stmt_stack[-1].append(value_494)
                                                                                        value_495 = local_t2p_l70087_9c1ec48767_478
                                                                                        value_496 = _storage._copy_722c8d56560652(value_495, False)
                                                                                        _stmt_stack[-1].append(value_496)
                                                                                        value_497 = _Cell(value_496)
                                                                                        _stmt_stack[-1].append(value_497)
                                                                                        value_498 = local_t2p_l70088_d4c7ee52dc_490
                                                                                        value_499 = _storage._copy_722c8d56560652(value_498, False)
                                                                                        _stmt_stack[-1].append(value_499)
                                                                                        value_500 = _Cell(value_499)
                                                                                        _stmt_stack[-1].append(value_500)
                                                                                        value_501 = _Cell(True)
                                                                                        _stmt_stack[-1].append(value_501)
                                                                                        value_502 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_494, value_497, value_500, value_501)
                                                                                    value_503 = local_t2p_l70088_d4c7ee52dc_490
                                                                                    value_504 = _storage._copy_722c8d56560652(value_503, False)
                                                                                    _stmt_stack[-1].append(value_504)
                                                                                    value_505 = value_504
                                                                                value_506 = _roots.keep(value_505)
                                                                            local_t2p_l70084_c165c049a5_371.value = _storage._store_722c8d56560652(local_t2p_l70084_c165c049a5_371.value, value_506)
                                                                    else:
                                                                        with _roots.heap.statement_context:
                                                                            raise _Break()
                                                                with _roots.heap.statement_context:
                                                                    raise _Break()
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
                                                    value_507 = local_t2p_l70084_c165c049a5_371.get()
                                                    _stmt_stack[-1].append(value_507)
                                                    value_508 = _storage._copy_722c8d56560652(value_507, False)
                                                    _stmt_stack[-1].append(value_508)
                                                    value_509 = value_508
                                        value_311()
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
            _stmt_stack.append([])
            try:
                value_510 = local_t2p_l70068_bab277b19a_58.get()
                _stmt_stack[-1].append(value_510)
                value_511 = _Cell(value_510)
                _stmt_stack[-1].append(value_511)
                value_512 = local_t2p_l70071_c6354078a5_85.get()
                _stmt_stack[-1].append(value_512)
                value_513 = _Cell(value_512)
                _stmt_stack[-1].append(value_513)
                value_514 = _Cell("arguments")
                _stmt_stack[-1].append(value_514)
                value_515 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_513, value_514)
                _stmt_stack[-1].append(value_515)
                value_516 = _Cell(value_515)
                _stmt_stack[-1].append(value_516)
                value_517 = _Cell("length")
                _stmt_stack[-1].append(value_517)
                value_518 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_516, value_517)
                _stmt_stack[-1].append(value_518)
                value_519 = _Cell(value_518)
                _stmt_stack[-1].append(value_519)
                value_520 = 2.0
                value_521 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_520,))
                _stmt_stack[-1].append(value_521)
                value_522 = _Cell(value_521)
                _stmt_stack[-1].append(value_522)
                value_523 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSubtract_370274____164f16eac9(state, value_519, value_522)
                _stmt_stack[-1].append(value_523)
                value_524 = _Cell(value_523)
                _stmt_stack[-1].append(value_524)
                value_525 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_511, value_524)
            except (_Return, _Thrown) as _stmt_error:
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
                value_526 = 1.0
                value_527 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_526,))
                _stmt_stack[-1].append(value_527)
                value_528 = _Cell(value_527)
                _stmt_stack[-1].append(value_528)
                value_529 = local_t2p_l70068_bab277b19a_58.get()
                _stmt_stack[-1].append(value_529)
                value_530 = _Cell(value_529)
                _stmt_stack[-1].append(value_530)
                value_531 = _Cell("propName")
                _stmt_stack[-1].append(value_531)
                value_532 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_530, value_531)
                _stmt_stack[-1].append(value_532)
                value_533 = _Cell(value_532)
                _stmt_stack[-1].append(value_533)
                value_534 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_528, value_533)
                value_535 = value_534
                value_536 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_535,))
                _stmt_stack[-1].append(value_536)
                value_537 = _Cell(value_536)
                _stmt_stack[-1].append(value_537)
                value_538 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_537)
                if value_538:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_539 = local_t2p_l70066_13875e5c3a_40.get()
                                _stmt_stack[-1].append(value_539)
                                value_540 = _Cell(value_539)
                                _stmt_stack[-1].append(value_540)
                                value_541 = _Cell("props")
                                _stmt_stack[-1].append(value_541)
                                value_542 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_540, value_541)
                                _stmt_stack[-1].append(value_542)
                                local_t2p_l70089_f5658d0e96_542 = value_542
                                _roots.scopes[-1].append(local_t2p_l70089_f5658d0e96_542)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_544 = "children"
                                value_545 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_544,))
                                local_t2p_l70090_c3841be3b9_545 = value_545
                                _roots.scopes[-1].append(local_t2p_l70090_c3841be3b9_545)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_547 = local_t2p_l70065_34ad45e937_31
                                    value_548 = _Cell(value_547)
                                    _stmt_stack[-1].append(value_548)
                                    value_549 = _Cell("children")
                                    _stmt_stack[-1].append(value_549)
                                    value_550 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_548, value_549)
                                    _stmt_stack[-1].append(value_550)
                                    local_t2p_l70091_99a5e5ad9c_550 = value_550
                                    _roots.scopes[-1].append(local_t2p_l70091_99a5e5ad9c_550)
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_552 = local_t2p_l70089_f5658d0e96_542
                                    value_553 = _storage._copy_722c8d56560652(value_552, False)
                                    _stmt_stack[-1].append(value_553)
                                    value_554 = _Cell(value_553)
                                    _stmt_stack[-1].append(value_554)
                                    value_555 = local_t2p_l70090_c3841be3b9_545
                                    value_556 = _storage._copy_722c8d56560652(value_555, False)
                                    _stmt_stack[-1].append(value_556)
                                    value_557 = _Cell(value_556)
                                    _stmt_stack[-1].append(value_557)
                                    value_558 = local_t2p_l70091_99a5e5ad9c_550
                                    value_559 = _storage._copy_722c8d56560652(value_558, False)
                                    _stmt_stack[-1].append(value_559)
                                    value_560 = _Cell(value_559)
                                    _stmt_stack[-1].append(value_560)
                                    value_561 = _Cell(True)
                                    _stmt_stack[-1].append(value_561)
                                    value_562 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_554, value_557, value_560, value_561)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_563 = local_t2p_l70091_99a5e5ad9c_550
                                value_564 = _storage._copy_722c8d56560652(value_563, False)
                                _stmt_stack[-1].append(value_564)
                                value_565 = value_564
                            value_566 = _roots.keep(value_565)
                    except (_Return, _Thrown) as _stmt_error:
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
                    with _roots.heap.statement_context:
                        value_567 = 1.0
                        value_568 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_567,))
                        _stmt_stack[-1].append(value_568)
                        value_569 = _Cell(value_568)
                        _stmt_stack[-1].append(value_569)
                        value_570 = local_t2p_l70068_bab277b19a_58.get()
                        _stmt_stack[-1].append(value_570)
                        value_571 = _Cell(value_570)
                        _stmt_stack[-1].append(value_571)
                        value_572 = _Cell("propName")
                        _stmt_stack[-1].append(value_572)
                        value_573 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_571, value_572)
                        _stmt_stack[-1].append(value_573)
                        value_574 = _Cell(value_573)
                        _stmt_stack[-1].append(value_574)
                        value_575 = _Cell("Lt")
                        _stmt_stack[-1].append(value_575)
                        value_576 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsRelational_371362____bcab9ade95(state, value_569, value_574, value_575)
                        value_577 = value_576
                        value_578 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_577,))
                        _stmt_stack[-1].append(value_578)
                        value_579 = _Cell(value_578)
                        _stmt_stack[-1].append(value_579)
                        value_580 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_579)
                        if value_580:
                            with _roots.heap.statement_context:
                                _stmt_stack.append([])
                                try:
                                    value_581 = local_t2p_l70069_98cebf1f29_67.get()
                                    _stmt_stack[-1].append(value_581)
                                    value_582 = _Cell(value_581)
                                    _stmt_stack[-1].append(value_582)
                                    value_583 = _Cell("Array")
                                    _stmt_stack[-1].append(value_583)
                                    value_584 = _Cell(True)
                                    _stmt_stack[-1].append(value_584)
                                    value_585 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_39_1a52f8e818(state, value_583, value_584)
                                    _stmt_stack[-1].append(value_585)
                                    value_586 = _Cell(value_585)
                                    _stmt_stack[-1].append(value_586)
                                    value_587 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                    _stmt_stack[-1].append(value_587)
                                    value_588 = _Cell(value_587)
                                    _stmt_stack[-1].append(value_588)
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_589 = local_t2p_l70068_bab277b19a_58.get()
                                            _stmt_stack[-1].append(value_589)
                                            value_590 = _Cell(value_589)
                                            _stmt_stack[-1].append(value_590)
                                            value_591 = _Cell("propName")
                                            _stmt_stack[-1].append(value_591)
                                            value_592 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_590, value_591)
                                            _stmt_stack[-1].append(value_592)
                                            value_593 = _Cell(value_592)
                                            _stmt_stack[-1].append(value_593)
                                            value_594 = _roots.keep(_Vector([value_593], 1))
                                            local_t2p_l70092_28f6cd6e33_594 = _roots.bind(_Cell(value_594))
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_596 = _roots.keep(local_t2p_l70092_28f6cd6e33_594)
                                        value_597 = value_596
                                    value_598 = _Cell(value_597)
                                    _stmt_stack[-1].append(value_598)
                                    value_599 = _Cell("Array")
                                    _stmt_stack[-1].append(value_599)
                                    value_600 = _Cell(True)
                                    _stmt_stack[-1].append(value_600)
                                    value_601 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_586, value_588, value_598, value_599, value_600)
                                    _stmt_stack[-1].append(value_601)
                                    value_602 = _Cell(value_601)
                                    _stmt_stack[-1].append(value_602)
                                    value_603 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_582, value_602)
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_604 = local_t2p_l70070_41d9e5c6c6_76.get()
                                    _stmt_stack[-1].append(value_604)
                                    value_605 = _Cell(value_604)
                                    _stmt_stack[-1].append(value_605)
                                    value_606 = 0.0
                                    value_607 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_606,))
                                    _stmt_stack[-1].append(value_607)
                                    value_608 = _Cell(value_607)
                                    _stmt_stack[-1].append(value_608)
                                    value_609 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_605, value_608)
                                except (_Return, _Thrown) as _stmt_error:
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
                                            value_610 = local_t2p_l70070_41d9e5c6c6_76.get()
                                            _stmt_stack[-1].append(value_610)
                                            value_611 = _Cell(value_610)
                                            _stmt_stack[-1].append(value_611)
                                            value_612 = _Cell("i")
                                            _stmt_stack[-1].append(value_612)
                                            value_613 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_611, value_612)
                                            _stmt_stack[-1].append(value_613)
                                            value_614 = _Cell(value_613)
                                            _stmt_stack[-1].append(value_614)
                                            value_615 = local_t2p_l70068_bab277b19a_58.get()
                                            _stmt_stack[-1].append(value_615)
                                            value_616 = _Cell(value_615)
                                            _stmt_stack[-1].append(value_616)
                                            value_617 = _Cell("propName")
                                            _stmt_stack[-1].append(value_617)
                                            value_618 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_616, value_617)
                                            _stmt_stack[-1].append(value_618)
                                            value_619 = _Cell(value_618)
                                            _stmt_stack[-1].append(value_619)
                                            value_620 = _Cell("Lt")
                                            _stmt_stack[-1].append(value_620)
                                            value_621 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsRelational_371362____bcab9ade95(state, value_614, value_619, value_620)
                                            value_622 = value_621
                                            value_623 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_622,))
                                            _stmt_stack[-1].append(value_623)
                                            value_624 = _Cell(value_623)
                                            _stmt_stack[-1].append(value_624)
                                            value_625 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_624)
                                            value_626 = value_625
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        if not value_626:
                                            break
                                        try:
                                            def value_627():
                                                with _roots.heap.statement_context:
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            value_628 = local_t2p_l70069_98cebf1f29_67.get()
                                                            _stmt_stack[-1].append(value_628)
                                                            value_629 = _Cell(value_628)
                                                            _stmt_stack[-1].append(value_629)
                                                            value_630 = _Cell("childArray")
                                                            _stmt_stack[-1].append(value_630)
                                                            value_631 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_629, value_630)
                                                            _stmt_stack[-1].append(value_631)
                                                            local_t2p_l70093_a5a0691171_631 = value_631
                                                            _roots.scopes[-1].append(local_t2p_l70093_a5a0691171_631)
                                                        with _roots.heap.statement_context:
                                                            value_633 = local_t2p_l70070_41d9e5c6c6_76.get()
                                                            _stmt_stack[-1].append(value_633)
                                                            value_634 = _Cell(value_633)
                                                            _stmt_stack[-1].append(value_634)
                                                            value_635 = _Cell("i")
                                                            _stmt_stack[-1].append(value_635)
                                                            value_636 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_634, value_635)
                                                            _stmt_stack[-1].append(value_636)
                                                            local_t2p_l70094_07fc5a4f3d_636 = value_636
                                                            _roots.scopes[-1].append(local_t2p_l70094_07fc5a4f3d_636)
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_638 = local_t2p_l70071_c6354078a5_85.get()
                                                                _stmt_stack[-1].append(value_638)
                                                                value_639 = _Cell(value_638)
                                                                _stmt_stack[-1].append(value_639)
                                                                value_640 = _Cell("arguments")
                                                                _stmt_stack[-1].append(value_640)
                                                                value_641 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_639, value_640)
                                                                _stmt_stack[-1].append(value_641)
                                                                value_642 = _Cell(value_641)
                                                                _stmt_stack[-1].append(value_642)
                                                                value_643 = local_t2p_l70070_41d9e5c6c6_76.get()
                                                                _stmt_stack[-1].append(value_643)
                                                                value_644 = _Cell(value_643)
                                                                _stmt_stack[-1].append(value_644)
                                                                value_645 = _Cell("i")
                                                                _stmt_stack[-1].append(value_645)
                                                                value_646 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_644, value_645)
                                                                _stmt_stack[-1].append(value_646)
                                                                value_647 = _Cell(value_646)
                                                                _stmt_stack[-1].append(value_647)
                                                                value_648 = 2.0
                                                                value_649 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_648,))
                                                                _stmt_stack[-1].append(value_649)
                                                                value_650 = _Cell(value_649)
                                                                _stmt_stack[-1].append(value_650)
                                                                value_651 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_647, value_650)
                                                                _stmt_stack[-1].append(value_651)
                                                                value_652 = _Cell(value_651)
                                                                _stmt_stack[-1].append(value_652)
                                                                value_653 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_642, value_652)
                                                                _stmt_stack[-1].append(value_653)
                                                                local_t2p_l70095_231699bb1d_653 = value_653
                                                                _roots.scopes[-1].append(local_t2p_l70095_231699bb1d_653)
                                                            with _roots.heap.statement_context:
                                                                value_655 = local_t2p_l70093_a5a0691171_631
                                                                value_656 = _storage._copy_722c8d56560652(value_655, False)
                                                                _stmt_stack[-1].append(value_656)
                                                                value_657 = _Cell(value_656)
                                                                _stmt_stack[-1].append(value_657)
                                                                value_658 = local_t2p_l70094_07fc5a4f3d_636
                                                                value_659 = _storage._copy_722c8d56560652(value_658, False)
                                                                _stmt_stack[-1].append(value_659)
                                                                value_660 = _Cell(value_659)
                                                                _stmt_stack[-1].append(value_660)
                                                                value_661 = local_t2p_l70095_231699bb1d_653
                                                                value_662 = _storage._copy_722c8d56560652(value_661, False)
                                                                _stmt_stack[-1].append(value_662)
                                                                value_663 = _Cell(value_662)
                                                                _stmt_stack[-1].append(value_663)
                                                                value_664 = _Cell(True)
                                                                _stmt_stack[-1].append(value_664)
                                                                value_665 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_657, value_660, value_663, value_664)
                                                            value_666 = local_t2p_l70095_231699bb1d_653
                                                            value_667 = _storage._copy_722c8d56560652(value_666, False)
                                                            _stmt_stack[-1].append(value_667)
                                                            value_668 = value_667
                                                        value_669 = _roots.keep(value_668)
                                            value_627()
                                        except _Continue:
                                            pass
                                        except _Break:
                                            break
                                        try:
                                            def value_670():
                                                with _roots.heap.statement_context:
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            value_671 = local_t2p_l70070_41d9e5c6c6_76.get()
                                                            _stmt_stack[-1].append(value_671)
                                                            value_672 = _Cell(value_671)
                                                            _stmt_stack[-1].append(value_672)
                                                            value_673 = _Cell("i")
                                                            _stmt_stack[-1].append(value_673)
                                                            value_674 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_672, value_673)
                                                            _stmt_stack[-1].append(value_674)
                                                            value_675 = _Cell(value_674)
                                                            _stmt_stack[-1].append(value_675)
                                                            value_676 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsToNumeric_156369____e775d3e885(state, value_675)
                                                            _stmt_stack[-1].append(value_676)
                                                            local_t2p_l70096_18aebdcfd1_676 = value_676
                                                            _roots.scopes[-1].append(local_t2p_l70096_18aebdcfd1_676)
                                                        with _roots.heap.statement_context:
                                                            value_678 = local_t2p_l70096_18aebdcfd1_676
                                                            value_679 = _storage._copy_722c8d56560652(value_678, False)
                                                            _stmt_stack[-1].append(value_679)
                                                            value_680 = _Cell(value_679)
                                                            _stmt_stack[-1].append(value_680)
                                                            value_681 = _Cell(1.0)
                                                            _stmt_stack[-1].append(value_681)
                                                            value_682 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNumericStep_157564____6ce8b6abcb(state, value_680, value_681)
                                                            _stmt_stack[-1].append(value_682)
                                                            local_t2p_l70097_af3588950e_682 = value_682
                                                            _roots.scopes[-1].append(local_t2p_l70097_af3588950e_682)
                                                        with _roots.heap.statement_context:
                                                            value_684 = local_t2p_l70070_41d9e5c6c6_76.get()
                                                            _stmt_stack[-1].append(value_684)
                                                            value_685 = _Cell(value_684)
                                                            _stmt_stack[-1].append(value_685)
                                                            value_686 = local_t2p_l70097_af3588950e_682
                                                            value_687 = _storage._copy_722c8d56560652(value_686, False)
                                                            _stmt_stack[-1].append(value_687)
                                                            value_688 = _Cell(value_687)
                                                            _stmt_stack[-1].append(value_688)
                                                            value_689 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_685, value_688)
                                                        value_690 = local_t2p_l70096_18aebdcfd1_676
                                                        value_691 = _storage._copy_722c8d56560652(value_690, False)
                                                        _stmt_stack[-1].append(value_691)
                                                        value_692 = value_691
                                            value_670()
                                        except _Continue:
                                            continue
                                        except _Break:
                                            break
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_693 = local_t2p_l70066_13875e5c3a_40.get()
                                        _stmt_stack[-1].append(value_693)
                                        value_694 = _Cell(value_693)
                                        _stmt_stack[-1].append(value_694)
                                        value_695 = _Cell("props")
                                        _stmt_stack[-1].append(value_695)
                                        value_696 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_694, value_695)
                                        _stmt_stack[-1].append(value_696)
                                        local_t2p_l70098_52426b2591_696 = value_696
                                        _roots.scopes[-1].append(local_t2p_l70098_52426b2591_696)
                                    except (_Return, _Thrown) as _stmt_error:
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
                                        value_698 = "children"
                                        value_699 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_698,))
                                        local_t2p_l70099_1a73482afc_699 = value_699
                                        _roots.scopes[-1].append(local_t2p_l70099_1a73482afc_699)
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_701 = local_t2p_l70069_98cebf1f29_67.get()
                                            _stmt_stack[-1].append(value_701)
                                            value_702 = _Cell(value_701)
                                            _stmt_stack[-1].append(value_702)
                                            value_703 = _Cell("childArray")
                                            _stmt_stack[-1].append(value_703)
                                            value_704 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_702, value_703)
                                            _stmt_stack[-1].append(value_704)
                                            local_t2p_l70100_017de54dee_704 = value_704
                                            _roots.scopes[-1].append(local_t2p_l70100_017de54dee_704)
                                        except (_Return, _Thrown) as _stmt_error:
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
                                            value_706 = local_t2p_l70098_52426b2591_696
                                            value_707 = _storage._copy_722c8d56560652(value_706, False)
                                            _stmt_stack[-1].append(value_707)
                                            value_708 = _Cell(value_707)
                                            _stmt_stack[-1].append(value_708)
                                            value_709 = local_t2p_l70099_1a73482afc_699
                                            value_710 = _storage._copy_722c8d56560652(value_709, False)
                                            _stmt_stack[-1].append(value_710)
                                            value_711 = _Cell(value_710)
                                            _stmt_stack[-1].append(value_711)
                                            value_712 = local_t2p_l70100_017de54dee_704
                                            value_713 = _storage._copy_722c8d56560652(value_712, False)
                                            _stmt_stack[-1].append(value_713)
                                            value_714 = _Cell(value_713)
                                            _stmt_stack[-1].append(value_714)
                                            value_715 = _Cell(True)
                                            _stmt_stack[-1].append(value_715)
                                            value_716 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_708, value_711, value_714, value_715)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_717 = local_t2p_l70100_017de54dee_704
                                        value_718 = _storage._copy_722c8d56560652(value_717, False)
                                        _stmt_stack[-1].append(value_718)
                                        value_719 = value_718
                                    value_720 = _roots.keep(value_719)
                            except (_Return, _Thrown) as _stmt_error:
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
                value_721 = local_t2p_l70055_613e2c753e_2.get()
                _stmt_stack[-1].append(value_721)
                value_722 = _Cell(value_721)
                _stmt_stack[-1].append(value_722)
                value_723 = _Cell("ReactElement")
                _stmt_stack[-1].append(value_723)
                value_724 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_722, value_723)
                _stmt_stack[-1].append(value_724)
                value_725 = _Cell(value_724)
                _stmt_stack[-1].append(value_725)
                value_726 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_726)
                value_727 = _Cell(value_726)
                _stmt_stack[-1].append(value_727)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_728 = local_t2p_l70063_e321fe9dc2_13
                        value_729 = _Cell(value_728)
                        _stmt_stack[-1].append(value_729)
                        value_730 = _Cell("element")
                        _stmt_stack[-1].append(value_730)
                        value_731 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_729, value_730)
                        _stmt_stack[-1].append(value_731)
                        value_732 = _Cell(value_731)
                        _stmt_stack[-1].append(value_732)
                        value_733 = _Cell("type")
                        _stmt_stack[-1].append(value_733)
                        value_734 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_732, value_733)
                        _stmt_stack[-1].append(value_734)
                        value_735 = _Cell(value_734)
                        _stmt_stack[-1].append(value_735)
                        value_736 = local_t2p_l70067_862b9f8582_49.get()
                        _stmt_stack[-1].append(value_736)
                        value_737 = _Cell(value_736)
                        _stmt_stack[-1].append(value_737)
                        value_738 = _Cell("key")
                        _stmt_stack[-1].append(value_738)
                        value_739 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_737, value_738)
                        _stmt_stack[-1].append(value_739)
                        value_740 = _Cell(value_739)
                        _stmt_stack[-1].append(value_740)
                        value_741 = local_t2p_l70066_13875e5c3a_40.get()
                        _stmt_stack[-1].append(value_741)
                        value_742 = _Cell(value_741)
                        _stmt_stack[-1].append(value_742)
                        value_743 = _Cell("props")
                        _stmt_stack[-1].append(value_743)
                        value_744 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_742, value_743)
                        _stmt_stack[-1].append(value_744)
                        value_745 = _Cell(value_744)
                        _stmt_stack[-1].append(value_745)
                        value_746 = _roots.keep(_Vector([value_735, value_740, value_745], 3))
                        local_t2p_l70101_96b137568e_746 = _roots.bind(_Cell(value_746))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_748 = _roots.keep(local_t2p_l70101_96b137568e_746)
                    value_749 = value_748
                value_750 = _Cell(value_749)
                _stmt_stack[-1].append(value_750)
                value_751 = _Cell("ReactElement")
                _stmt_stack[-1].append(value_751)
                value_752 = _Cell(True)
                _stmt_stack[-1].append(value_752)
                value_753 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_725, value_727, value_750, value_751, value_752)
                _stmt_stack[-1].append(value_753)
                raise _Return(value_753)
            except (_Return, _Thrown) as _stmt_error:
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
                value_754 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_754)
                raise _Return(value_754)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_40d85676dee7ae0556_d7586a3884 = False
def fn____npm_cache_packages_40d85676dee7ae0556_d7586a3884(state, local_t2p_l70199_1247ef3987_0, local_t2p_l70200_673d838b13_1, local_t2p_l70201_dd3647df2a_2, local_t2p_l70202_b1addf1aa1_3, local_t2p_l70203_1395873614_4, local_t2p_l70204_1d4e1a0593_5):
    "Generated function: fn____npm_cache_packages_40d85676dee7ae0556_d7586a3884"
    global _linked_fn____npm_cache_packages_40d85676dee7ae0556_d7586a3884, unit_232313f05355, unit_7b3fe7ddb961, unit_a28d0c353178, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_40d85676dee7ae0556_d7586a3884:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_40d85676dee7ae0556_d7586a3884 = True
    with state._heap.frame(state, (local_t2p_l70199_1247ef3987_0, local_t2p_l70200_673d838b13_1, local_t2p_l70201_dd3647df2a_2, local_t2p_l70202_b1addf1aa1_3, local_t2p_l70203_1395873614_4, local_t2p_l70204_1d4e1a0593_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = _Cell("render")
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(True)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_7, value_8)
                _stmt_stack[-1].append(value_9)
                local_t2p_l70205_016dcb0c9a_9 = value_9
                _roots.scopes[-1].append(local_t2p_l70205_016dcb0c9a_9)
            except (_Return, _Thrown) as _stmt_error:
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
                value_11 = local_t2p_l70205_016dcb0c9a_9
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_12, value_14)
            except (_Return, _Thrown) as _stmt_error:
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
                value_16 = local_t2p_l70205_016dcb0c9a_9
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l70204_1d4e1a0593_5.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _storage._copy_722c8d56560652(value_18, False)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_17, value_20)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_22 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
                        _stmt_stack[-1].append(value_22)
                        local_t2p_l70206_81057a55a8_22 = value_22
                        _roots.scopes[-1].append(local_t2p_l70206_81057a55a8_22)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_24 = local_t2p_l70206_81057a55a8_22
                        value_25 = _storage._copy_722c8d56560652(value_24, False)
                        _stmt_stack[-1].append(value_25)
                        value_26 = _Cell(value_25)
                        _stmt_stack[-1].append(value_26)
                        value_27 = _Cell("$$typeof")
                        _stmt_stack[-1].append(value_27)
                        value_28 = local_t2p_l70199_1247ef3987_0.get()
                        _stmt_stack[-1].append(value_28)
                        value_29 = _Cell(value_28)
                        _stmt_stack[-1].append(value_29)
                        value_30 = _Cell("REACT_FORWARD_REF_TYPE")
                        _stmt_stack[-1].append(value_30)
                        value_31 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_29, value_30)
                        _stmt_stack[-1].append(value_31)
                        value_32 = _Cell(value_31)
                        _stmt_stack[-1].append(value_32)
                        value_33 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_26, value_27, value_32)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_34 = local_t2p_l70206_81057a55a8_22
                        value_35 = _storage._copy_722c8d56560652(value_34, False)
                        _stmt_stack[-1].append(value_35)
                        value_36 = _Cell(value_35)
                        _stmt_stack[-1].append(value_36)
                        value_37 = _Cell("render")
                        _stmt_stack[-1].append(value_37)
                        value_38 = local_t2p_l70205_016dcb0c9a_9
                        value_39 = _Cell(value_38)
                        _stmt_stack[-1].append(value_39)
                        value_40 = _Cell("render")
                        _stmt_stack[-1].append(value_40)
                        value_41 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_39, value_40)
                        _stmt_stack[-1].append(value_41)
                        value_42 = _Cell(value_41)
                        _stmt_stack[-1].append(value_42)
                        value_43 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_36, value_37, value_42)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_44 = local_t2p_l70206_81057a55a8_22
                    value_45 = _storage._copy_722c8d56560652(value_44, False)
                    _stmt_stack[-1].append(value_45)
                    value_46 = value_45
                _roots.operands[0].append(value_46)
                return value_46
            except (_Return, _Thrown) as _stmt_error:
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
                value_47 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_47)
                return value_47
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_40d85676dee7ae0556_8f90ebcec0 = False
def fn____npm_cache_packages_40d85676dee7ae0556_8f90ebcec0(state, local_t2p_l70335_7b1cb2324f_0, local_t2p_l70336_4c5a3106e9_1, local_t2p_l70337_648bad1546_2, local_t2p_l70338_2b5db93db4_3, local_t2p_l70339_b5dcb33dc6_4, local_t2p_l70340_2e159e443e_5, local_t2p_l70341_f01df72948_6):
    "Generated function: fn____npm_cache_packages_40d85676dee7ae0556_8f90ebcec0"
    global _linked_fn____npm_cache_packages_40d85676dee7ae0556_8f90ebcec0, unit_51fda80c043a, unit_7b3fe7ddb961, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_40d85676dee7ae0556_8f90ebcec0:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_40d85676dee7ae0556_8f90ebcec0 = True
    with state._heap.frame(state, (local_t2p_l70335_7b1cb2324f_0, local_t2p_l70336_4c5a3106e9_1, local_t2p_l70337_648bad1546_2, local_t2p_l70338_2b5db93db4_3, local_t2p_l70339_b5dcb33dc6_4, local_t2p_l70340_2e159e443e_5, local_t2p_l70341_f01df72948_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = _Cell("value")
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(True)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_8, value_9)
                _stmt_stack[-1].append(value_10)
                local_t2p_l70342_344a96bdcb_10 = value_10
                _roots.scopes[-1].append(local_t2p_l70342_344a96bdcb_10)
            except (_Return, _Thrown) as _stmt_error:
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
                value_12 = local_t2p_l70342_344a96bdcb_10
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_13, value_15)
            except (_Return, _Thrown) as _stmt_error:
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
                value_17 = _Cell("initialValue")
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(True)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                local_t2p_l70343_0b1fd71fdc_19 = value_19
                _roots.scopes[-1].append(local_t2p_l70343_0b1fd71fdc_19)
            except (_Return, _Thrown) as _stmt_error:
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
                value_21 = local_t2p_l70343_0b1fd71fdc_19
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_22, value_24)
            except (_Return, _Thrown) as _stmt_error:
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
                value_26 = local_t2p_l70342_344a96bdcb_10
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = local_t2p_l70340_2e159e443e_5.get()
                _stmt_stack[-1].append(value_28)
                value_29 = _storage._copy_722c8d56560652(value_28, False)
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_27, value_30)
            except (_Return, _Thrown) as _stmt_error:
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
                value_32 = local_t2p_l70343_0b1fd71fdc_19
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = local_t2p_l70341_f01df72948_6.get()
                _stmt_stack[-1].append(value_34)
                value_35 = _storage._copy_722c8d56560652(value_34, False)
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_33, value_36)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_38 = local_t2p_l70335_7b1cb2324f_0.get()
                        _stmt_stack[-1].append(value_38)
                        value_39 = _Cell(value_38)
                        _stmt_stack[-1].append(value_39)
                        value_40 = _Cell("ReactSharedInternals")
                        _stmt_stack[-1].append(value_40)
                        value_41 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_39, value_40)
                        _stmt_stack[-1].append(value_41)
                        value_42 = _Cell(value_41)
                        _stmt_stack[-1].append(value_42)
                        value_43 = _Cell("H")
                        _stmt_stack[-1].append(value_43)
                        value_44 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_42, value_43)
                        _stmt_stack[-1].append(value_44)
                        local_t2p_l70344_6070293dfd_44 = value_44
                        _roots.scopes[-1].append(local_t2p_l70344_6070293dfd_44)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_46 = local_t2p_l70344_6070293dfd_44
                        value_47 = _storage._copy_722c8d56560652(value_46, False)
                        _stmt_stack[-1].append(value_47)
                        value_48 = _Cell(value_47)
                        _stmt_stack[-1].append(value_48)
                        value_49 = "useDeferredValue"
                        value_50 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_49,))
                        _stmt_stack[-1].append(value_50)
                        value_51 = _Cell(value_50)
                        _stmt_stack[-1].append(value_51)
                        value_52 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_48, value_51)
                        _stmt_stack[-1].append(value_52)
                        local_t2p_l70345_b112297e73_52 = value_52
                        _roots.scopes[-1].append(local_t2p_l70345_b112297e73_52)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_54 = local_t2p_l70344_6070293dfd_44
                        value_55 = _storage._copy_722c8d56560652(value_54, False)
                        _stmt_stack[-1].append(value_55)
                        value_56 = _Cell(value_55)
                        _stmt_stack[-1].append(value_56)
                        value_57 = local_t2p_l70345_b112297e73_52
                        value_58 = _storage._copy_722c8d56560652(value_57, False)
                        _stmt_stack[-1].append(value_58)
                        value_59 = _Cell(value_58)
                        _stmt_stack[-1].append(value_59)
                        value_60 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_56, value_59)
                        _stmt_stack[-1].append(value_60)
                        local_t2p_l70346_61d3275adf_60 = value_60
                        _roots.scopes[-1].append(local_t2p_l70346_61d3275adf_60)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_62 = local_t2p_l70346_61d3275adf_60
                    value_63 = _storage._copy_722c8d56560652(value_62, False)
                    _stmt_stack[-1].append(value_63)
                    value_64 = _Cell(value_63)
                    _stmt_stack[-1].append(value_64)
                    value_65 = local_t2p_l70344_6070293dfd_44
                    value_66 = _storage._copy_722c8d56560652(value_65, False)
                    _stmt_stack[-1].append(value_66)
                    value_67 = _Cell(value_66)
                    _stmt_stack[-1].append(value_67)
                    value_68 = local_t2p_l70345_b112297e73_52
                    value_69 = _storage._copy_722c8d56560652(value_68, False)
                    _stmt_stack[-1].append(value_69)
                    value_70 = _Cell(value_69)
                    _stmt_stack[-1].append(value_70)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_71 = local_t2p_l70342_344a96bdcb_10
                            value_72 = _Cell(value_71)
                            _stmt_stack[-1].append(value_72)
                            value_73 = _Cell("value")
                            _stmt_stack[-1].append(value_73)
                            value_74 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_72, value_73)
                            _stmt_stack[-1].append(value_74)
                            value_75 = _Cell(value_74)
                            _stmt_stack[-1].append(value_75)
                            value_76 = local_t2p_l70343_0b1fd71fdc_19
                            value_77 = _Cell(value_76)
                            _stmt_stack[-1].append(value_77)
                            value_78 = _Cell("initialValue")
                            _stmt_stack[-1].append(value_78)
                            value_79 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_77, value_78)
                            _stmt_stack[-1].append(value_79)
                            value_80 = _Cell(value_79)
                            _stmt_stack[-1].append(value_80)
                            value_81 = _roots.keep(_Vector([value_75, value_80], 2))
                            local_t2p_l70347_3d8b819dd9_81 = _roots.bind(_Cell(value_81))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_83 = _roots.keep(local_t2p_l70347_3d8b819dd9_81)
                        value_84 = value_83
                    value_85 = _Cell(value_84)
                    _stmt_stack[-1].append(value_85)
                    value_86 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_64, value_67, value_70, value_85)
                    _stmt_stack[-1].append(value_86)
                    value_87 = value_86
                _roots.operands[0].append(value_87)
                return value_87
            except (_Return, _Thrown) as _stmt_error:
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
                value_88 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_88)
                return value_88
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_40d85676dee7ae0556_d58164952d = False
def fn____npm_cache_packages_40d85676dee7ae0556_d58164952d(state, local_t2p_l70371_2a594c65a5_0, local_t2p_l70372_f95f5bd1c2_1, local_t2p_l70373_c5c1b4443a_2, local_t2p_l70374_2cfe343264_3, local_t2p_l70375_6b039c0a50_4, local_t2p_l70376_7da9f3deeb_5):
    "Generated function: fn____npm_cache_packages_40d85676dee7ae0556_d58164952d"
    global _linked_fn____npm_cache_packages_40d85676dee7ae0556_d58164952d, unit_51fda80c043a, unit_7b3fe7ddb961, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_40d85676dee7ae0556_d58164952d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_40d85676dee7ae0556_d58164952d = True
    with state._heap.frame(state, (local_t2p_l70371_2a594c65a5_0, local_t2p_l70372_f95f5bd1c2_1, local_t2p_l70373_c5c1b4443a_2, local_t2p_l70374_2cfe343264_3, local_t2p_l70375_6b039c0a50_4, local_t2p_l70376_7da9f3deeb_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = _Cell("callback")
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(True)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_7, value_8)
                _stmt_stack[-1].append(value_9)
                local_t2p_l70377_89137c0a01_9 = value_9
                _roots.scopes[-1].append(local_t2p_l70377_89137c0a01_9)
            except (_Return, _Thrown) as _stmt_error:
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
                value_11 = local_t2p_l70377_89137c0a01_9
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_12, value_14)
            except (_Return, _Thrown) as _stmt_error:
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
                value_16 = local_t2p_l70377_89137c0a01_9
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l70376_7da9f3deeb_5.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _storage._copy_722c8d56560652(value_18, False)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_17, value_20)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_22 = local_t2p_l70371_2a594c65a5_0.get()
                        _stmt_stack[-1].append(value_22)
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = _Cell("ReactSharedInternals")
                        _stmt_stack[-1].append(value_24)
                        value_25 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_23, value_24)
                        _stmt_stack[-1].append(value_25)
                        value_26 = _Cell(value_25)
                        _stmt_stack[-1].append(value_26)
                        value_27 = _Cell("H")
                        _stmt_stack[-1].append(value_27)
                        value_28 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_26, value_27)
                        _stmt_stack[-1].append(value_28)
                        local_t2p_l70378_47eda47490_28 = value_28
                        _roots.scopes[-1].append(local_t2p_l70378_47eda47490_28)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_30 = local_t2p_l70378_47eda47490_28
                        value_31 = _storage._copy_722c8d56560652(value_30, False)
                        _stmt_stack[-1].append(value_31)
                        value_32 = _Cell(value_31)
                        _stmt_stack[-1].append(value_32)
                        value_33 = "useEffectEvent"
                        value_34 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_33,))
                        _stmt_stack[-1].append(value_34)
                        value_35 = _Cell(value_34)
                        _stmt_stack[-1].append(value_35)
                        value_36 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_32, value_35)
                        _stmt_stack[-1].append(value_36)
                        local_t2p_l70379_368b2bbdd3_36 = value_36
                        _roots.scopes[-1].append(local_t2p_l70379_368b2bbdd3_36)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_38 = local_t2p_l70378_47eda47490_28
                        value_39 = _storage._copy_722c8d56560652(value_38, False)
                        _stmt_stack[-1].append(value_39)
                        value_40 = _Cell(value_39)
                        _stmt_stack[-1].append(value_40)
                        value_41 = local_t2p_l70379_368b2bbdd3_36
                        value_42 = _storage._copy_722c8d56560652(value_41, False)
                        _stmt_stack[-1].append(value_42)
                        value_43 = _Cell(value_42)
                        _stmt_stack[-1].append(value_43)
                        value_44 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_40, value_43)
                        _stmt_stack[-1].append(value_44)
                        local_t2p_l70380_4e9192937a_44 = value_44
                        _roots.scopes[-1].append(local_t2p_l70380_4e9192937a_44)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_46 = local_t2p_l70380_4e9192937a_44
                    value_47 = _storage._copy_722c8d56560652(value_46, False)
                    _stmt_stack[-1].append(value_47)
                    value_48 = _Cell(value_47)
                    _stmt_stack[-1].append(value_48)
                    value_49 = local_t2p_l70378_47eda47490_28
                    value_50 = _storage._copy_722c8d56560652(value_49, False)
                    _stmt_stack[-1].append(value_50)
                    value_51 = _Cell(value_50)
                    _stmt_stack[-1].append(value_51)
                    value_52 = local_t2p_l70379_368b2bbdd3_36
                    value_53 = _storage._copy_722c8d56560652(value_52, False)
                    _stmt_stack[-1].append(value_53)
                    value_54 = _Cell(value_53)
                    _stmt_stack[-1].append(value_54)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_55 = local_t2p_l70377_89137c0a01_9
                            value_56 = _Cell(value_55)
                            _stmt_stack[-1].append(value_56)
                            value_57 = _Cell("callback")
                            _stmt_stack[-1].append(value_57)
                            value_58 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_56, value_57)
                            _stmt_stack[-1].append(value_58)
                            value_59 = _Cell(value_58)
                            _stmt_stack[-1].append(value_59)
                            value_60 = _roots.keep(_Vector([value_59], 1))
                            local_t2p_l70381_e99352eb75_60 = _roots.bind(_Cell(value_60))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_62 = _roots.keep(local_t2p_l70381_e99352eb75_60)
                        value_63 = value_62
                    value_64 = _Cell(value_63)
                    _stmt_stack[-1].append(value_64)
                    value_65 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_48, value_51, value_54, value_64)
                    _stmt_stack[-1].append(value_65)
                    value_66 = value_65
                _roots.operands[0].append(value_66)
                return value_66
            except (_Return, _Thrown) as _stmt_error:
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
                value_67 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_67)
                return value_67
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value
