# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zod._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zod import _values as _storage
_linked_fn____npm_cache_packages_e149b34141797f1bdf_8be2ffe414 = False
def fn____npm_cache_packages_e149b34141797f1bdf_8be2ffe414(state, local_t2p_l417_d86c330bbb_0, local_t2p_l418_86f5d81ddc_1, local_t2p_l419_2e543eb58d_2, local_t2p_l420_2323411c5e_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_8be2ffe414"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_8be2ffe414, unit_2e1e15b8e991, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_8be2ffe414:
        from pcc_npm_zod.units.v4.core.json_schema_processors_4f9652e92f.functions import part_6 as unit_2e1e15b8e991
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_8be2ffe414 = True
    with state._heap.frame(state, (local_t2p_l417_d86c330bbb_0, local_t2p_l418_86f5d81ddc_1, local_t2p_l419_2e543eb58d_2, local_t2p_l420_2323411c5e_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l420_2323411c5e_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l417_d86c330bbb_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l418_86f5d81ddc_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l420_2323411c5e_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l420_2323411c5e_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_2e1e15b8e991.fn____npm_cache_packages_e149b34141797f1bdf_dc6620d8a5(state, value_6, value_8, value_10, value_15, value_20)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_308d9c1f04 = False
def fn____npm_cache_packages_e149b34141797f1bdf_308d9c1f04(state, local_t2p_l509_30ff9f5cf5_0, local_t2p_l510_f728cb540b_1, local_t2p_l511_fda375da5f_2, local_t2p_l512_06d1e42187_3, local_t2p_l513_e75f8ec5d5_4, local_t2p_l514_a1b60fd3d9_5):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_308d9c1f04"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_308d9c1f04, unit_0ff292b212bb, unit_232313f05355, unit_3d0c4d3b503e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_308d9c1f04:
        from pcc_npm_zod.units.v4.core import json_schema_processors_4f9652e92f as unit_0ff292b212bb
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_308d9c1f04 = True
    with state._heap.frame(state, (local_t2p_l509_30ff9f5cf5_0, local_t2p_l510_f728cb540b_1, local_t2p_l511_fda375da5f_2, local_t2p_l512_06d1e42187_3, local_t2p_l513_e75f8ec5d5_4, local_t2p_l514_a1b60fd3d9_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = _Cell("minimum")
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(False)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_7, value_8)
                _stmt_stack[-1].append(value_9)
                local_t2p_l515_5a7553e71f_9 = value_9
                _roots.scopes[-1].append(local_t2p_l515_5a7553e71f_9)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_11 = _Cell("maximum")
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(False)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_11, value_12)
                _stmt_stack[-1].append(value_13)
                local_t2p_l516_ae30b01bc5_13 = value_13
                _roots.scopes[-1].append(local_t2p_l516_ae30b01bc5_13)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_15 = state.global____npm_cache_packages_e149b34141797f1bdf_fa2a2f4bda.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell("setFormat")
                _stmt_stack[-1].append(value_17)
                value_18 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_16, value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_22 = local_t2p_l513_e75f8ec5d5_4.get()
                        _stmt_stack[-1].append(value_22)
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = local_t2p_l514_a1b60fd3d9_5.get()
                        _stmt_stack[-1].append(value_24)
                        value_25 = _Cell(value_24)
                        _stmt_stack[-1].append(value_25)
                        value_26 = _Cell("format")
                        _stmt_stack[-1].append(value_26)
                        value_27 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_25, value_26)
                        _stmt_stack[-1].append(value_27)
                        value_28 = _Cell(value_27)
                        _stmt_stack[-1].append(value_28)
                        value_29 = _roots.keep(_Vector([value_23, value_28], 2))
                        local_t2p_l517_0d317d136f_29 = _roots.bind(_Cell(value_29))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_31 = _roots.keep(local_t2p_l517_0d317d136f_29)
                    value_32 = value_31
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell("setFormat")
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(True)
                _stmt_stack[-1].append(value_35)
                value_36 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_19, value_21, value_33, value_34, value_35)
                _stmt_stack[-1].append(value_36)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_37 = local_t2p_l509_30ff9f5cf5_0.get()
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = local_t2p_l514_a1b60fd3d9_5.get()
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = _Cell("format")
                _stmt_stack[-1].append(value_41)
                value_42 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_40, value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_38, value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArrayOf_397482____28538d40eb(state, value_45)
                _stmt_stack[-1].append(value_46)
                local_t2p_l518_0660c091ee_46 = _roots.bind(_Cell(value_46))
            except (_Return, _Thrown) as _stmt_error:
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
                value_48 = local_t2p_l515_5a7553e71f_9
                value_49 = _Cell(value_48)
                _stmt_stack[-1].append(value_49)
                with _roots.heap.scope_context:
                    try:
                        local_t2p_l519_8cffd8b1b1_49 = _roots.bind(_Cell(None, False))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.statement_context:
                        value_51 = None
                        try:
                            try:
                                _stmt_stack.append([])
                                try:
                                    value_53 = local_t2p_l518_0660c091ee_46.get()
                                    _stmt_stack[-1].append(value_53)
                                    value_54 = _Cell(value_53)
                                    _stmt_stack[-1].append(value_54)
                                    value_55 = _Cell(0.0)
                                    _stmt_stack[-1].append(value_55)
                                    value_56 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsDestructureGet_398312___519dd5382c(state, value_54, value_55)
                                    _stmt_stack[-1].append(value_56)
                                    local_t2p_l519_8cffd8b1b1_49.value = value_56
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                            except _Thrown as value_52:
                                if value_52.type_key == "_exception_e18b50ad06c684":
                                    with _roots.heap.scope_context:
                                        local_t2p_l520_24a0ed1c81_56 = _roots.bind(_Cell(value_52.value))
                                        with _roots.heap.statement_context:
                                            value_58 = None
                                            try:
                                                try:
                                                    def value_60():
                                                        with _roots.heap.statement_context:
                                                            value_61 = None
                                                            try:
                                                                try:
                                                                    with _roots.heap.statement_context:
                                                                        value_63 = local_t2p_l518_0660c091ee_46.get()
                                                                        _stmt_stack[-1].append(value_63)
                                                                        value_64 = _Cell(value_63)
                                                                        _stmt_stack[-1].append(value_64)
                                                                        value_65 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDestructureClose_399571_2cfc2a0c8b(state, value_64)
                                                                except _Thrown as value_62:
                                                                    if value_62.type_key == "_exception_e18b50ad06c684":
                                                                        with _roots.heap.scope_context:
                                                                            local_t2p_l521_fb7dbd9e24_65 = _roots.bind(_Cell(value_62.value))
                                                                    else:
                                                                        raise
                                                            except BaseException as value_62:
                                                                value_61 = value_62
                                                            if not isinstance(value_61, (_Exit, _Abort)):
                                                                try:
                                                                    with _Unwinding(state, value_61):
                                                                        pass
                                                                except BaseException as value_62:
                                                                    value_61 = value_62
                                                            if value_61 is not None:
                                                                raise value_61
                                                    value_60()
                                                except _Thrown as value_59:
                                                    if value_59.type_key == "_exception_e18b50ad06c684":
                                                        with _roots.heap.scope_context:
                                                            local_t2p_l522_60f1e343f3_66 = _roots.bind(_Cell(value_59.value))
                                                    else:
                                                        raise
                                            except BaseException as value_59:
                                                value_58 = value_59
                                            if not isinstance(value_58, (_Exit, _Abort)):
                                                try:
                                                    with _Unwinding(state, value_58):
                                                        pass
                                                except BaseException as value_59:
                                                    value_58 = value_59
                                            if value_58 is not None:
                                                raise value_58
                                        _stmt_stack.append([])
                                        try:
                                            value_68 = local_t2p_l520_24a0ed1c81_56.get()
                                            _stmt_stack[-1].append(value_68)
                                            raise _Thrown("_exception_e18b50ad06c684", value_68, True)
                                        except (_Return, _Thrown) as _stmt_error:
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
                        except BaseException as value_52:
                            value_51 = value_52
                        if not isinstance(value_51, (_Exit, _Abort)):
                            try:
                                with _Unwinding(state, value_51):
                                    pass
                            except BaseException as value_52:
                                value_51 = value_52
                        if value_51 is not None:
                            raise value_51
                    value_69 = local_t2p_l519_8cffd8b1b1_49.get()
                    _stmt_stack[-1].append(value_69)
                    value_70 = value_69
                value_71 = _Cell(value_70)
                _stmt_stack[-1].append(value_71)
                value_72 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_49, value_71)
            with _roots.heap.statement_context:
                value_73 = local_t2p_l516_ae30b01bc5_13
                value_74 = _Cell(value_73)
                _stmt_stack[-1].append(value_74)
                with _roots.heap.scope_context:
                    try:
                        local_t2p_l523_dc52ff6926_74 = _roots.bind(_Cell(None, False))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.statement_context:
                        value_76 = None
                        try:
                            try:
                                _stmt_stack.append([])
                                try:
                                    value_78 = local_t2p_l518_0660c091ee_46.get()
                                    _stmt_stack[-1].append(value_78)
                                    value_79 = _Cell(value_78)
                                    _stmt_stack[-1].append(value_79)
                                    value_80 = _Cell(1.0)
                                    _stmt_stack[-1].append(value_80)
                                    value_81 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsDestructureGet_398312___519dd5382c(state, value_79, value_80)
                                    _stmt_stack[-1].append(value_81)
                                    local_t2p_l523_dc52ff6926_74.value = value_81
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                            except _Thrown as value_77:
                                if value_77.type_key == "_exception_e18b50ad06c684":
                                    with _roots.heap.scope_context:
                                        local_t2p_l524_fe15ee999e_81 = _roots.bind(_Cell(value_77.value))
                                        with _roots.heap.statement_context:
                                            value_83 = None
                                            try:
                                                try:
                                                    def value_85():
                                                        with _roots.heap.statement_context:
                                                            value_86 = None
                                                            try:
                                                                try:
                                                                    with _roots.heap.statement_context:
                                                                        value_88 = local_t2p_l518_0660c091ee_46.get()
                                                                        _stmt_stack[-1].append(value_88)
                                                                        value_89 = _Cell(value_88)
                                                                        _stmt_stack[-1].append(value_89)
                                                                        value_90 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDestructureClose_399571_2cfc2a0c8b(state, value_89)
                                                                except _Thrown as value_87:
                                                                    if value_87.type_key == "_exception_e18b50ad06c684":
                                                                        with _roots.heap.scope_context:
                                                                            local_t2p_l525_a3d70e171d_90 = _roots.bind(_Cell(value_87.value))
                                                                    else:
                                                                        raise
                                                            except BaseException as value_87:
                                                                value_86 = value_87
                                                            if not isinstance(value_86, (_Exit, _Abort)):
                                                                try:
                                                                    with _Unwinding(state, value_86):
                                                                        pass
                                                                except BaseException as value_87:
                                                                    value_86 = value_87
                                                            if value_86 is not None:
                                                                raise value_86
                                                    value_85()
                                                except _Thrown as value_84:
                                                    if value_84.type_key == "_exception_e18b50ad06c684":
                                                        with _roots.heap.scope_context:
                                                            local_t2p_l526_573d1a5220_91 = _roots.bind(_Cell(value_84.value))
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
                                        _stmt_stack.append([])
                                        try:
                                            value_93 = local_t2p_l524_fe15ee999e_81.get()
                                            _stmt_stack[-1].append(value_93)
                                            raise _Thrown("_exception_e18b50ad06c684", value_93, True)
                                        except (_Return, _Thrown) as _stmt_error:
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
                        except BaseException as value_77:
                            value_76 = value_77
                        if not isinstance(value_76, (_Exit, _Abort)):
                            try:
                                with _Unwinding(state, value_76):
                                    pass
                            except BaseException as value_77:
                                value_76 = value_77
                        if value_76 is not None:
                            raise value_76
                    value_94 = local_t2p_l523_dc52ff6926_74.get()
                    _stmt_stack[-1].append(value_94)
                    value_95 = value_94
                value_96 = _Cell(value_95)
                _stmt_stack[-1].append(value_96)
                value_97 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_74, value_96)
            _stmt_stack.append([])
            try:
                value_98 = local_t2p_l518_0660c091ee_46.get()
                _stmt_stack[-1].append(value_98)
                value_99 = _Cell(value_98)
                _stmt_stack[-1].append(value_99)
                value_100 = _Cell(2.0)
                _stmt_stack[-1].append(value_100)
                value_101 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDestructureFinish_39923_6ae9ec326d(state, value_99, value_100)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_102 = state.global____npm_cache_packages_e149b34141797f1bdf_38e5255b4d.get()
                _stmt_stack[-1].append(value_102)
                value_103 = _Cell(value_102)
                _stmt_stack[-1].append(value_103)
                value_104 = _Cell("narrowMin")
                _stmt_stack[-1].append(value_104)
                value_105 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_103, value_104)
                _stmt_stack[-1].append(value_105)
                value_106 = _Cell(value_105)
                _stmt_stack[-1].append(value_106)
                value_107 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_107)
                value_108 = _Cell(value_107)
                _stmt_stack[-1].append(value_108)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_109 = local_t2p_l513_e75f8ec5d5_4.get()
                        _stmt_stack[-1].append(value_109)
                        value_110 = _Cell(value_109)
                        _stmt_stack[-1].append(value_110)
                        value_111 = "minimum"
                        value_112 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_111,))
                        _stmt_stack[-1].append(value_112)
                        value_113 = _Cell(value_112)
                        _stmt_stack[-1].append(value_113)
                        value_114 = local_t2p_l515_5a7553e71f_9
                        value_115 = _Cell(value_114)
                        _stmt_stack[-1].append(value_115)
                        value_116 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_115)
                        _stmt_stack[-1].append(value_116)
                        value_117 = _Cell(value_116)
                        _stmt_stack[-1].append(value_117)
                        value_118 = _roots.keep(_Vector([value_110, value_113, value_117], 3))
                        local_t2p_l527_e0c5459c24_118 = _roots.bind(_Cell(value_118))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_120 = _roots.keep(local_t2p_l527_e0c5459c24_118)
                    value_121 = value_120
                value_122 = _Cell(value_121)
                _stmt_stack[-1].append(value_122)
                value_123 = _Cell("narrowMin")
                _stmt_stack[-1].append(value_123)
                value_124 = _Cell(True)
                _stmt_stack[-1].append(value_124)
                value_125 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_106, value_108, value_122, value_123, value_124)
                _stmt_stack[-1].append(value_125)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_126 = state.global____npm_cache_packages_e149b34141797f1bdf_853fab6c17.get()
                _stmt_stack[-1].append(value_126)
                value_127 = _Cell(value_126)
                _stmt_stack[-1].append(value_127)
                value_128 = _Cell("narrowMax")
                _stmt_stack[-1].append(value_128)
                value_129 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_127, value_128)
                _stmt_stack[-1].append(value_129)
                value_130 = _Cell(value_129)
                _stmt_stack[-1].append(value_130)
                value_131 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_131)
                value_132 = _Cell(value_131)
                _stmt_stack[-1].append(value_132)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_133 = local_t2p_l513_e75f8ec5d5_4.get()
                        _stmt_stack[-1].append(value_133)
                        value_134 = _Cell(value_133)
                        _stmt_stack[-1].append(value_134)
                        value_135 = "maximum"
                        value_136 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_135,))
                        _stmt_stack[-1].append(value_136)
                        value_137 = _Cell(value_136)
                        _stmt_stack[-1].append(value_137)
                        value_138 = local_t2p_l516_ae30b01bc5_13
                        value_139 = _Cell(value_138)
                        _stmt_stack[-1].append(value_139)
                        value_140 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_139)
                        _stmt_stack[-1].append(value_140)
                        value_141 = _Cell(value_140)
                        _stmt_stack[-1].append(value_141)
                        value_142 = _roots.keep(_Vector([value_134, value_137, value_141], 3))
                        local_t2p_l528_c499f3437c_142 = _roots.bind(_Cell(value_142))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_144 = _roots.keep(local_t2p_l528_c499f3437c_142)
                    value_145 = value_144
                value_146 = _Cell(value_145)
                _stmt_stack[-1].append(value_146)
                value_147 = _Cell("narrowMax")
                _stmt_stack[-1].append(value_147)
                value_148 = _Cell(True)
                _stmt_stack[-1].append(value_148)
                value_149 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_130, value_132, value_146, value_147, value_148)
                _stmt_stack[-1].append(value_149)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_150 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_150)
                raise _Return(value_150)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_b83686e0bd = False
def fn____npm_cache_packages_e149b34141797f1bdf_b83686e0bd(state, local_t2p_l712_bf83713cf2_0, local_t2p_l713_5ca124dbfe_1, local_t2p_l714_8cfc59fefb_2, local_t2p_l715_cfe8407563_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_b83686e0bd"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_b83686e0bd, unit_c5fed1039dd5, unit_e3a01217c215
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_b83686e0bd:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_npm_zod.units.v4.core.json_schema_processors_4f9652e92f.functions import part_f as unit_e3a01217c215
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_b83686e0bd = True
    with state._heap.frame(state, (local_t2p_l712_bf83713cf2_0, local_t2p_l713_5ca124dbfe_1, local_t2p_l714_8cfc59fefb_2, local_t2p_l715_cfe8407563_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l715_cfe8407563_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l712_bf83713cf2_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l713_5ca124dbfe_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l715_cfe8407563_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_e3a01217c215.fn____npm_cache_packages_e149b34141797f1bdf_e77a929e5d(state, value_6, value_8, value_10, value_15)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_7d00ce0416 = False
def fn____npm_cache_packages_e149b34141797f1bdf_7d00ce0416(state, local_t2p_l878_8a378dbd45_0, local_t2p_l879_00509f165a_1, local_t2p_l880_52670afae0_2, local_t2p_l881_b4a7eb71be_3, local_t2p_l882_9d551eadc5_4, local_t2p_l883_04753322ef_5, local_t2p_l884_c044311f5f_6):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_7d00ce0416"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_7d00ce0416, unit_1cd8e40752bf, unit_232313f05355, unit_5f1acd6a945c, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_7d00ce0416:
        from pcc_npm_zod.units.v4.core import to_json_schema_2660ebdc59 as unit_1cd8e40752bf
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_7d00ce0416 = True
    with state._heap.frame(state, (local_t2p_l878_8a378dbd45_0, local_t2p_l879_00509f165a_1, local_t2p_l880_52670afae0_2, local_t2p_l881_b4a7eb71be_3, local_t2p_l882_9d551eadc5_4, local_t2p_l883_04753322ef_5, local_t2p_l884_c044311f5f_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = state.global____npm_cache_packages_e149b34141797f1bdf_9f9ee1bdbc.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell("handleUnrepresentable")
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell("handleUnrepresentable")
                _stmt_stack[-1].append(value_11)
                value_12 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_9, value_10, value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                with _roots.heap.scope_context:
                    try:
                        value_16 = local_t2p_l881_b4a7eb71be_3.get()
                        value_17 = _Cell(value_16)
                        value_18 = local_t2p_l882_9d551eadc5_4.get()
                        value_19 = _Cell(value_18)
                        value_20 = local_t2p_l883_04753322ef_5.get()
                        value_21 = _Cell(value_20)
                        value_22 = local_t2p_l884_c044311f5f_6.get()
                        value_23 = _Cell(value_22)
                        value_24 = "Undefined cannot be represented in JSON Schema"
                        value_25 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_24,))
                        value_26 = _Cell(value_25)
                        value_27 = _Vector([value_17, value_19, value_21, value_23, value_26], 5)
                        local_t2p_l885_4a798794b6_27 = _roots.bind(_Cell(value_27))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_29 = _roots.keep(local_t2p_l885_4a798794b6_27)
                    value_30 = value_29
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell("handleUnrepresentable")
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(True)
                _stmt_stack[-1].append(value_33)
                value_34 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_13, value_15, value_31, value_32, value_33)
                _stmt_stack[-1].append(value_34)
            except (_Return, _Thrown) as _stmt_error:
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
                value_35 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_35)
                return value_35
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_d9db5b1058 = False
def fn____npm_cache_packages_e149b34141797f1bdf_d9db5b1058(state, local_t2p_l902_a41dcfb6d4_0, local_t2p_l903_d57d2019b6_1, local_t2p_l904_e7b9d7ae21_2, local_t2p_l905_9650a0a178_3, local_t2p_l906_90092b2cc7_4, local_t2p_l907_a3437a993c_5, local_t2p_l908_7db36b2428_6):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_d9db5b1058"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_d9db5b1058, unit_3d0c4d3b503e, unit_7b3fe7ddb961, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_d9db5b1058:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_d9db5b1058 = True
    with state._heap.frame(state, (local_t2p_l902_a41dcfb6d4_0, local_t2p_l903_d57d2019b6_1, local_t2p_l904_e7b9d7ae21_2, local_t2p_l905_9650a0a178_3, local_t2p_l906_90092b2cc7_4, local_t2p_l907_a3437a993c_5, local_t2p_l908_7db36b2428_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_8 = local_t2p_l907_a3437a993c_5.get()
                        local_t2p_l909_909fbe256a_8 = value_8
                        _roots.scopes[-1].append(local_t2p_l909_909fbe256a_8)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_10 = "not"
                        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_10,))
                        local_t2p_l910_a5cac83124_11 = value_11
                        _roots.scopes[-1].append(local_t2p_l910_a5cac83124_11)
                    finally:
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
                                    value_13 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                    _stmt_stack[-1].append(value_13)
                                    local_t2p_l911_219720eed0_13 = value_13
                                    _roots.scopes[-1].append(local_t2p_l911_219720eed0_13)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_15 = local_t2p_l911_219720eed0_13
                                value_16 = value_15
                            local_t2p_l912_0f23a44815_16 = value_16
                            _roots.scopes[-1].append(local_t2p_l912_0f23a44815_16)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_18 = local_t2p_l909_909fbe256a_8
                            value_19 = _Cell(value_18)
                            _stmt_stack[-1].append(value_19)
                            value_20 = local_t2p_l910_a5cac83124_11
                            value_21 = _Cell(value_20)
                            _stmt_stack[-1].append(value_21)
                            value_22 = local_t2p_l912_0f23a44815_16
                            value_23 = _Cell(value_22)
                            _stmt_stack[-1].append(value_23)
                            value_24 = _Cell(True)
                            _stmt_stack[-1].append(value_24)
                            value_25 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_19, value_21, value_23, value_24)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_26 = local_t2p_l912_0f23a44815_16
                        value_27 = value_26
                    value_28 = _roots.keep(value_27)
            except (_Return, _Thrown) as _stmt_error:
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
                value_29 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_29)
                return value_29
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_bea3c4ea75 = False
def fn____npm_cache_packages_e149b34141797f1bdf_bea3c4ea75(state, local_t2p_l928_9ea648a8e3_0, local_t2p_l929_04d031ed53_1, local_t2p_l930_8fc8a77fd2_2, local_t2p_l931_ee078de018_3, local_t2p_l932_91bedf4b7a_4, local_t2p_l933_33669da8e1_5, local_t2p_l934_aad8be63d6_6):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_bea3c4ea75"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_bea3c4ea75, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_bea3c4ea75:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_bea3c4ea75 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            _leaf_result = value_8
            return _leaf_result
        finally:
            state._heap.poll((state, local_t2p_l928_9ea648a8e3_0, local_t2p_l929_04d031ed53_1, local_t2p_l930_8fc8a77fd2_2, local_t2p_l931_ee078de018_3, local_t2p_l932_91bedf4b7a_4, local_t2p_l933_33669da8e1_5, local_t2p_l934_aad8be63d6_6, _leaf_result))

_linked_fn____npm_cache_packages_e149b34141797f1bdf_27500ef89e = False
def fn____npm_cache_packages_e149b34141797f1bdf_27500ef89e(state, local_t2p_l1002_a29de88e82_0, local_t2p_l1003_db9667e87b_1, local_t2p_l1004_c427ada3bf_2, local_t2p_l1005_b9cccd6e93_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_27500ef89e"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_27500ef89e, unit_232313f05355, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_27500ef89e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_27500ef89e = True
    with state._heap.frame(state, (local_t2p_l1002_a29de88e82_0, local_t2p_l1003_db9667e87b_1, local_t2p_l1004_c427ada3bf_2, local_t2p_l1005_b9cccd6e93_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l1005_b9cccd6e93_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsTypeof_132606____0bac68399c(state, value_6)
                value_8 = value_7
                value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_8,))
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = "number"
                value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_11,))
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_10, value_13)
                value_15 = value_14
                value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_15,))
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_1762ab33c3 = False
def fn____npm_cache_packages_e149b34141797f1bdf_1762ab33c3(state, local_t2p_l1010_9d06159309_0, local_t2p_l1011_0b8148a55f_1, local_t2p_l1012_d9641f60b9_2, local_t2p_l1013_78f7c393d1_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_1762ab33c3"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_1762ab33c3, unit_232313f05355, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_1762ab33c3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_1762ab33c3 = True
    with state._heap.frame(state, (local_t2p_l1010_9d06159309_0, local_t2p_l1011_0b8148a55f_1, local_t2p_l1012_d9641f60b9_2, local_t2p_l1013_78f7c393d1_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l1013_78f7c393d1_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsTypeof_132606____0bac68399c(state, value_6)
                value_8 = value_7
                value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_8,))
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = "string"
                value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_11,))
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_10, value_13)
                value_15 = value_14
                value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_15,))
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_3bcc5b828c = False
def fn____npm_cache_packages_e149b34141797f1bdf_3bcc5b828c(state, local_t2p_l1034_89709077ed_0, local_t2p_l1035_96afe2a29e_1, local_t2p_l1036_fc230e2556_2, local_t2p_l1037_810c09e7d3_3, local_t2p_l1038_e517f62b16_4, local_t2p_l1039_1785849b0e_5, local_t2p_l1040_4a3a623d6b_6):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_3bcc5b828c"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_3bcc5b828c, unit_1cd8e40752bf, unit_232313f05355, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_5f1acd6a945c, unit_73e301235121, unit_7b3fe7ddb961, unit_8372636341b8, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_d20b8c3527a4, unit_d79bc5f7d0bd, unit_de618a50001c, unit_eb829ee37b31, unit_f27a6b9cd6f7, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_3bcc5b828c:
        from pcc_npm_zod.units.v4.core import to_json_schema_2660ebdc59 as unit_1cd8e40752bf
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_npm_zod.units.v4.core.json_schema_processors_4f9652e92f.functions import part_5 as unit_8372636341b8
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_npm_zod.units.v4.core.json_schema_processors_4f9652e92f.functions import part_8 as unit_d20b8c3527a4
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_3bcc5b828c = True
    with state._heap.frame(state, (local_t2p_l1034_89709077ed_0, local_t2p_l1035_96afe2a29e_1, local_t2p_l1036_fc230e2556_2, local_t2p_l1037_810c09e7d3_3, local_t2p_l1038_e517f62b16_4, local_t2p_l1039_1785849b0e_5, local_t2p_l1040_4a3a623d6b_6,)) as _roots:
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
                local_t2p_l1041_ac7d1b4b58_10 = value_10
                _roots.scopes[-1].append(local_t2p_l1041_ac7d1b4b58_10)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_12 = _Cell("vals")
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(False)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                local_t2p_l1042_a61ab5391d_14 = _roots.bind(_Cell(value_14))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_16 = local_t2p_l1041_ac7d1b4b58_10
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l1037_810c09e7d3_3.get()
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
                value_27 = local_t2p_l1041_ac7d1b4b58_10
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell("values")
                _stmt_stack[-1].append(value_31)
                value_32 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_30, value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell("length")
                _stmt_stack[-1].append(value_34)
                value_35 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_33, value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = 0.0
                value_38 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_37,))
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_36, value_39)
                value_41 = value_40
                value_42 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_41,))
                _stmt_stack[-1].append(value_42)
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_43)
                if value_44:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_45 = local_t2p_l1039_1785849b0e_5.get()
                                local_t2p_l1043_5ebca06a31_45 = value_45
                                _roots.scopes[-1].append(local_t2p_l1043_5ebca06a31_45)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            try:
                                value_47 = "not"
                                value_48 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_47,))
                                local_t2p_l1044_8a09be45bd_48 = value_48
                                _roots.scopes[-1].append(local_t2p_l1044_8a09be45bd_48)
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
                                            value_50 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                            _stmt_stack[-1].append(value_50)
                                            local_t2p_l1045_ab2d5a769b_50 = value_50
                                            _roots.scopes[-1].append(local_t2p_l1045_ab2d5a769b_50)
                                        value_52 = local_t2p_l1045_ab2d5a769b_50
                                        value_53 = value_52
                                    local_t2p_l1046_8a5979f102_53 = value_53
                                    _roots.scopes[-1].append(local_t2p_l1046_8a5979f102_53)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_55 = local_t2p_l1043_5ebca06a31_45
                                    value_56 = _Cell(value_55)
                                    _stmt_stack[-1].append(value_56)
                                    value_57 = local_t2p_l1044_8a09be45bd_48
                                    value_58 = _Cell(value_57)
                                    _stmt_stack[-1].append(value_58)
                                    value_59 = local_t2p_l1046_8a5979f102_53
                                    value_60 = _Cell(value_59)
                                    _stmt_stack[-1].append(value_60)
                                    value_61 = _Cell(True)
                                    _stmt_stack[-1].append(value_61)
                                    value_62 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_56, value_58, value_60, value_61)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_63 = local_t2p_l1046_8a5979f102_53
                                value_64 = value_63
                            value_65 = _roots.keep(value_64)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_66 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_66)
                        raise _Return(value_66)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_67 = local_t2p_l1042_a61ab5391d_14.get()
                _stmt_stack[-1].append(value_67)
                value_68 = _Cell(value_67)
                _stmt_stack[-1].append(value_68)
                with _roots.heap.scope_context:
                    try:
                        value_69 = _Vector([], 0)
                        local_t2p_l1047_ebda1aa032_69 = _roots.bind(_Cell(value_69))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_71 = _roots.keep(local_t2p_l1047_ebda1aa032_69)
                    value_72 = value_71
                value_73 = _Cell(value_72)
                _stmt_stack[-1].append(value_73)
                value_74 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_73)
                _stmt_stack[-1].append(value_74)
                value_75 = _Cell(value_74)
                _stmt_stack[-1].append(value_75)
                value_76 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_68, value_75)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_77 = local_t2p_l1041_ac7d1b4b58_10
                        value_78 = _Cell(value_77)
                        _stmt_stack[-1].append(value_78)
                        value_79 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_78)
                        _stmt_stack[-1].append(value_79)
                        value_80 = _Cell(value_79)
                        _stmt_stack[-1].append(value_80)
                        value_81 = _Cell("values")
                        _stmt_stack[-1].append(value_81)
                        value_82 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_80, value_81)
                        _stmt_stack[-1].append(value_82)
                        value_83 = _Cell(value_82)
                        _stmt_stack[-1].append(value_83)
                        value_84 = unit_de618a50001c.fn_t2p_rt_core_ts_jsForOfStart_282654____0e673d8674(state, value_83)
                        _stmt_stack[-1].append(value_84)
                        local_t2p_l1048_766e164b27_84 = _roots.bind(_Cell(value_84))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_86 = local_t2p_l1048_766e164b27_84.get()
                        _stmt_stack[-1].append(value_86)
                        value_87 = _Cell(value_86)
                        _stmt_stack[-1].append(value_87)
                        value_88 = _Cell(0.0)
                        _stmt_stack[-1].append(value_88)
                        value_89 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_87, value_88)
                        local_t2p_l1049_1a0bc7ea77_89 = value_89
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_91 = None
                        try:
                            try:
                                with _roots.heap.statement_context:
                                    while True:
                                        try:
                                            value_93 = local_t2p_l1049_1a0bc7ea77_89
                                            value_94 = value_93 >= 0.0
                                            value_95 = value_94
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        if not value_95:
                                            break
                                        try:
                                            def value_96():
                                                nonlocal local_t2p_l1049_1a0bc7ea77_89
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_97 = local_t2p_l1048_766e164b27_84.get()
                                                        _stmt_stack[-1].append(value_97)
                                                        value_98 = _Cell(value_97)
                                                        _stmt_stack[-1].append(value_98)
                                                        value_99 = local_t2p_l1049_1a0bc7ea77_89
                                                        value_100 = _Cell(value_99)
                                                        _stmt_stack[-1].append(value_100)
                                                        value_101 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForOfAt_287495____d78341d09b(state, value_98, value_100)
                                                        _stmt_stack[-1].append(value_101)
                                                        local_t2p_l1050_c6e972a369_101 = value_101
                                                        _roots.scopes[-1].append(local_t2p_l1050_c6e972a369_101)
                                                    with _roots.heap.statement_context:
                                                        value_103 = local_t2p_l1050_c6e972a369_101
                                                        value_104 = _Cell(value_103)
                                                        _stmt_stack[-1].append(value_104)
                                                        value_105 = _Cell("undefined")
                                                        _stmt_stack[-1].append(value_105)
                                                        value_106 = _Cell(True)
                                                        _stmt_stack[-1].append(value_106)
                                                        value_107 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_105, value_106)
                                                        _stmt_stack[-1].append(value_107)
                                                        value_108 = _Cell(value_107)
                                                        _stmt_stack[-1].append(value_108)
                                                        value_109 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_104, value_108)
                                                        value_110 = value_109
                                                        value_111 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_110,))
                                                        _stmt_stack[-1].append(value_111)
                                                        value_112 = _Cell(value_111)
                                                        _stmt_stack[-1].append(value_112)
                                                        value_113 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_112)
                                                        if value_113:
                                                            with _roots.heap.statement_context:
                                                                value_114 = state.global____npm_cache_packages_e149b34141797f1bdf_9f9ee1bdbc.get()
                                                                _stmt_stack[-1].append(value_114)
                                                                value_115 = _Cell(value_114)
                                                                _stmt_stack[-1].append(value_115)
                                                                value_116 = _Cell("handleUnrepresentable")
                                                                _stmt_stack[-1].append(value_116)
                                                                value_117 = _Cell("handleUnrepresentable")
                                                                _stmt_stack[-1].append(value_117)
                                                                value_118 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_115, value_116, value_117)
                                                                _stmt_stack[-1].append(value_118)
                                                                value_119 = _Cell(value_118)
                                                                _stmt_stack[-1].append(value_119)
                                                                value_120 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                                _stmt_stack[-1].append(value_120)
                                                                value_121 = _Cell(value_120)
                                                                _stmt_stack[-1].append(value_121)
                                                                with _roots.heap.scope_context:
                                                                    try:
                                                                        value_122 = local_t2p_l1037_810c09e7d3_3.get()
                                                                        value_123 = _Cell(value_122)
                                                                        value_124 = local_t2p_l1038_e517f62b16_4.get()
                                                                        value_125 = _Cell(value_124)
                                                                        value_126 = local_t2p_l1039_1785849b0e_5.get()
                                                                        value_127 = _Cell(value_126)
                                                                        value_128 = local_t2p_l1040_4a3a623d6b_6.get()
                                                                        value_129 = _Cell(value_128)
                                                                        value_130 = "Literal `undefined` cannot be represented in JSON Schema"
                                                                        value_131 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_130,))
                                                                        value_132 = _Cell(value_131)
                                                                        value_133 = _Vector([value_123, value_125, value_127, value_129, value_132], 5)
                                                                        local_t2p_l1051_c275c7fbfe_133 = _roots.bind(_Cell(value_133))
                                                                    finally:
                                                                        if _stmt_heap.tables:
                                                                            _stmt_heap.work += 1
                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                _stmt_heap.collect()
                                                                    value_135 = _roots.keep(local_t2p_l1051_c275c7fbfe_133)
                                                                    value_136 = value_135
                                                                value_137 = _Cell(value_136)
                                                                _stmt_stack[-1].append(value_137)
                                                                value_138 = _Cell("handleUnrepresentable")
                                                                _stmt_stack[-1].append(value_138)
                                                                value_139 = _Cell(True)
                                                                _stmt_stack[-1].append(value_139)
                                                                value_140 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_119, value_121, value_137, value_138, value_139)
                                                                _stmt_stack[-1].append(value_140)
                                                                value_141 = _Cell(value_140)
                                                                _stmt_stack[-1].append(value_141)
                                                                value_142 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_141)
                                                                if value_142:
                                                                    with _roots.heap.statement_context:
                                                                        value_143 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                                        _stmt_stack[-1].append(value_143)
                                                                        raise _Return(value_143)
                                                                else:
                                                                    pass
                                                        else:
                                                            with _roots.heap.statement_context:
                                                                value_144 = local_t2p_l1050_c6e972a369_101
                                                                value_145 = _Cell(value_144)
                                                                _stmt_stack[-1].append(value_145)
                                                                value_146 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsTypeof_132606____0bac68399c(state, value_145)
                                                                value_147 = value_146
                                                                value_148 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_147,))
                                                                _stmt_stack[-1].append(value_148)
                                                                value_149 = _Cell(value_148)
                                                                _stmt_stack[-1].append(value_149)
                                                                value_150 = "bigint"
                                                                value_151 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_150,))
                                                                _stmt_stack[-1].append(value_151)
                                                                value_152 = _Cell(value_151)
                                                                _stmt_stack[-1].append(value_152)
                                                                value_153 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_149, value_152)
                                                                value_154 = value_153
                                                                value_155 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_154,))
                                                                _stmt_stack[-1].append(value_155)
                                                                value_156 = _Cell(value_155)
                                                                _stmt_stack[-1].append(value_156)
                                                                value_157 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_156)
                                                                if value_157:
                                                                    with _roots.heap.statement_context:
                                                                        value_158 = state.global____npm_cache_packages_e149b34141797f1bdf_9f9ee1bdbc.get()
                                                                        _stmt_stack[-1].append(value_158)
                                                                        value_159 = _Cell(value_158)
                                                                        _stmt_stack[-1].append(value_159)
                                                                        value_160 = _Cell("handleUnrepresentable")
                                                                        _stmt_stack[-1].append(value_160)
                                                                        value_161 = _Cell("handleUnrepresentable")
                                                                        _stmt_stack[-1].append(value_161)
                                                                        value_162 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_159, value_160, value_161)
                                                                        _stmt_stack[-1].append(value_162)
                                                                        value_163 = _Cell(value_162)
                                                                        _stmt_stack[-1].append(value_163)
                                                                        value_164 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                                        _stmt_stack[-1].append(value_164)
                                                                        value_165 = _Cell(value_164)
                                                                        _stmt_stack[-1].append(value_165)
                                                                        with _roots.heap.scope_context:
                                                                            try:
                                                                                value_166 = local_t2p_l1037_810c09e7d3_3.get()
                                                                                value_167 = _Cell(value_166)
                                                                                value_168 = local_t2p_l1038_e517f62b16_4.get()
                                                                                value_169 = _Cell(value_168)
                                                                                value_170 = local_t2p_l1039_1785849b0e_5.get()
                                                                                value_171 = _Cell(value_170)
                                                                                value_172 = local_t2p_l1040_4a3a623d6b_6.get()
                                                                                value_173 = _Cell(value_172)
                                                                                value_174 = "BigInt literals cannot be represented in JSON Schema"
                                                                                value_175 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_174,))
                                                                                value_176 = _Cell(value_175)
                                                                                value_177 = _Vector([value_167, value_169, value_171, value_173, value_176], 5)
                                                                                local_t2p_l1052_78b45c0cec_177 = _roots.bind(_Cell(value_177))
                                                                            finally:
                                                                                if _stmt_heap.tables:
                                                                                    _stmt_heap.work += 1
                                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                        _stmt_heap.collect()
                                                                            value_179 = _roots.keep(local_t2p_l1052_78b45c0cec_177)
                                                                            value_180 = value_179
                                                                        value_181 = _Cell(value_180)
                                                                        _stmt_stack[-1].append(value_181)
                                                                        value_182 = _Cell("handleUnrepresentable")
                                                                        _stmt_stack[-1].append(value_182)
                                                                        value_183 = _Cell(True)
                                                                        _stmt_stack[-1].append(value_183)
                                                                        value_184 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_163, value_165, value_181, value_182, value_183)
                                                                        _stmt_stack[-1].append(value_184)
                                                                        value_185 = _Cell(value_184)
                                                                        _stmt_stack[-1].append(value_185)
                                                                        value_186 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_185)
                                                                        if value_186:
                                                                            with _roots.heap.statement_context:
                                                                                value_187 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                                                _stmt_stack[-1].append(value_187)
                                                                                raise _Return(value_187)
                                                                        else:
                                                                            pass
                                                                    with _roots.heap.statement_context:
                                                                        with _roots.heap.scope_context:
                                                                            with _roots.heap.statement_context:
                                                                                value_188 = local_t2p_l1042_a61ab5391d_14.get()
                                                                                _stmt_stack[-1].append(value_188)
                                                                                value_189 = _Cell(value_188)
                                                                                _stmt_stack[-1].append(value_189)
                                                                                value_190 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_189)
                                                                                _stmt_stack[-1].append(value_190)
                                                                                local_t2p_l1053_2918442e62_190 = value_190
                                                                                _roots.scopes[-1].append(local_t2p_l1053_2918442e62_190)
                                                                            with _roots.heap.statement_context:
                                                                                value_192 = local_t2p_l1053_2918442e62_190
                                                                                value_193 = _Cell(value_192)
                                                                                _stmt_stack[-1].append(value_193)
                                                                                value_194 = "push"
                                                                                value_195 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_194,))
                                                                                _stmt_stack[-1].append(value_195)
                                                                                value_196 = _Cell(value_195)
                                                                                _stmt_stack[-1].append(value_196)
                                                                                value_197 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_193, value_196)
                                                                                _stmt_stack[-1].append(value_197)
                                                                                local_t2p_l1054_6d22659b4b_197 = value_197
                                                                                _roots.scopes[-1].append(local_t2p_l1054_6d22659b4b_197)
                                                                            with _roots.heap.statement_context:
                                                                                value_199 = local_t2p_l1053_2918442e62_190
                                                                                value_200 = _Cell(value_199)
                                                                                _stmt_stack[-1].append(value_200)
                                                                                value_201 = local_t2p_l1054_6d22659b4b_197
                                                                                value_202 = _Cell(value_201)
                                                                                _stmt_stack[-1].append(value_202)
                                                                                value_203 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_200, value_202)
                                                                                _stmt_stack[-1].append(value_203)
                                                                                local_t2p_l1055_c754651b30_203 = value_203
                                                                                _roots.scopes[-1].append(local_t2p_l1055_c754651b30_203)
                                                                            value_205 = local_t2p_l1055_c754651b30_203
                                                                            value_206 = _Cell(value_205)
                                                                            _stmt_stack[-1].append(value_206)
                                                                            value_207 = local_t2p_l1053_2918442e62_190
                                                                            value_208 = _Cell(value_207)
                                                                            _stmt_stack[-1].append(value_208)
                                                                            value_209 = local_t2p_l1054_6d22659b4b_197
                                                                            value_210 = _Cell(value_209)
                                                                            _stmt_stack[-1].append(value_210)
                                                                            with _roots.heap.scope_context:
                                                                                with _roots.heap.statement_context:
                                                                                    value_211 = _Cell("Number")
                                                                                    _stmt_stack[-1].append(value_211)
                                                                                    value_212 = _Cell(True)
                                                                                    _stmt_stack[-1].append(value_212)
                                                                                    value_213 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_211, value_212)
                                                                                    _stmt_stack[-1].append(value_213)
                                                                                    value_214 = _Cell(value_213)
                                                                                    _stmt_stack[-1].append(value_214)
                                                                                    value_215 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                                                    _stmt_stack[-1].append(value_215)
                                                                                    value_216 = _Cell(value_215)
                                                                                    _stmt_stack[-1].append(value_216)
                                                                                    with _roots.heap.scope_context:
                                                                                        try:
                                                                                            value_217 = local_t2p_l1050_c6e972a369_101
                                                                                            value_218 = _Cell(value_217)
                                                                                            value_219 = _Vector([value_218], 1)
                                                                                            local_t2p_l1056_07a6cac437_219 = _roots.bind(_Cell(value_219))
                                                                                        finally:
                                                                                            if _stmt_heap.tables:
                                                                                                _stmt_heap.work += 1
                                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                    _stmt_heap.collect()
                                                                                        value_221 = _roots.keep(local_t2p_l1056_07a6cac437_219)
                                                                                        value_222 = value_221
                                                                                    value_223 = _Cell(value_222)
                                                                                    _stmt_stack[-1].append(value_223)
                                                                                    value_224 = _Cell("Number")
                                                                                    _stmt_stack[-1].append(value_224)
                                                                                    value_225 = _Cell(True)
                                                                                    _stmt_stack[-1].append(value_225)
                                                                                    value_226 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_214, value_216, value_223, value_224, value_225)
                                                                                    _stmt_stack[-1].append(value_226)
                                                                                    value_227 = _Cell(value_226)
                                                                                    _stmt_stack[-1].append(value_227)
                                                                                    value_228 = _roots.keep(_Vector([value_227], 1))
                                                                                    local_t2p_l1057_38a370793d_228 = _roots.bind(_Cell(value_228))
                                                                                value_230 = _roots.keep(local_t2p_l1057_38a370793d_228)
                                                                                value_231 = value_230
                                                                            value_232 = _Cell(value_231)
                                                                            _stmt_stack[-1].append(value_232)
                                                                            value_233 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_206, value_208, value_210, value_232)
                                                                            _stmt_stack[-1].append(value_233)
                                                                            value_234 = value_233
                                                                else:
                                                                    with _roots.heap.statement_context:
                                                                        with _roots.heap.scope_context:
                                                                            with _roots.heap.statement_context:
                                                                                value_235 = local_t2p_l1042_a61ab5391d_14.get()
                                                                                _stmt_stack[-1].append(value_235)
                                                                                value_236 = _Cell(value_235)
                                                                                _stmt_stack[-1].append(value_236)
                                                                                value_237 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_236)
                                                                                _stmt_stack[-1].append(value_237)
                                                                                local_t2p_l1058_45c2ad1b1e_237 = value_237
                                                                                _roots.scopes[-1].append(local_t2p_l1058_45c2ad1b1e_237)
                                                                            with _roots.heap.statement_context:
                                                                                value_239 = local_t2p_l1058_45c2ad1b1e_237
                                                                                value_240 = _Cell(value_239)
                                                                                _stmt_stack[-1].append(value_240)
                                                                                value_241 = "push"
                                                                                value_242 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_241,))
                                                                                _stmt_stack[-1].append(value_242)
                                                                                value_243 = _Cell(value_242)
                                                                                _stmt_stack[-1].append(value_243)
                                                                                value_244 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_240, value_243)
                                                                                _stmt_stack[-1].append(value_244)
                                                                                local_t2p_l1059_28710943fe_244 = value_244
                                                                                _roots.scopes[-1].append(local_t2p_l1059_28710943fe_244)
                                                                            with _roots.heap.statement_context:
                                                                                value_246 = local_t2p_l1058_45c2ad1b1e_237
                                                                                value_247 = _Cell(value_246)
                                                                                _stmt_stack[-1].append(value_247)
                                                                                value_248 = local_t2p_l1059_28710943fe_244
                                                                                value_249 = _Cell(value_248)
                                                                                _stmt_stack[-1].append(value_249)
                                                                                value_250 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_247, value_249)
                                                                                _stmt_stack[-1].append(value_250)
                                                                                local_t2p_l1060_b52a25be5c_250 = value_250
                                                                                _roots.scopes[-1].append(local_t2p_l1060_b52a25be5c_250)
                                                                            value_252 = local_t2p_l1060_b52a25be5c_250
                                                                            value_253 = _Cell(value_252)
                                                                            _stmt_stack[-1].append(value_253)
                                                                            value_254 = local_t2p_l1058_45c2ad1b1e_237
                                                                            value_255 = _Cell(value_254)
                                                                            _stmt_stack[-1].append(value_255)
                                                                            value_256 = local_t2p_l1059_28710943fe_244
                                                                            value_257 = _Cell(value_256)
                                                                            _stmt_stack[-1].append(value_257)
                                                                            with _roots.heap.scope_context:
                                                                                try:
                                                                                    value_258 = local_t2p_l1050_c6e972a369_101
                                                                                    value_259 = _Cell(value_258)
                                                                                    value_260 = _Vector([value_259], 1)
                                                                                    local_t2p_l1061_5e89641294_260 = _roots.bind(_Cell(value_260))
                                                                                finally:
                                                                                    if _stmt_heap.tables:
                                                                                        _stmt_heap.work += 1
                                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                            _stmt_heap.collect()
                                                                                value_262 = _roots.keep(local_t2p_l1061_5e89641294_260)
                                                                                value_263 = value_262
                                                                            value_264 = _Cell(value_263)
                                                                            _stmt_stack[-1].append(value_264)
                                                                            value_265 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_253, value_255, value_257, value_264)
                                                                            _stmt_stack[-1].append(value_265)
                                                                            value_266 = value_265
                                            value_96()
                                        except _Continue:
                                            pass
                                        except _Break:
                                            break
                                        try:
                                            def value_267():
                                                nonlocal local_t2p_l1049_1a0bc7ea77_89
                                                _stmt_stack.append([])
                                                try:
                                                    value_268 = local_t2p_l1048_766e164b27_84.get()
                                                    _stmt_stack[-1].append(value_268)
                                                    value_269 = _Cell(value_268)
                                                    _stmt_stack[-1].append(value_269)
                                                    value_270 = local_t2p_l1049_1a0bc7ea77_89
                                                    value_271 = value_270 + 1.0
                                                    value_272 = _Cell(value_271)
                                                    _stmt_stack[-1].append(value_272)
                                                    value_273 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_269, value_272)
                                                    local_t2p_l1049_1a0bc7ea77_89 = value_273
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_267()
                                        except _Continue:
                                            continue
                                        except _Break:
                                            break
                            except _Thrown as value_92:
                                if value_92.type_key == "_exception_e18b50ad06c684":
                                    with _roots.heap.scope_context:
                                        local_t2p_l1062_6b4fc901c6_273 = _roots.bind(_Cell(value_92.value))
                                        with _roots.heap.statement_context:
                                            value_275 = None
                                            try:
                                                try:
                                                    def value_277():
                                                        nonlocal local_t2p_l1049_1a0bc7ea77_89
                                                        with _roots.heap.statement_context:
                                                            value_278 = local_t2p_l1048_766e164b27_84.get()
                                                            _stmt_stack[-1].append(value_278)
                                                            value_279 = _Cell(value_278)
                                                            _stmt_stack[-1].append(value_279)
                                                            value_280 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForOfClose_285116____88fcd48c70(state, value_279)
                                                    value_277()
                                                except _Thrown as value_276:
                                                    if value_276.type_key == "_exception_e18b50ad06c684":
                                                        with _roots.heap.scope_context:
                                                            local_t2p_l1063_0832bcb60b_280 = _roots.bind(_Cell(value_276.value))
                                                    else:
                                                        raise
                                            except BaseException as value_276:
                                                value_275 = value_276
                                            if not isinstance(value_275, (_Exit, _Abort)):
                                                try:
                                                    with _Unwinding(state, value_275):
                                                        pass
                                                except BaseException as value_276:
                                                    value_275 = value_276
                                            if value_275 is not None:
                                                raise value_275
                                        _stmt_stack.append([])
                                        try:
                                            value_282 = local_t2p_l1062_6b4fc901c6_273.get()
                                            _stmt_stack[-1].append(value_282)
                                            raise _Thrown("_exception_e18b50ad06c684", value_282, True)
                                        except (_Return, _Thrown) as _stmt_error:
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
                        except BaseException as value_92:
                            value_91 = value_92
                        if not isinstance(value_91, (_Exit, _Abort)):
                            try:
                                with _Unwinding(state, value_91):
                                    _stmt_stack.append([])
                                    try:
                                        value_283 = local_t2p_l1048_766e164b27_84.get()
                                        _stmt_stack[-1].append(value_283)
                                        value_284 = _Cell(value_283)
                                        _stmt_stack[-1].append(value_284)
                                        value_285 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForOfClose_285116____88fcd48c70(state, value_284)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                            except BaseException as value_92:
                                value_91 = value_92
                        if value_91 is not None:
                            raise value_91
            with _roots.heap.statement_context:
                value_286 = local_t2p_l1042_a61ab5391d_14.get()
                _stmt_stack[-1].append(value_286)
                value_287 = _Cell(value_286)
                _stmt_stack[-1].append(value_287)
                value_288 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_287)
                _stmt_stack[-1].append(value_288)
                value_289 = _Cell(value_288)
                _stmt_stack[-1].append(value_289)
                value_290 = _Cell("length")
                _stmt_stack[-1].append(value_290)
                value_291 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_289, value_290)
                _stmt_stack[-1].append(value_291)
                value_292 = _Cell(value_291)
                _stmt_stack[-1].append(value_292)
                value_293 = 0.0
                value_294 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_293,))
                _stmt_stack[-1].append(value_294)
                value_295 = _Cell(value_294)
                _stmt_stack[-1].append(value_295)
                value_296 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_292, value_295)
                value_297 = value_296
                value_298 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_297,))
                _stmt_stack[-1].append(value_298)
                value_299 = _Cell(value_298)
                _stmt_stack[-1].append(value_299)
                value_300 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_299)
                if value_300:
                    pass
                else:
                    with _roots.heap.statement_context:
                        value_301 = local_t2p_l1042_a61ab5391d_14.get()
                        _stmt_stack[-1].append(value_301)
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
                        value_308 = 1.0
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
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_316 = _Cell("val")
                                    _stmt_stack[-1].append(value_316)
                                    value_317 = _Cell(False)
                                    _stmt_stack[-1].append(value_317)
                                    value_318 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_316, value_317)
                                    _stmt_stack[-1].append(value_318)
                                    local_t2p_l1064_86bb99a3f7_318 = _roots.bind(_Cell(value_318))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_320 = local_t2p_l1064_86bb99a3f7_318.get()
                                    _stmt_stack[-1].append(value_320)
                                    value_321 = _Cell(value_320)
                                    _stmt_stack[-1].append(value_321)
                                    value_322 = local_t2p_l1042_a61ab5391d_14.get()
                                    _stmt_stack[-1].append(value_322)
                                    value_323 = _Cell(value_322)
                                    _stmt_stack[-1].append(value_323)
                                    value_324 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_323)
                                    _stmt_stack[-1].append(value_324)
                                    value_325 = _Cell(value_324)
                                    _stmt_stack[-1].append(value_325)
                                    value_326 = 0.0
                                    value_327 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_326,))
                                    _stmt_stack[-1].append(value_327)
                                    value_328 = _Cell(value_327)
                                    _stmt_stack[-1].append(value_328)
                                    value_329 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_325, value_328)
                                    _stmt_stack[-1].append(value_329)
                                    value_330 = _Cell(value_329)
                                    _stmt_stack[-1].append(value_330)
                                    value_331 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_321, value_330)
                                except (_Return, _Thrown) as _stmt_error:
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
                                        try:
                                            value_332 = local_t2p_l1039_1785849b0e_5.get()
                                            local_t2p_l1065_b6437e2bdf_332 = _roots.bind(_Cell(value_332))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        try:
                                            value_334 = "type"
                                            value_335 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_334,))
                                            local_t2p_l1066_a9cef2f0ee_335 = _roots.bind(_Cell(value_335))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        def value_337():
                                            with _roots.heap.scope_context:
                                                with _roots.heap.statement_context:
                                                    value_338 = local_t2p_l1064_86bb99a3f7_318.get()
                                                    _stmt_stack[-1].append(value_338)
                                                    value_339 = _Cell(value_338)
                                                    _stmt_stack[-1].append(value_339)
                                                    value_340 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_339)
                                                    _stmt_stack[-1].append(value_340)
                                                    value_341 = _Cell(value_340)
                                                    _stmt_stack[-1].append(value_341)
                                                    value_342 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                                                    _stmt_stack[-1].append(value_342)
                                                    value_343 = _Cell(value_342)
                                                    _stmt_stack[-1].append(value_343)
                                                    value_344 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_341, value_343)
                                                    value_345 = value_344
                                                    value_346 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_345,))
                                                    _stmt_stack[-1].append(value_346)
                                                    value_347 = _Cell(value_346)
                                                    _stmt_stack[-1].append(value_347)
                                                    value_348 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_347)
                                                    if value_348:
                                                        value_350 = "null"
                                                        value_351 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_350,))
                                                        _stmt_stack[-1].append(value_351)
                                                        value_349 = value_351
                                                    else:
                                                        value_352 = local_t2p_l1064_86bb99a3f7_318.get()
                                                        _stmt_stack[-1].append(value_352)
                                                        value_353 = _Cell(value_352)
                                                        _stmt_stack[-1].append(value_353)
                                                        value_354 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_353)
                                                        _stmt_stack[-1].append(value_354)
                                                        value_355 = _Cell(value_354)
                                                        _stmt_stack[-1].append(value_355)
                                                        value_356 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsTypeof_132606____0bac68399c(state, value_355)
                                                        value_357 = value_356
                                                        value_358 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_357,))
                                                        _stmt_stack[-1].append(value_358)
                                                        value_349 = value_358
                                                    local_t2p_l1067_c3e4b71e2a_358 = value_349
                                                    _roots.scopes[-1].append(local_t2p_l1067_c3e4b71e2a_358)
                                                _stmt_stack.append([])
                                                try:
                                                    value_360 = local_t2p_l1065_b6437e2bdf_332.get()
                                                    _stmt_stack[-1].append(value_360)
                                                    value_361 = _Cell(value_360)
                                                    _stmt_stack[-1].append(value_361)
                                                    value_362 = local_t2p_l1066_a9cef2f0ee_335.get()
                                                    _stmt_stack[-1].append(value_362)
                                                    value_363 = _Cell(value_362)
                                                    _stmt_stack[-1].append(value_363)
                                                    value_364 = local_t2p_l1067_c3e4b71e2a_358
                                                    value_365 = _Cell(value_364)
                                                    _stmt_stack[-1].append(value_365)
                                                    value_366 = _Cell(True)
                                                    _stmt_stack[-1].append(value_366)
                                                    value_367 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_361, value_363, value_365, value_366)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_368 = local_t2p_l1067_c3e4b71e2a_358
                                                value_369 = value_368
                                            return value_369
                                        value_370 = _roots.keep(value_337())
                                        value_371 = value_370
                                with _roots.heap.statement_context:
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_372 = local_t2p_l1038_e517f62b16_4.get()
                                            _stmt_stack[-1].append(value_372)
                                            value_373 = _Cell(value_372)
                                            _stmt_stack[-1].append(value_373)
                                            value_374 = _Cell("target")
                                            _stmt_stack[-1].append(value_374)
                                            value_375 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_373, value_374)
                                            _stmt_stack[-1].append(value_375)
                                            value_376 = _Cell(value_375)
                                            _stmt_stack[-1].append(value_376)
                                            value_377 = "draft-04"
                                            value_378 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_377,))
                                            _stmt_stack[-1].append(value_378)
                                            value_379 = _Cell(value_378)
                                            _stmt_stack[-1].append(value_379)
                                            value_380 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_376, value_379)
                                            value_381 = value_380
                                            value_382 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_381,))
                                            _stmt_stack[-1].append(value_382)
                                            local_t2p_l1068_9c6f4a6a20_382 = value_382
                                            _roots.scopes[-1].append(local_t2p_l1068_9c6f4a6a20_382)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_384 = local_t2p_l1068_9c6f4a6a20_382
                                        value_385 = _Cell(value_384)
                                        _stmt_stack[-1].append(value_385)
                                        value_386 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_385)
                                        if value_386:
                                            value_388 = local_t2p_l1068_9c6f4a6a20_382
                                            value_387 = value_388
                                        else:
                                            value_389 = local_t2p_l1038_e517f62b16_4.get()
                                            _stmt_stack[-1].append(value_389)
                                            value_390 = _Cell(value_389)
                                            _stmt_stack[-1].append(value_390)
                                            value_391 = _Cell("target")
                                            _stmt_stack[-1].append(value_391)
                                            value_392 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_390, value_391)
                                            _stmt_stack[-1].append(value_392)
                                            value_393 = _Cell(value_392)
                                            _stmt_stack[-1].append(value_393)
                                            value_394 = "openapi-3.0"
                                            value_395 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_394,))
                                            _stmt_stack[-1].append(value_395)
                                            value_396 = _Cell(value_395)
                                            _stmt_stack[-1].append(value_396)
                                            value_397 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_393, value_396)
                                            value_398 = value_397
                                            value_399 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_398,))
                                            _stmt_stack[-1].append(value_399)
                                            value_387 = value_399
                                        value_400 = _roots.keep(value_387)
                                    value_401 = _Cell(value_400)
                                    _stmt_stack[-1].append(value_401)
                                    value_402 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_401)
                                    if value_402:
                                        def value_403():
                                            with _roots.heap.statement_context:
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_404 = local_t2p_l1039_1785849b0e_5.get()
                                                        local_t2p_l1069_35e641afb9_404 = value_404
                                                        _roots.scopes[-1].append(local_t2p_l1069_35e641afb9_404)
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    try:
                                                        value_406 = "enum"
                                                        value_407 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_406,))
                                                        local_t2p_l1070_222e61ecf2_407 = value_407
                                                        _roots.scopes[-1].append(local_t2p_l1070_222e61ecf2_407)
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.statement_context:
                                                                    value_409 = local_t2p_l1064_86bb99a3f7_318.get()
                                                                    _stmt_stack[-1].append(value_409)
                                                                    value_410 = _Cell(value_409)
                                                                    _stmt_stack[-1].append(value_410)
                                                                    value_411 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_410)
                                                                    _stmt_stack[-1].append(value_411)
                                                                    value_412 = _Cell(value_411)
                                                                    _stmt_stack[-1].append(value_412)
                                                                    value_413 = _roots.keep(_Vector([value_412], 1))
                                                                    local_t2p_l1071_f0f9021633_413 = _roots.bind(_Cell(value_413))
                                                                value_415 = _roots.keep(local_t2p_l1071_f0f9021633_413)
                                                                value_416 = value_415
                                                            value_417 = _Cell(value_416)
                                                            _stmt_stack[-1].append(value_417)
                                                            value_418 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_417)
                                                            _stmt_stack[-1].append(value_418)
                                                            local_t2p_l1072_381d99d455_418 = value_418
                                                            _roots.scopes[-1].append(local_t2p_l1072_381d99d455_418)
                                                        with _roots.heap.statement_context:
                                                            value_420 = local_t2p_l1069_35e641afb9_404
                                                            value_421 = _Cell(value_420)
                                                            _stmt_stack[-1].append(value_421)
                                                            value_422 = local_t2p_l1070_222e61ecf2_407
                                                            value_423 = _Cell(value_422)
                                                            _stmt_stack[-1].append(value_423)
                                                            value_424 = local_t2p_l1072_381d99d455_418
                                                            value_425 = _Cell(value_424)
                                                            _stmt_stack[-1].append(value_425)
                                                            value_426 = _Cell(True)
                                                            _stmt_stack[-1].append(value_426)
                                                            value_427 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_421, value_423, value_425, value_426)
                                                        value_428 = local_t2p_l1072_381d99d455_418
                                                        value_429 = value_428
                                                    value_430 = _roots.keep(value_429)
                                        value_403()
                                    else:
                                        def value_431():
                                            with _roots.heap.statement_context:
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_432 = local_t2p_l1039_1785849b0e_5.get()
                                                        local_t2p_l1073_d3f4cd62d8_432 = value_432
                                                        _roots.scopes[-1].append(local_t2p_l1073_d3f4cd62d8_432)
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    try:
                                                        value_434 = "const"
                                                        value_435 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_434,))
                                                        local_t2p_l1074_a84142884e_435 = value_435
                                                        _roots.scopes[-1].append(local_t2p_l1074_a84142884e_435)
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            value_437 = local_t2p_l1064_86bb99a3f7_318.get()
                                                            _stmt_stack[-1].append(value_437)
                                                            value_438 = _Cell(value_437)
                                                            _stmt_stack[-1].append(value_438)
                                                            value_439 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_438)
                                                            _stmt_stack[-1].append(value_439)
                                                            local_t2p_l1075_ffeb29e619_439 = value_439
                                                            _roots.scopes[-1].append(local_t2p_l1075_ffeb29e619_439)
                                                        with _roots.heap.statement_context:
                                                            value_441 = local_t2p_l1073_d3f4cd62d8_432
                                                            value_442 = _Cell(value_441)
                                                            _stmt_stack[-1].append(value_442)
                                                            value_443 = local_t2p_l1074_a84142884e_435
                                                            value_444 = _Cell(value_443)
                                                            _stmt_stack[-1].append(value_444)
                                                            value_445 = local_t2p_l1075_ffeb29e619_439
                                                            value_446 = _Cell(value_445)
                                                            _stmt_stack[-1].append(value_446)
                                                            value_447 = _Cell(True)
                                                            _stmt_stack[-1].append(value_447)
                                                            value_448 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_442, value_444, value_446, value_447)
                                                        value_449 = local_t2p_l1075_ffeb29e619_439
                                                        value_450 = value_449
                                                    value_451 = _roots.keep(value_450)
                                        value_431()
                        else:
                            with _roots.heap.statement_context:
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_452 = local_t2p_l1042_a61ab5391d_14.get()
                                        _stmt_stack[-1].append(value_452)
                                        value_453 = _Cell(value_452)
                                        _stmt_stack[-1].append(value_453)
                                        value_454 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_453)
                                        _stmt_stack[-1].append(value_454)
                                        local_t2p_l1076_f52cbb6b74_454 = value_454
                                        _roots.scopes[-1].append(local_t2p_l1076_f52cbb6b74_454)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_456 = local_t2p_l1076_f52cbb6b74_454
                                        value_457 = _Cell(value_456)
                                        _stmt_stack[-1].append(value_457)
                                        value_458 = "every"
                                        value_459 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_458,))
                                        _stmt_stack[-1].append(value_459)
                                        value_460 = _Cell(value_459)
                                        _stmt_stack[-1].append(value_460)
                                        value_461 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_457, value_460)
                                        _stmt_stack[-1].append(value_461)
                                        local_t2p_l1077_62f6da52b6_461 = value_461
                                        _roots.scopes[-1].append(local_t2p_l1077_62f6da52b6_461)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_463 = local_t2p_l1076_f52cbb6b74_454
                                        value_464 = _Cell(value_463)
                                        _stmt_stack[-1].append(value_464)
                                        value_465 = local_t2p_l1077_62f6da52b6_461
                                        value_466 = _Cell(value_465)
                                        _stmt_stack[-1].append(value_466)
                                        value_467 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_464, value_466)
                                        _stmt_stack[-1].append(value_467)
                                        local_t2p_l1078_67d9741ce8_467 = value_467
                                        _roots.scopes[-1].append(local_t2p_l1078_67d9741ce8_467)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_469 = local_t2p_l1078_67d9741ce8_467
                                    value_470 = _Cell(value_469)
                                    _stmt_stack[-1].append(value_470)
                                    value_471 = local_t2p_l1076_f52cbb6b74_454
                                    value_472 = _Cell(value_471)
                                    _stmt_stack[-1].append(value_472)
                                    value_473 = local_t2p_l1077_62f6da52b6_461
                                    value_474 = _Cell(value_473)
                                    _stmt_stack[-1].append(value_474)
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_475 = _Cell("")
                                            _stmt_stack[-1].append(value_475)
                                            value_476 = _Cell(1.0)
                                            _stmt_stack[-1].append(value_476)
                                            value_477 = _Cell("(v) => typeof v === \"number\"")
                                            _stmt_stack[-1].append(value_477)
                                            value_478 = _Cell(False)
                                            _stmt_stack[-1].append(value_478)
                                            value_479 = _Cell(True)
                                            _stmt_stack[-1].append(value_479)
                                            def value_480():
                                                def invoke(argument0, argument1, argument2, argument3):
                                                    return unit_8372636341b8.fn____npm_cache_packages_e149b34141797f1bdf_47ea9bb64b(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                                def clone():
                                                    return value_480()
                                                return _Function(unit_8372636341b8.fn____npm_cache_packages_e149b34141797f1bdf_47ea9bb64b, invoke, clone, state._function_code(unit_8372636341b8.fn____npm_cache_packages_e149b34141797f1bdf_47ea9bb64b), (state, ))
                                            value_481 = _roots.keep(value_480())
                                            value_482 = _Cell(value_481)
                                            _stmt_stack[-1].append(value_482)
                                            value_483 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_475, value_476, value_477, value_478, value_479, value_482)
                                            _stmt_stack[-1].append(value_483)
                                            value_484 = _Cell(value_483)
                                            _stmt_stack[-1].append(value_484)
                                            value_485 = _roots.keep(_Vector([value_484], 1))
                                            local_t2p_l1079_9cc8432b89_485 = _roots.bind(_Cell(value_485))
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_487 = _roots.keep(local_t2p_l1079_9cc8432b89_485)
                                        value_488 = value_487
                                    value_489 = _Cell(value_488)
                                    _stmt_stack[-1].append(value_489)
                                    value_490 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_470, value_472, value_474, value_489)
                                    _stmt_stack[-1].append(value_490)
                                    value_491 = value_490
                                value_492 = _Cell(value_491)
                                _stmt_stack[-1].append(value_492)
                                value_493 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_492)
                                if value_493:
                                    with _roots.heap.statement_context:
                                        def value_494():
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_495 = local_t2p_l1039_1785849b0e_5.get()
                                                    local_t2p_l1080_1e6d6bb388_495 = value_495
                                                    _roots.scopes[-1].append(local_t2p_l1080_1e6d6bb388_495)
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                try:
                                                    value_497 = "type"
                                                    value_498 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_497,))
                                                    local_t2p_l1081_3a73078b19_498 = value_498
                                                    _roots.scopes[-1].append(local_t2p_l1081_3a73078b19_498)
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_500 = "number"
                                                        value_501 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_500,))
                                                        local_t2p_l1082_f5e6d694dc_501 = value_501
                                                        _roots.scopes[-1].append(local_t2p_l1082_f5e6d694dc_501)
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    with _roots.heap.statement_context:
                                                        value_503 = local_t2p_l1080_1e6d6bb388_495
                                                        value_504 = _Cell(value_503)
                                                        _stmt_stack[-1].append(value_504)
                                                        value_505 = local_t2p_l1081_3a73078b19_498
                                                        value_506 = _Cell(value_505)
                                                        _stmt_stack[-1].append(value_506)
                                                        value_507 = local_t2p_l1082_f5e6d694dc_501
                                                        value_508 = _Cell(value_507)
                                                        _stmt_stack[-1].append(value_508)
                                                        value_509 = _Cell(True)
                                                        _stmt_stack[-1].append(value_509)
                                                        value_510 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_504, value_506, value_508, value_509)
                                                    value_511 = local_t2p_l1082_f5e6d694dc_501
                                                    value_512 = value_511
                                                value_513 = _roots.keep(value_512)
                                            return value_513
                                        value_514 = _roots.keep(value_494())
                                else:
                                    pass
                            with _roots.heap.statement_context:
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_515 = local_t2p_l1042_a61ab5391d_14.get()
                                        _stmt_stack[-1].append(value_515)
                                        value_516 = _Cell(value_515)
                                        _stmt_stack[-1].append(value_516)
                                        value_517 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_516)
                                        _stmt_stack[-1].append(value_517)
                                        local_t2p_l1083_5432959034_517 = value_517
                                        _roots.scopes[-1].append(local_t2p_l1083_5432959034_517)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_519 = local_t2p_l1083_5432959034_517
                                        value_520 = _Cell(value_519)
                                        _stmt_stack[-1].append(value_520)
                                        value_521 = "every"
                                        value_522 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_521,))
                                        _stmt_stack[-1].append(value_522)
                                        value_523 = _Cell(value_522)
                                        _stmt_stack[-1].append(value_523)
                                        value_524 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_520, value_523)
                                        _stmt_stack[-1].append(value_524)
                                        local_t2p_l1084_e30b5e190e_524 = value_524
                                        _roots.scopes[-1].append(local_t2p_l1084_e30b5e190e_524)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_526 = local_t2p_l1083_5432959034_517
                                        value_527 = _Cell(value_526)
                                        _stmt_stack[-1].append(value_527)
                                        value_528 = local_t2p_l1084_e30b5e190e_524
                                        value_529 = _Cell(value_528)
                                        _stmt_stack[-1].append(value_529)
                                        value_530 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_527, value_529)
                                        _stmt_stack[-1].append(value_530)
                                        local_t2p_l1085_1218bcd9c5_530 = value_530
                                        _roots.scopes[-1].append(local_t2p_l1085_1218bcd9c5_530)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_532 = local_t2p_l1085_1218bcd9c5_530
                                    value_533 = _Cell(value_532)
                                    _stmt_stack[-1].append(value_533)
                                    value_534 = local_t2p_l1083_5432959034_517
                                    value_535 = _Cell(value_534)
                                    _stmt_stack[-1].append(value_535)
                                    value_536 = local_t2p_l1084_e30b5e190e_524
                                    value_537 = _Cell(value_536)
                                    _stmt_stack[-1].append(value_537)
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_538 = _Cell("")
                                            _stmt_stack[-1].append(value_538)
                                            value_539 = _Cell(1.0)
                                            _stmt_stack[-1].append(value_539)
                                            value_540 = _Cell("(v) => typeof v === \"string\"")
                                            _stmt_stack[-1].append(value_540)
                                            value_541 = _Cell(False)
                                            _stmt_stack[-1].append(value_541)
                                            value_542 = _Cell(True)
                                            _stmt_stack[-1].append(value_542)
                                            def value_543():
                                                def invoke(argument0, argument1, argument2, argument3):
                                                    return unit_d20b8c3527a4.fn____npm_cache_packages_e149b34141797f1bdf_b03a87871d(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                                def clone():
                                                    return value_543()
                                                return _Function(unit_d20b8c3527a4.fn____npm_cache_packages_e149b34141797f1bdf_b03a87871d, invoke, clone, state._function_code(unit_d20b8c3527a4.fn____npm_cache_packages_e149b34141797f1bdf_b03a87871d), (state, ))
                                            value_544 = _roots.keep(value_543())
                                            value_545 = _Cell(value_544)
                                            _stmt_stack[-1].append(value_545)
                                            value_546 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_538, value_539, value_540, value_541, value_542, value_545)
                                            _stmt_stack[-1].append(value_546)
                                            value_547 = _Cell(value_546)
                                            _stmt_stack[-1].append(value_547)
                                            value_548 = _roots.keep(_Vector([value_547], 1))
                                            local_t2p_l1086_57a3be4a1d_548 = _roots.bind(_Cell(value_548))
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_550 = _roots.keep(local_t2p_l1086_57a3be4a1d_548)
                                        value_551 = value_550
                                    value_552 = _Cell(value_551)
                                    _stmt_stack[-1].append(value_552)
                                    value_553 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_533, value_535, value_537, value_552)
                                    _stmt_stack[-1].append(value_553)
                                    value_554 = value_553
                                value_555 = _Cell(value_554)
                                _stmt_stack[-1].append(value_555)
                                value_556 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_555)
                                if value_556:
                                    with _roots.heap.statement_context:
                                        def value_557():
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_558 = local_t2p_l1039_1785849b0e_5.get()
                                                    local_t2p_l1087_3316335c97_558 = value_558
                                                    _roots.scopes[-1].append(local_t2p_l1087_3316335c97_558)
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                try:
                                                    value_560 = "type"
                                                    value_561 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_560,))
                                                    local_t2p_l1088_6ec90a5108_561 = value_561
                                                    _roots.scopes[-1].append(local_t2p_l1088_6ec90a5108_561)
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_563 = "string"
                                                        value_564 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_563,))
                                                        local_t2p_l1089_a8052eb324_564 = value_564
                                                        _roots.scopes[-1].append(local_t2p_l1089_a8052eb324_564)
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    with _roots.heap.statement_context:
                                                        value_566 = local_t2p_l1087_3316335c97_558
                                                        value_567 = _Cell(value_566)
                                                        _stmt_stack[-1].append(value_567)
                                                        value_568 = local_t2p_l1088_6ec90a5108_561
                                                        value_569 = _Cell(value_568)
                                                        _stmt_stack[-1].append(value_569)
                                                        value_570 = local_t2p_l1089_a8052eb324_564
                                                        value_571 = _Cell(value_570)
                                                        _stmt_stack[-1].append(value_571)
                                                        value_572 = _Cell(True)
                                                        _stmt_stack[-1].append(value_572)
                                                        value_573 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_567, value_569, value_571, value_572)
                                                    value_574 = local_t2p_l1089_a8052eb324_564
                                                    value_575 = value_574
                                                value_576 = _roots.keep(value_575)
                                            return value_576
                                        value_577 = _roots.keep(value_557())
                                else:
                                    pass
                            with _roots.heap.statement_context:
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_578 = local_t2p_l1042_a61ab5391d_14.get()
                                        _stmt_stack[-1].append(value_578)
                                        value_579 = _Cell(value_578)
                                        _stmt_stack[-1].append(value_579)
                                        value_580 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_579)
                                        _stmt_stack[-1].append(value_580)
                                        local_t2p_l1090_04032e6ced_580 = value_580
                                        _roots.scopes[-1].append(local_t2p_l1090_04032e6ced_580)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_582 = local_t2p_l1090_04032e6ced_580
                                        value_583 = _Cell(value_582)
                                        _stmt_stack[-1].append(value_583)
                                        value_584 = "every"
                                        value_585 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_584,))
                                        _stmt_stack[-1].append(value_585)
                                        value_586 = _Cell(value_585)
                                        _stmt_stack[-1].append(value_586)
                                        value_587 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_583, value_586)
                                        _stmt_stack[-1].append(value_587)
                                        local_t2p_l1091_b2f5ec971b_587 = value_587
                                        _roots.scopes[-1].append(local_t2p_l1091_b2f5ec971b_587)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_589 = local_t2p_l1090_04032e6ced_580
                                        value_590 = _Cell(value_589)
                                        _stmt_stack[-1].append(value_590)
                                        value_591 = local_t2p_l1091_b2f5ec971b_587
                                        value_592 = _Cell(value_591)
                                        _stmt_stack[-1].append(value_592)
                                        value_593 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_590, value_592)
                                        _stmt_stack[-1].append(value_593)
                                        local_t2p_l1092_b1d9b8ff39_593 = value_593
                                        _roots.scopes[-1].append(local_t2p_l1092_b1d9b8ff39_593)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_595 = local_t2p_l1092_b1d9b8ff39_593
                                    value_596 = _Cell(value_595)
                                    _stmt_stack[-1].append(value_596)
                                    value_597 = local_t2p_l1090_04032e6ced_580
                                    value_598 = _Cell(value_597)
                                    _stmt_stack[-1].append(value_598)
                                    value_599 = local_t2p_l1091_b2f5ec971b_587
                                    value_600 = _Cell(value_599)
                                    _stmt_stack[-1].append(value_600)
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_601 = _Cell("")
                                            _stmt_stack[-1].append(value_601)
                                            value_602 = _Cell(1.0)
                                            _stmt_stack[-1].append(value_602)
                                            value_603 = _Cell("(v) => typeof v === \"boolean\"")
                                            _stmt_stack[-1].append(value_603)
                                            value_604 = _Cell(False)
                                            _stmt_stack[-1].append(value_604)
                                            value_605 = _Cell(True)
                                            _stmt_stack[-1].append(value_605)
                                            def value_606():
                                                def invoke(argument0, argument1, argument2, argument3):
                                                    return unit_d20b8c3527a4.fn____npm_cache_packages_e149b34141797f1bdf_7b714a849d(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                                def clone():
                                                    return value_606()
                                                return _Function(unit_d20b8c3527a4.fn____npm_cache_packages_e149b34141797f1bdf_7b714a849d, invoke, clone, state._function_code(unit_d20b8c3527a4.fn____npm_cache_packages_e149b34141797f1bdf_7b714a849d), (state, ))
                                            value_607 = _roots.keep(value_606())
                                            value_608 = _Cell(value_607)
                                            _stmt_stack[-1].append(value_608)
                                            value_609 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_601, value_602, value_603, value_604, value_605, value_608)
                                            _stmt_stack[-1].append(value_609)
                                            value_610 = _Cell(value_609)
                                            _stmt_stack[-1].append(value_610)
                                            value_611 = _roots.keep(_Vector([value_610], 1))
                                            local_t2p_l1093_c475a4fb51_611 = _roots.bind(_Cell(value_611))
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_613 = _roots.keep(local_t2p_l1093_c475a4fb51_611)
                                        value_614 = value_613
                                    value_615 = _Cell(value_614)
                                    _stmt_stack[-1].append(value_615)
                                    value_616 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_596, value_598, value_600, value_615)
                                    _stmt_stack[-1].append(value_616)
                                    value_617 = value_616
                                value_618 = _Cell(value_617)
                                _stmt_stack[-1].append(value_618)
                                value_619 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_618)
                                if value_619:
                                    with _roots.heap.statement_context:
                                        def value_620():
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_621 = local_t2p_l1039_1785849b0e_5.get()
                                                    local_t2p_l1094_94c0690383_621 = value_621
                                                    _roots.scopes[-1].append(local_t2p_l1094_94c0690383_621)
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                try:
                                                    value_623 = "type"
                                                    value_624 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_623,))
                                                    local_t2p_l1095_baf5403672_624 = value_624
                                                    _roots.scopes[-1].append(local_t2p_l1095_baf5403672_624)
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_626 = "boolean"
                                                        value_627 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_626,))
                                                        local_t2p_l1096_5d05e007d6_627 = value_627
                                                        _roots.scopes[-1].append(local_t2p_l1096_5d05e007d6_627)
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    with _roots.heap.statement_context:
                                                        value_629 = local_t2p_l1094_94c0690383_621
                                                        value_630 = _Cell(value_629)
                                                        _stmt_stack[-1].append(value_630)
                                                        value_631 = local_t2p_l1095_baf5403672_624
                                                        value_632 = _Cell(value_631)
                                                        _stmt_stack[-1].append(value_632)
                                                        value_633 = local_t2p_l1096_5d05e007d6_627
                                                        value_634 = _Cell(value_633)
                                                        _stmt_stack[-1].append(value_634)
                                                        value_635 = _Cell(True)
                                                        _stmt_stack[-1].append(value_635)
                                                        value_636 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_630, value_632, value_634, value_635)
                                                    value_637 = local_t2p_l1096_5d05e007d6_627
                                                    value_638 = value_637
                                                value_639 = _roots.keep(value_638)
                                            return value_639
                                        value_640 = _roots.keep(value_620())
                                else:
                                    pass
                            with _roots.heap.statement_context:
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_641 = local_t2p_l1042_a61ab5391d_14.get()
                                        _stmt_stack[-1].append(value_641)
                                        value_642 = _Cell(value_641)
                                        _stmt_stack[-1].append(value_642)
                                        value_643 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_642)
                                        _stmt_stack[-1].append(value_643)
                                        local_t2p_l1097_e0f447ecb2_643 = value_643
                                        _roots.scopes[-1].append(local_t2p_l1097_e0f447ecb2_643)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_645 = local_t2p_l1097_e0f447ecb2_643
                                        value_646 = _Cell(value_645)
                                        _stmt_stack[-1].append(value_646)
                                        value_647 = "every"
                                        value_648 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_647,))
                                        _stmt_stack[-1].append(value_648)
                                        value_649 = _Cell(value_648)
                                        _stmt_stack[-1].append(value_649)
                                        value_650 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_646, value_649)
                                        _stmt_stack[-1].append(value_650)
                                        local_t2p_l1098_5d247c8d0c_650 = value_650
                                        _roots.scopes[-1].append(local_t2p_l1098_5d247c8d0c_650)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_652 = local_t2p_l1097_e0f447ecb2_643
                                        value_653 = _Cell(value_652)
                                        _stmt_stack[-1].append(value_653)
                                        value_654 = local_t2p_l1098_5d247c8d0c_650
                                        value_655 = _Cell(value_654)
                                        _stmt_stack[-1].append(value_655)
                                        value_656 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_653, value_655)
                                        _stmt_stack[-1].append(value_656)
                                        local_t2p_l1099_8ad209721c_656 = value_656
                                        _roots.scopes[-1].append(local_t2p_l1099_8ad209721c_656)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_658 = local_t2p_l1099_8ad209721c_656
                                    value_659 = _Cell(value_658)
                                    _stmt_stack[-1].append(value_659)
                                    value_660 = local_t2p_l1097_e0f447ecb2_643
                                    value_661 = _Cell(value_660)
                                    _stmt_stack[-1].append(value_661)
                                    value_662 = local_t2p_l1098_5d247c8d0c_650
                                    value_663 = _Cell(value_662)
                                    _stmt_stack[-1].append(value_663)
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_664 = _Cell("")
                                            _stmt_stack[-1].append(value_664)
                                            value_665 = _Cell(1.0)
                                            _stmt_stack[-1].append(value_665)
                                            value_666 = _Cell("(v) => v === null")
                                            _stmt_stack[-1].append(value_666)
                                            value_667 = _Cell(False)
                                            _stmt_stack[-1].append(value_667)
                                            value_668 = _Cell(True)
                                            _stmt_stack[-1].append(value_668)
                                            def value_669():
                                                def invoke(argument0, argument1, argument2, argument3):
                                                    return unit_d20b8c3527a4.fn____npm_cache_packages_e149b34141797f1bdf_d976ea06e2(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                                def clone():
                                                    return value_669()
                                                return _Function(unit_d20b8c3527a4.fn____npm_cache_packages_e149b34141797f1bdf_d976ea06e2, invoke, clone, state._function_code(unit_d20b8c3527a4.fn____npm_cache_packages_e149b34141797f1bdf_d976ea06e2), (state, ))
                                            value_670 = _roots.keep(value_669())
                                            value_671 = _Cell(value_670)
                                            _stmt_stack[-1].append(value_671)
                                            value_672 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_664, value_665, value_666, value_667, value_668, value_671)
                                            _stmt_stack[-1].append(value_672)
                                            value_673 = _Cell(value_672)
                                            _stmt_stack[-1].append(value_673)
                                            value_674 = _roots.keep(_Vector([value_673], 1))
                                            local_t2p_l1100_f951e1fb31_674 = _roots.bind(_Cell(value_674))
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_676 = _roots.keep(local_t2p_l1100_f951e1fb31_674)
                                        value_677 = value_676
                                    value_678 = _Cell(value_677)
                                    _stmt_stack[-1].append(value_678)
                                    value_679 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_659, value_661, value_663, value_678)
                                    _stmt_stack[-1].append(value_679)
                                    value_680 = value_679
                                value_681 = _Cell(value_680)
                                _stmt_stack[-1].append(value_681)
                                value_682 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_681)
                                if value_682:
                                    with _roots.heap.statement_context:
                                        def value_683():
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_684 = local_t2p_l1039_1785849b0e_5.get()
                                                    local_t2p_l1101_34f40f1705_684 = value_684
                                                    _roots.scopes[-1].append(local_t2p_l1101_34f40f1705_684)
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                try:
                                                    value_686 = "type"
                                                    value_687 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_686,))
                                                    local_t2p_l1102_f3c56e2d52_687 = value_687
                                                    _roots.scopes[-1].append(local_t2p_l1102_f3c56e2d52_687)
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_689 = "null"
                                                        value_690 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_689,))
                                                        local_t2p_l1103_a74c1398dc_690 = value_690
                                                        _roots.scopes[-1].append(local_t2p_l1103_a74c1398dc_690)
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    with _roots.heap.statement_context:
                                                        value_692 = local_t2p_l1101_34f40f1705_684
                                                        value_693 = _Cell(value_692)
                                                        _stmt_stack[-1].append(value_693)
                                                        value_694 = local_t2p_l1102_f3c56e2d52_687
                                                        value_695 = _Cell(value_694)
                                                        _stmt_stack[-1].append(value_695)
                                                        value_696 = local_t2p_l1103_a74c1398dc_690
                                                        value_697 = _Cell(value_696)
                                                        _stmt_stack[-1].append(value_697)
                                                        value_698 = _Cell(True)
                                                        _stmt_stack[-1].append(value_698)
                                                        value_699 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_693, value_695, value_697, value_698)
                                                    value_700 = local_t2p_l1103_a74c1398dc_690
                                                    value_701 = value_700
                                                value_702 = _roots.keep(value_701)
                                            return value_702
                                        value_703 = _roots.keep(value_683())
                                else:
                                    pass
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    try:
                                        value_704 = local_t2p_l1039_1785849b0e_5.get()
                                        local_t2p_l1104_b2e9ccb814_704 = value_704
                                        _roots.scopes[-1].append(local_t2p_l1104_b2e9ccb814_704)
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    try:
                                        value_706 = "enum"
                                        value_707 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_706,))
                                        local_t2p_l1105_9b84fb5548_707 = value_707
                                        _roots.scopes[-1].append(local_t2p_l1105_9b84fb5548_707)
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_709 = local_t2p_l1042_a61ab5391d_14.get()
                                            _stmt_stack[-1].append(value_709)
                                            value_710 = _Cell(value_709)
                                            _stmt_stack[-1].append(value_710)
                                            value_711 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_710)
                                            _stmt_stack[-1].append(value_711)
                                            local_t2p_l1106_9c8d00aa3c_711 = value_711
                                            _roots.scopes[-1].append(local_t2p_l1106_9c8d00aa3c_711)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        _stmt_stack.append([])
                                        try:
                                            value_713 = local_t2p_l1104_b2e9ccb814_704
                                            value_714 = _Cell(value_713)
                                            _stmt_stack[-1].append(value_714)
                                            value_715 = local_t2p_l1105_9b84fb5548_707
                                            value_716 = _Cell(value_715)
                                            _stmt_stack[-1].append(value_716)
                                            value_717 = local_t2p_l1106_9c8d00aa3c_711
                                            value_718 = _Cell(value_717)
                                            _stmt_stack[-1].append(value_718)
                                            value_719 = _Cell(True)
                                            _stmt_stack[-1].append(value_719)
                                            value_720 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_714, value_716, value_718, value_719)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_721 = local_t2p_l1106_9c8d00aa3c_711
                                        value_722 = value_721
                                    value_723 = _roots.keep(value_722)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_724 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_724)
                raise _Return(value_724)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_589258efa2 = False
def fn____npm_cache_packages_e149b34141797f1bdf_589258efa2(state, local_t2p_l1107_9cec19b6df_0, local_t2p_l1108_afe448de57_1, local_t2p_l1109_d7d3661532_2, local_t2p_l1110_fb1984120f_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_589258efa2"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_589258efa2, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_589258efa2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_589258efa2 = True
    with state._heap.frame(state, (local_t2p_l1107_9cec19b6df_0, local_t2p_l1108_afe448de57_1, local_t2p_l1109_d7d3661532_2, local_t2p_l1110_fb1984120f_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l1110_fb1984120f_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l1107_9cec19b6df_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l1108_afe448de57_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l1110_fb1984120f_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l1110_fb1984120f_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l1110_fb1984120f_3.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(2.0)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_22, value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l1110_fb1984120f_3.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(3.0)
                _stmt_stack[-1].append(value_28)
                value_29 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_27, value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = fn____npm_cache_packages_e149b34141797f1bdf_3bcc5b828c(state, value_6, value_8, value_10, value_15, value_20, value_25, value_30)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_e4e14c04c6 = False
def fn____npm_cache_packages_e149b34141797f1bdf_e4e14c04c6(state, local_t2p_l1373_3dd7f02064_0, local_t2p_l1374_66dc219c2c_1, local_t2p_l1375_ec670c2adc_2, local_t2p_l1376_1843ceeb01_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_e4e14c04c6"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_e4e14c04c6, unit_c1e6fe15c088, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_e4e14c04c6:
        from pcc_npm_zod.units.v4.core.json_schema_processors_4f9652e92f.functions import part_1 as unit_c1e6fe15c088
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_e4e14c04c6 = True
    with state._heap.frame(state, (local_t2p_l1373_3dd7f02064_0, local_t2p_l1374_66dc219c2c_1, local_t2p_l1375_ec670c2adc_2, local_t2p_l1376_1843ceeb01_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l1376_1843ceeb01_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l1373_3dd7f02064_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l1374_66dc219c2c_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l1376_1843ceeb01_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l1376_1843ceeb01_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l1376_1843ceeb01_3.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(2.0)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_22, value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l1376_1843ceeb01_3.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(3.0)
                _stmt_stack[-1].append(value_28)
                value_29 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_27, value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = unit_c1e6fe15c088.fn____npm_cache_packages_e149b34141797f1bdf_19943d6b56(state, value_6, value_8, value_10, value_15, value_20, value_25, value_30)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_0f711d95f1 = False
def fn____npm_cache_packages_e149b34141797f1bdf_0f711d95f1(state, local_t2p_l1419_3bca362783_0, local_t2p_l1420_5cc24457d0_1, local_t2p_l1421_7a7f85c6ff_2, local_t2p_l1422_0c1ef68a4a_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_0f711d95f1"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_0f711d95f1, unit_232313f05355, unit_51fda80c043a, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_0f711d95f1:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_0f711d95f1 = True
    with state._heap.frame(state, (local_t2p_l1419_3bca362783_0, local_t2p_l1420_5cc24457d0_1, local_t2p_l1421_7a7f85c6ff_2, local_t2p_l1422_0c1ef68a4a_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_5 = local_t2p_l1422_0c1ef68a4a_3.get()
                        _stmt_stack[-1].append(value_5)
                        value_6 = _Cell(value_5)
                        _stmt_stack[-1].append(value_6)
                        value_7 = "allOf"
                        value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_7,))
                        _stmt_stack[-1].append(value_8)
                        value_9 = _Cell(value_8)
                        _stmt_stack[-1].append(value_9)
                        value_10 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsIn_395481____1ba714026b(state, value_6, value_9)
                        value_11 = value_10
                        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_11,))
                        _stmt_stack[-1].append(value_12)
                        local_t2p_l1423_b61c97da51_12 = value_12
                        _roots.scopes[-1].append(local_t2p_l1423_b61c97da51_12)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_14 = local_t2p_l1423_b61c97da51_12
                    value_15 = _Cell(value_14)
                    _stmt_stack[-1].append(value_15)
                    value_16 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_15)
                    if value_16:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_18 = _Cell("Object")
                                _stmt_stack[-1].append(value_18)
                                value_19 = _Cell(True)
                                _stmt_stack[-1].append(value_19)
                                value_20 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_18, value_19)
                                _stmt_stack[-1].append(value_20)
                                local_t2p_l1424_668479c746_20 = value_20
                                _roots.scopes[-1].append(local_t2p_l1424_668479c746_20)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_22 = local_t2p_l1424_668479c746_20
                                value_23 = _Cell(value_22)
                                _stmt_stack[-1].append(value_23)
                                value_24 = "keys"
                                value_25 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_24,))
                                _stmt_stack[-1].append(value_25)
                                value_26 = _Cell(value_25)
                                _stmt_stack[-1].append(value_26)
                                value_27 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_23, value_26)
                                _stmt_stack[-1].append(value_27)
                                local_t2p_l1425_1dcc05f7da_27 = value_27
                                _roots.scopes[-1].append(local_t2p_l1425_1dcc05f7da_27)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_29 = local_t2p_l1424_668479c746_20
                                value_30 = _Cell(value_29)
                                _stmt_stack[-1].append(value_30)
                                value_31 = local_t2p_l1425_1dcc05f7da_27
                                value_32 = _Cell(value_31)
                                _stmt_stack[-1].append(value_32)
                                value_33 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_30, value_32)
                                _stmt_stack[-1].append(value_33)
                                local_t2p_l1426_ff7fc8d328_33 = value_33
                                _roots.scopes[-1].append(local_t2p_l1426_ff7fc8d328_33)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_35 = local_t2p_l1426_ff7fc8d328_33
                            value_36 = _Cell(value_35)
                            _stmt_stack[-1].append(value_36)
                            value_37 = local_t2p_l1424_668479c746_20
                            value_38 = _Cell(value_37)
                            _stmt_stack[-1].append(value_38)
                            value_39 = local_t2p_l1425_1dcc05f7da_27
                            value_40 = _Cell(value_39)
                            _stmt_stack[-1].append(value_40)
                            with _roots.heap.scope_context:
                                try:
                                    value_41 = local_t2p_l1422_0c1ef68a4a_3.get()
                                    value_42 = _Cell(value_41)
                                    value_43 = _Vector([value_42], 1)
                                    local_t2p_l1427_6d872f23b1_43 = _roots.bind(_Cell(value_43))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_45 = _roots.keep(local_t2p_l1427_6d872f23b1_43)
                                value_46 = value_45
                            value_47 = _Cell(value_46)
                            _stmt_stack[-1].append(value_47)
                            value_48 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_36, value_38, value_40, value_47)
                            _stmt_stack[-1].append(value_48)
                            value_49 = value_48
                        value_50 = _Cell(value_49)
                        _stmt_stack[-1].append(value_50)
                        value_51 = _Cell("length")
                        _stmt_stack[-1].append(value_51)
                        value_52 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_50, value_51)
                        _stmt_stack[-1].append(value_52)
                        value_53 = _Cell(value_52)
                        _stmt_stack[-1].append(value_53)
                        value_54 = 1.0
                        value_55 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_54,))
                        _stmt_stack[-1].append(value_55)
                        value_56 = _Cell(value_55)
                        _stmt_stack[-1].append(value_56)
                        value_57 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_53, value_56)
                        value_58 = value_57
                        value_59 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_58,))
                        _stmt_stack[-1].append(value_59)
                        value_17 = value_59
                    else:
                        value_60 = local_t2p_l1423_b61c97da51_12
                        value_17 = value_60
                    value_61 = _roots.keep(value_17)
                _roots.operands[0].append(value_61)
                return value_61
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_20e6c55ff3 = False
def fn____npm_cache_packages_e149b34141797f1bdf_20e6c55ff3(state, local_t2p_l1608_e83a8139ff_0, local_t2p_l1609_1393d963e2_1, local_t2p_l1610_c5bb484954_2, local_t2p_l1611_a7bad2e2da_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_20e6c55ff3"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_20e6c55ff3, unit_8372636341b8, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_20e6c55ff3:
        from pcc_npm_zod.units.v4.core.json_schema_processors_4f9652e92f.functions import part_5 as unit_8372636341b8
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_20e6c55ff3 = True
    with state._heap.frame(state, (local_t2p_l1608_e83a8139ff_0, local_t2p_l1609_1393d963e2_1, local_t2p_l1610_c5bb484954_2, local_t2p_l1611_a7bad2e2da_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l1611_a7bad2e2da_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l1608_e83a8139ff_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l1609_1393d963e2_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l1611_a7bad2e2da_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_8372636341b8.fn____npm_cache_packages_e149b34141797f1bdf_d0fd3ea53e(state, value_6, value_8, value_10, value_15)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_8351613e9a = False
def fn____npm_cache_packages_e149b34141797f1bdf_8351613e9a(state, local_t2p_l1737_c8d83a8490_0, local_t2p_l1738_b927b68822_1, local_t2p_l1739_18e2cbe73b_2, local_t2p_l1740_c799d710c8_3, local_t2p_l1741_52cb2ec999_4, local_t2p_l1742_86d2310fff_5, local_t2p_l1743_be3afb5a83_6):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_8351613e9a"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_8351613e9a, unit_1cd8e40752bf, unit_232313f05355, unit_3d0c4d3b503e, unit_5f1acd6a945c, unit_73e301235121, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_8351613e9a:
        from pcc_npm_zod.units.v4.core import to_json_schema_2660ebdc59 as unit_1cd8e40752bf
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_8351613e9a = True
    with state._heap.frame(state, (local_t2p_l1737_c8d83a8490_0, local_t2p_l1738_b927b68822_1, local_t2p_l1739_18e2cbe73b_2, local_t2p_l1740_c799d710c8_3, local_t2p_l1741_52cb2ec999_4, local_t2p_l1742_86d2310fff_5, local_t2p_l1743_be3afb5a83_6,)) as _roots:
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
                local_t2p_l1744_8831f91762_10 = value_10
                _roots.scopes[-1].append(local_t2p_l1744_8831f91762_10)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_12 = _Cell("inner")
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(False)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                local_t2p_l1745_aac493346b_14 = value_14
                _roots.scopes[-1].append(local_t2p_l1745_aac493346b_14)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_16 = _Cell("seen")
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(False)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_16, value_17)
                _stmt_stack[-1].append(value_18)
                local_t2p_l1746_0f8e5d6a4a_18 = value_18
                _roots.scopes[-1].append(local_t2p_l1746_0f8e5d6a4a_18)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_20 = local_t2p_l1744_8831f91762_10
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l1740_c799d710c8_3.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell("_zod")
                _stmt_stack[-1].append(value_24)
                value_25 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_23, value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell("def")
                _stmt_stack[-1].append(value_27)
                value_28 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_26, value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_21, value_29)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_31 = local_t2p_l1745_aac493346b_14
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = state.global____npm_cache_packages_e149b34141797f1bdf_9f9ee1bdbc.get()
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell("processSchema")
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell("processSchema")
                _stmt_stack[-1].append(value_36)
                value_37 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_34, value_35, value_36)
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
                        value_41 = local_t2p_l1744_8831f91762_10
                        value_42 = _Cell(value_41)
                        _stmt_stack[-1].append(value_42)
                        value_43 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_42)
                        _stmt_stack[-1].append(value_43)
                        value_44 = _Cell(value_43)
                        _stmt_stack[-1].append(value_44)
                        value_45 = _Cell("innerType")
                        _stmt_stack[-1].append(value_45)
                        value_46 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_44, value_45)
                        _stmt_stack[-1].append(value_46)
                        value_47 = _Cell(value_46)
                        _stmt_stack[-1].append(value_47)
                        value_48 = local_t2p_l1741_52cb2ec999_4.get()
                        _stmt_stack[-1].append(value_48)
                        value_49 = _Cell(value_48)
                        _stmt_stack[-1].append(value_49)
                        value_50 = local_t2p_l1743_be3afb5a83_6.get()
                        _stmt_stack[-1].append(value_50)
                        value_51 = _Cell(value_50)
                        _stmt_stack[-1].append(value_51)
                        value_52 = _roots.keep(_Vector([value_47, value_49, value_51], 3))
                        local_t2p_l1747_13cc937230_52 = _roots.bind(_Cell(value_52))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_54 = _roots.keep(local_t2p_l1747_13cc937230_52)
                    value_55 = value_54
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = _Cell("processSchema")
                _stmt_stack[-1].append(value_57)
                value_58 = _Cell(True)
                _stmt_stack[-1].append(value_58)
                value_59 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_38, value_40, value_56, value_57, value_58)
                _stmt_stack[-1].append(value_59)
                value_60 = _Cell(value_59)
                _stmt_stack[-1].append(value_60)
                value_61 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_32, value_60)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_62 = local_t2p_l1746_0f8e5d6a4a_18
                value_63 = _Cell(value_62)
                _stmt_stack[-1].append(value_63)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_64 = local_t2p_l1741_52cb2ec999_4.get()
                        _stmt_stack[-1].append(value_64)
                        value_65 = _Cell(value_64)
                        _stmt_stack[-1].append(value_65)
                        value_66 = _Cell("seen")
                        _stmt_stack[-1].append(value_66)
                        value_67 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_65, value_66)
                        _stmt_stack[-1].append(value_67)
                        local_t2p_l1748_bf64237973_67 = value_67
                        _roots.scopes[-1].append(local_t2p_l1748_bf64237973_67)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_69 = local_t2p_l1748_bf64237973_67
                        value_70 = _Cell(value_69)
                        _stmt_stack[-1].append(value_70)
                        value_71 = "get"
                        value_72 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_71,))
                        _stmt_stack[-1].append(value_72)
                        value_73 = _Cell(value_72)
                        _stmt_stack[-1].append(value_73)
                        value_74 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_70, value_73)
                        _stmt_stack[-1].append(value_74)
                        local_t2p_l1749_56fde570e9_74 = value_74
                        _roots.scopes[-1].append(local_t2p_l1749_56fde570e9_74)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_76 = local_t2p_l1748_bf64237973_67
                        value_77 = _Cell(value_76)
                        _stmt_stack[-1].append(value_77)
                        value_78 = local_t2p_l1749_56fde570e9_74
                        value_79 = _Cell(value_78)
                        _stmt_stack[-1].append(value_79)
                        value_80 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_77, value_79)
                        _stmt_stack[-1].append(value_80)
                        local_t2p_l1750_e488db930d_80 = value_80
                        _roots.scopes[-1].append(local_t2p_l1750_e488db930d_80)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_82 = local_t2p_l1750_e488db930d_80
                    value_83 = _Cell(value_82)
                    _stmt_stack[-1].append(value_83)
                    value_84 = local_t2p_l1748_bf64237973_67
                    value_85 = _Cell(value_84)
                    _stmt_stack[-1].append(value_85)
                    value_86 = local_t2p_l1749_56fde570e9_74
                    value_87 = _Cell(value_86)
                    _stmt_stack[-1].append(value_87)
                    with _roots.heap.scope_context:
                        try:
                            value_88 = local_t2p_l1740_c799d710c8_3.get()
                            value_89 = _Cell(value_88)
                            value_90 = _Vector([value_89], 1)
                            local_t2p_l1751_5e65aafe8c_90 = _roots.bind(_Cell(value_90))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_92 = _roots.keep(local_t2p_l1751_5e65aafe8c_90)
                        value_93 = value_92
                    value_94 = _Cell(value_93)
                    _stmt_stack[-1].append(value_94)
                    value_95 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_83, value_85, value_87, value_94)
                    _stmt_stack[-1].append(value_95)
                    value_96 = value_95
                value_97 = _Cell(value_96)
                _stmt_stack[-1].append(value_97)
                value_98 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_63, value_97)
            except (_Return, _Thrown) as _stmt_error:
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
                value_99 = local_t2p_l1741_52cb2ec999_4.get()
                _stmt_stack[-1].append(value_99)
                value_100 = _Cell(value_99)
                _stmt_stack[-1].append(value_100)
                value_101 = _Cell("target")
                _stmt_stack[-1].append(value_101)
                value_102 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_100, value_101)
                _stmt_stack[-1].append(value_102)
                value_103 = _Cell(value_102)
                _stmt_stack[-1].append(value_103)
                value_104 = "openapi-3.0"
                value_105 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_104,))
                _stmt_stack[-1].append(value_105)
                value_106 = _Cell(value_105)
                _stmt_stack[-1].append(value_106)
                value_107 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_103, value_106)
                value_108 = value_107
                value_109 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_108,))
                _stmt_stack[-1].append(value_109)
                value_110 = _Cell(value_109)
                _stmt_stack[-1].append(value_110)
                value_111 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_110)
                if value_111:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_112 = local_t2p_l1746_0f8e5d6a4a_18
                                value_113 = _Cell(value_112)
                                _stmt_stack[-1].append(value_113)
                                value_114 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_113)
                                _stmt_stack[-1].append(value_114)
                                local_t2p_l1752_a379a55461_114 = value_114
                                _roots.scopes[-1].append(local_t2p_l1752_a379a55461_114)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_116 = "ref"
                                value_117 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_116,))
                                local_t2p_l1753_86c471d44f_117 = value_117
                                _roots.scopes[-1].append(local_t2p_l1753_86c471d44f_117)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_119 = local_t2p_l1744_8831f91762_10
                                    value_120 = _Cell(value_119)
                                    _stmt_stack[-1].append(value_120)
                                    value_121 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_120)
                                    _stmt_stack[-1].append(value_121)
                                    value_122 = _Cell(value_121)
                                    _stmt_stack[-1].append(value_122)
                                    value_123 = _Cell("innerType")
                                    _stmt_stack[-1].append(value_123)
                                    value_124 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_122, value_123)
                                    _stmt_stack[-1].append(value_124)
                                    local_t2p_l1754_c6fa8987d4_124 = value_124
                                    _roots.scopes[-1].append(local_t2p_l1754_c6fa8987d4_124)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_126 = local_t2p_l1752_a379a55461_114
                                    value_127 = _Cell(value_126)
                                    _stmt_stack[-1].append(value_127)
                                    value_128 = local_t2p_l1753_86c471d44f_117
                                    value_129 = _Cell(value_128)
                                    _stmt_stack[-1].append(value_129)
                                    value_130 = local_t2p_l1754_c6fa8987d4_124
                                    value_131 = _Cell(value_130)
                                    _stmt_stack[-1].append(value_131)
                                    value_132 = _Cell(True)
                                    _stmt_stack[-1].append(value_132)
                                    value_133 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_127, value_129, value_131, value_132)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_134 = local_t2p_l1754_c6fa8987d4_124
                                value_135 = value_134
                            value_136 = _roots.keep(value_135)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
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
                                value_137 = local_t2p_l1742_86d2310fff_5.get()
                                local_t2p_l1755_fd2098fd46_137 = value_137
                                _roots.scopes[-1].append(local_t2p_l1755_fd2098fd46_137)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            try:
                                value_139 = "nullable"
                                value_140 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_139,))
                                local_t2p_l1756_25fbec2ec3_140 = value_140
                                _roots.scopes[-1].append(local_t2p_l1756_25fbec2ec3_140)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.scope_context:
                                try:
                                    value_142 = True
                                    value_143 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_142,))
                                    local_t2p_l1757_1d9acc1885_143 = value_143
                                    _roots.scopes[-1].append(local_t2p_l1757_1d9acc1885_143)
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_145 = local_t2p_l1755_fd2098fd46_137
                                    value_146 = _Cell(value_145)
                                    _stmt_stack[-1].append(value_146)
                                    value_147 = local_t2p_l1756_25fbec2ec3_140
                                    value_148 = _Cell(value_147)
                                    _stmt_stack[-1].append(value_148)
                                    value_149 = local_t2p_l1757_1d9acc1885_143
                                    value_150 = _Cell(value_149)
                                    _stmt_stack[-1].append(value_150)
                                    value_151 = _Cell(True)
                                    _stmt_stack[-1].append(value_151)
                                    value_152 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_146, value_148, value_150, value_151)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_153 = local_t2p_l1757_1d9acc1885_143
                                value_154 = value_153
                            value_155 = _roots.keep(value_154)
                    except (_Return, _Thrown) as _stmt_error:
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
                            try:
                                value_156 = local_t2p_l1742_86d2310fff_5.get()
                                local_t2p_l1758_fe53652931_156 = value_156
                                _roots.scopes[-1].append(local_t2p_l1758_fe53652931_156)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            try:
                                value_158 = "anyOf"
                                value_159 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_158,))
                                local_t2p_l1759_d77ab98d2b_159 = value_159
                                _roots.scopes[-1].append(local_t2p_l1759_d77ab98d2b_159)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.scope_context:
                                with _roots.heap.statement_context:
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_161 = local_t2p_l1745_aac493346b_14
                                            value_162 = _Cell(value_161)
                                            _stmt_stack[-1].append(value_162)
                                            value_163 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_162)
                                            _stmt_stack[-1].append(value_163)
                                            value_164 = _Cell(value_163)
                                            _stmt_stack[-1].append(value_164)
                                            def value_165():
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_166 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                                        _stmt_stack[-1].append(value_166)
                                                        local_t2p_l1760_a56754c5c5_166 = value_166
                                                        _roots.scopes[-1].append(local_t2p_l1760_a56754c5c5_166)
                                                    with _roots.heap.statement_context:
                                                        value_168 = local_t2p_l1760_a56754c5c5_166
                                                        value_169 = _Cell(value_168)
                                                        _stmt_stack[-1].append(value_169)
                                                        value_170 = _Cell("type")
                                                        _stmt_stack[-1].append(value_170)
                                                        value_171 = "null"
                                                        value_172 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_171,))
                                                        _stmt_stack[-1].append(value_172)
                                                        value_173 = _Cell(value_172)
                                                        _stmt_stack[-1].append(value_173)
                                                        value_174 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_169, value_170, value_173)
                                                    value_175 = local_t2p_l1760_a56754c5c5_166
                                                    value_176 = value_175
                                                return value_176
                                            value_177 = _roots.keep(value_165())
                                            value_178 = _Cell(value_177)
                                            _stmt_stack[-1].append(value_178)
                                            value_179 = _roots.keep(_Vector([value_164, value_178], 2))
                                            local_t2p_l1761_226bbb179e_179 = _roots.bind(_Cell(value_179))
                                        value_181 = _roots.keep(local_t2p_l1761_226bbb179e_179)
                                        value_182 = value_181
                                    value_183 = _Cell(value_182)
                                    _stmt_stack[-1].append(value_183)
                                    value_184 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_183)
                                    _stmt_stack[-1].append(value_184)
                                    local_t2p_l1762_7b5c061821_184 = value_184
                                    _roots.scopes[-1].append(local_t2p_l1762_7b5c061821_184)
                                _stmt_stack.append([])
                                try:
                                    value_186 = local_t2p_l1758_fe53652931_156
                                    value_187 = _Cell(value_186)
                                    _stmt_stack[-1].append(value_187)
                                    value_188 = local_t2p_l1759_d77ab98d2b_159
                                    value_189 = _Cell(value_188)
                                    _stmt_stack[-1].append(value_189)
                                    value_190 = local_t2p_l1762_7b5c061821_184
                                    value_191 = _Cell(value_190)
                                    _stmt_stack[-1].append(value_191)
                                    value_192 = _Cell(True)
                                    _stmt_stack[-1].append(value_192)
                                    value_193 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_187, value_189, value_191, value_192)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_194 = local_t2p_l1762_7b5c061821_184
                                value_195 = value_194
                            value_196 = _roots.keep(value_195)
            try:
                value_197 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_197)
                return value_197
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_09b7858ca8 = False
def fn____npm_cache_packages_e149b34141797f1bdf_09b7858ca8(state, local_t2p_l1804_e97a3c71a2_0, local_t2p_l1805_e6b1443515_1, local_t2p_l1806_b3808705ac_2, local_t2p_l1807_3763327257_3, local_t2p_l1808_8d3b704df6_4, local_t2p_l1809_c7c1522d57_5, local_t2p_l1810_149d83d473_6):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_09b7858ca8"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_09b7858ca8, unit_0ff292b212bb, unit_1cd8e40752bf, unit_232313f05355, unit_5f1acd6a945c, unit_7b3fe7ddb961, unit_8372636341b8, unit_8bbb157562b1, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_09b7858ca8:
        from pcc_npm_zod.units.v4.core import json_schema_processors_4f9652e92f as unit_0ff292b212bb
        from pcc_npm_zod.units.v4.core import to_json_schema_2660ebdc59 as unit_1cd8e40752bf
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_npm_zod.units.v4.core.json_schema_processors_4f9652e92f.functions import part_5 as unit_8372636341b8
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_09b7858ca8 = True
    with state._heap.frame(state, (local_t2p_l1804_e97a3c71a2_0, local_t2p_l1805_e6b1443515_1, local_t2p_l1806_b3808705ac_2, local_t2p_l1807_3763327257_3, local_t2p_l1808_8d3b704df6_4, local_t2p_l1809_c7c1522d57_5, local_t2p_l1810_149d83d473_6,)) as _roots:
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
                local_t2p_l1811_fc8bc43709_10 = value_10
                _roots.scopes[-1].append(local_t2p_l1811_fc8bc43709_10)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                local_t2p_l1812_08ddfd15f3_14 = value_14
                _roots.scopes[-1].append(local_t2p_l1812_08ddfd15f3_14)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_16 = _Cell("value")
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(False)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_16, value_17)
                _stmt_stack[-1].append(value_18)
                local_t2p_l1813_869e7240c7_18 = value_18
                _roots.scopes[-1].append(local_t2p_l1813_869e7240c7_18)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_20 = local_t2p_l1811_fc8bc43709_10
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l1807_3763327257_3.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell("_zod")
                _stmt_stack[-1].append(value_24)
                value_25 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_23, value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell("def")
                _stmt_stack[-1].append(value_27)
                value_28 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_26, value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_21, value_29)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_31 = state.global____npm_cache_packages_e149b34141797f1bdf_9f9ee1bdbc.get()
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell("processSchema")
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell("processSchema")
                _stmt_stack[-1].append(value_34)
                value_35 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_32, value_33, value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_39 = local_t2p_l1811_fc8bc43709_10
                        value_40 = _Cell(value_39)
                        _stmt_stack[-1].append(value_40)
                        value_41 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_40)
                        _stmt_stack[-1].append(value_41)
                        value_42 = _Cell(value_41)
                        _stmt_stack[-1].append(value_42)
                        value_43 = _Cell("innerType")
                        _stmt_stack[-1].append(value_43)
                        value_44 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_42, value_43)
                        _stmt_stack[-1].append(value_44)
                        value_45 = _Cell(value_44)
                        _stmt_stack[-1].append(value_45)
                        value_46 = local_t2p_l1808_8d3b704df6_4.get()
                        _stmt_stack[-1].append(value_46)
                        value_47 = _Cell(value_46)
                        _stmt_stack[-1].append(value_47)
                        value_48 = local_t2p_l1810_149d83d473_6.get()
                        _stmt_stack[-1].append(value_48)
                        value_49 = _Cell(value_48)
                        _stmt_stack[-1].append(value_49)
                        value_50 = _roots.keep(_Vector([value_45, value_47, value_49], 3))
                        local_t2p_l1814_a6b4e07565_50 = _roots.bind(_Cell(value_50))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_52 = _roots.keep(local_t2p_l1814_a6b4e07565_50)
                    value_53 = value_52
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = _Cell("processSchema")
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell(True)
                _stmt_stack[-1].append(value_56)
                value_57 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_36, value_38, value_54, value_55, value_56)
                _stmt_stack[-1].append(value_57)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_58 = local_t2p_l1812_08ddfd15f3_14
                value_59 = _Cell(value_58)
                _stmt_stack[-1].append(value_59)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_60 = local_t2p_l1808_8d3b704df6_4.get()
                        _stmt_stack[-1].append(value_60)
                        value_61 = _Cell(value_60)
                        _stmt_stack[-1].append(value_61)
                        value_62 = _Cell("seen")
                        _stmt_stack[-1].append(value_62)
                        value_63 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_61, value_62)
                        _stmt_stack[-1].append(value_63)
                        local_t2p_l1815_54b1aa7ace_63 = value_63
                        _roots.scopes[-1].append(local_t2p_l1815_54b1aa7ace_63)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_65 = local_t2p_l1815_54b1aa7ace_63
                        value_66 = _Cell(value_65)
                        _stmt_stack[-1].append(value_66)
                        value_67 = "get"
                        value_68 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_67,))
                        _stmt_stack[-1].append(value_68)
                        value_69 = _Cell(value_68)
                        _stmt_stack[-1].append(value_69)
                        value_70 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_66, value_69)
                        _stmt_stack[-1].append(value_70)
                        local_t2p_l1816_4de8ee08d1_70 = value_70
                        _roots.scopes[-1].append(local_t2p_l1816_4de8ee08d1_70)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_72 = local_t2p_l1815_54b1aa7ace_63
                        value_73 = _Cell(value_72)
                        _stmt_stack[-1].append(value_73)
                        value_74 = local_t2p_l1816_4de8ee08d1_70
                        value_75 = _Cell(value_74)
                        _stmt_stack[-1].append(value_75)
                        value_76 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_73, value_75)
                        _stmt_stack[-1].append(value_76)
                        local_t2p_l1817_f1d8fe27b6_76 = value_76
                        _roots.scopes[-1].append(local_t2p_l1817_f1d8fe27b6_76)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_78 = local_t2p_l1817_f1d8fe27b6_76
                    value_79 = _Cell(value_78)
                    _stmt_stack[-1].append(value_79)
                    value_80 = local_t2p_l1815_54b1aa7ace_63
                    value_81 = _Cell(value_80)
                    _stmt_stack[-1].append(value_81)
                    value_82 = local_t2p_l1816_4de8ee08d1_70
                    value_83 = _Cell(value_82)
                    _stmt_stack[-1].append(value_83)
                    with _roots.heap.scope_context:
                        try:
                            value_84 = local_t2p_l1807_3763327257_3.get()
                            value_85 = _Cell(value_84)
                            value_86 = _Vector([value_85], 1)
                            local_t2p_l1818_e739cb0fcb_86 = _roots.bind(_Cell(value_86))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_88 = _roots.keep(local_t2p_l1818_e739cb0fcb_86)
                        value_89 = value_88
                    value_90 = _Cell(value_89)
                    _stmt_stack[-1].append(value_90)
                    value_91 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_79, value_81, value_83, value_90)
                    _stmt_stack[-1].append(value_91)
                    value_92 = value_91
                value_93 = _Cell(value_92)
                _stmt_stack[-1].append(value_93)
                value_94 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_59, value_93)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_95 = local_t2p_l1812_08ddfd15f3_14
                        value_96 = _Cell(value_95)
                        _stmt_stack[-1].append(value_96)
                        value_97 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_96)
                        _stmt_stack[-1].append(value_97)
                        local_t2p_l1819_a9f6c5765b_97 = value_97
                        _roots.scopes[-1].append(local_t2p_l1819_a9f6c5765b_97)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_99 = "ref"
                        value_100 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_99,))
                        local_t2p_l1820_ade621eb4f_100 = value_100
                        _roots.scopes[-1].append(local_t2p_l1820_ade621eb4f_100)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_102 = local_t2p_l1811_fc8bc43709_10
                            value_103 = _Cell(value_102)
                            _stmt_stack[-1].append(value_103)
                            value_104 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_103)
                            _stmt_stack[-1].append(value_104)
                            value_105 = _Cell(value_104)
                            _stmt_stack[-1].append(value_105)
                            value_106 = _Cell("innerType")
                            _stmt_stack[-1].append(value_106)
                            value_107 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_105, value_106)
                            _stmt_stack[-1].append(value_107)
                            local_t2p_l1821_0790a6e4dc_107 = value_107
                            _roots.scopes[-1].append(local_t2p_l1821_0790a6e4dc_107)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_109 = local_t2p_l1819_a9f6c5765b_97
                            value_110 = _Cell(value_109)
                            _stmt_stack[-1].append(value_110)
                            value_111 = local_t2p_l1820_ade621eb4f_100
                            value_112 = _Cell(value_111)
                            _stmt_stack[-1].append(value_112)
                            value_113 = local_t2p_l1821_0790a6e4dc_107
                            value_114 = _Cell(value_113)
                            _stmt_stack[-1].append(value_114)
                            value_115 = _Cell(True)
                            _stmt_stack[-1].append(value_115)
                            value_116 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_110, value_112, value_114, value_115)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_117 = local_t2p_l1821_0790a6e4dc_107
                        value_118 = value_117
                    value_119 = _roots.keep(value_118)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_120 = local_t2p_l1813_869e7240c7_18
                value_121 = _Cell(value_120)
                _stmt_stack[-1].append(value_121)
                value_122 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_json_schema_processors_js:29326")
                _stmt_stack[-1].append(value_122)
                value_123 = _Cell("serializeDefaultValue")
                _stmt_stack[-1].append(value_123)
                value_124 = _Cell(5.0)
                _stmt_stack[-1].append(value_124)
                value_125 = _Cell("function serializeDefaultValue(value, schema, ctx, json, params) {\n    let unrepresentable = false;\n    const serialized = JSON.stringify(value, (_, val) => {\n        if (typeof val !== \"bigint\")\n            return val;\n        unrepresentable = true;\n        return null;\n    });\n    if (!unrepresentable)\n        return JSON.parse(serialized);\n    handleUnrepresentable(schema, ctx, json, params, \"BigInt defaults cannot be represented in JSON Schema\");\n    return UNREPRESENTABLE_DEFAULT;\n}")
                _stmt_stack[-1].append(value_125)
                value_126 = _Cell(True)
                _stmt_stack[-1].append(value_126)
                value_127 = _Cell(True)
                _stmt_stack[-1].append(value_127)
                def value_128():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_8372636341b8.fn____npm_cache_packages_e149b34141797f1bdf_8f56464f21(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_128()
                    return _Function(unit_8372636341b8.fn____npm_cache_packages_e149b34141797f1bdf_8f56464f21, invoke, clone, state._function_code(unit_8372636341b8.fn____npm_cache_packages_e149b34141797f1bdf_8f56464f21), (state, ))
                value_129 = _roots.keep(value_128())
                value_130 = _Cell(value_129)
                _stmt_stack[-1].append(value_130)
                value_131 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_122, value_123, value_124, value_125, value_126, value_127, value_130)
                _stmt_stack[-1].append(value_131)
                value_132 = _Cell(value_131)
                _stmt_stack[-1].append(value_132)
                value_133 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_133)
                value_134 = _Cell(value_133)
                _stmt_stack[-1].append(value_134)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_135 = local_t2p_l1811_fc8bc43709_10
                        value_136 = _Cell(value_135)
                        _stmt_stack[-1].append(value_136)
                        value_137 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_136)
                        _stmt_stack[-1].append(value_137)
                        value_138 = _Cell(value_137)
                        _stmt_stack[-1].append(value_138)
                        value_139 = _Cell("defaultValue")
                        _stmt_stack[-1].append(value_139)
                        value_140 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_138, value_139)
                        _stmt_stack[-1].append(value_140)
                        value_141 = _Cell(value_140)
                        _stmt_stack[-1].append(value_141)
                        value_142 = local_t2p_l1807_3763327257_3.get()
                        _stmt_stack[-1].append(value_142)
                        value_143 = _Cell(value_142)
                        _stmt_stack[-1].append(value_143)
                        value_144 = local_t2p_l1808_8d3b704df6_4.get()
                        _stmt_stack[-1].append(value_144)
                        value_145 = _Cell(value_144)
                        _stmt_stack[-1].append(value_145)
                        value_146 = local_t2p_l1809_c7c1522d57_5.get()
                        _stmt_stack[-1].append(value_146)
                        value_147 = _Cell(value_146)
                        _stmt_stack[-1].append(value_147)
                        value_148 = local_t2p_l1810_149d83d473_6.get()
                        _stmt_stack[-1].append(value_148)
                        value_149 = _Cell(value_148)
                        _stmt_stack[-1].append(value_149)
                        value_150 = _roots.keep(_Vector([value_141, value_143, value_145, value_147, value_149], 5))
                        local_t2p_l1822_f71eb15f2a_150 = _roots.bind(_Cell(value_150))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_152 = _roots.keep(local_t2p_l1822_f71eb15f2a_150)
                    value_153 = value_152
                value_154 = _Cell(value_153)
                _stmt_stack[-1].append(value_154)
                value_155 = _Cell("serializeDefaultValue")
                _stmt_stack[-1].append(value_155)
                value_156 = _Cell(True)
                _stmt_stack[-1].append(value_156)
                value_157 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_132, value_134, value_154, value_155, value_156)
                _stmt_stack[-1].append(value_157)
                value_158 = _Cell(value_157)
                _stmt_stack[-1].append(value_158)
                value_159 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_121, value_158)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_160 = local_t2p_l1813_869e7240c7_18
                value_161 = _Cell(value_160)
                _stmt_stack[-1].append(value_161)
                value_162 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_161)
                _stmt_stack[-1].append(value_162)
                value_163 = _Cell(value_162)
                _stmt_stack[-1].append(value_163)
                value_164 = state.global____npm_cache_packages_e149b34141797f1bdf_a07d1cc710.get()
                _stmt_stack[-1].append(value_164)
                value_165 = _Cell(value_164)
                _stmt_stack[-1].append(value_165)
                value_166 = _Cell("UNREPRESENTABLE_DEFAULT")
                _stmt_stack[-1].append(value_166)
                value_167 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_165, value_166)
                _stmt_stack[-1].append(value_167)
                value_168 = _Cell(value_167)
                _stmt_stack[-1].append(value_168)
                value_169 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_163, value_168)
                value_170 = not (value_169)
                value_171 = value_170
                value_172 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_171,))
                _stmt_stack[-1].append(value_172)
                value_173 = _Cell(value_172)
                _stmt_stack[-1].append(value_173)
                value_174 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_173)
                if value_174:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_175 = local_t2p_l1809_c7c1522d57_5.get()
                                local_t2p_l1823_5641d3b67c_175 = value_175
                                _roots.scopes[-1].append(local_t2p_l1823_5641d3b67c_175)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            try:
                                value_177 = "default"
                                value_178 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_177,))
                                local_t2p_l1824_952d32cf88_178 = value_178
                                _roots.scopes[-1].append(local_t2p_l1824_952d32cf88_178)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_180 = local_t2p_l1813_869e7240c7_18
                                    value_181 = _Cell(value_180)
                                    _stmt_stack[-1].append(value_181)
                                    value_182 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_181)
                                    _stmt_stack[-1].append(value_182)
                                    local_t2p_l1825_e924b29b3d_182 = value_182
                                    _roots.scopes[-1].append(local_t2p_l1825_e924b29b3d_182)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_184 = local_t2p_l1823_5641d3b67c_175
                                    value_185 = _Cell(value_184)
                                    _stmt_stack[-1].append(value_185)
                                    value_186 = local_t2p_l1824_952d32cf88_178
                                    value_187 = _Cell(value_186)
                                    _stmt_stack[-1].append(value_187)
                                    value_188 = local_t2p_l1825_e924b29b3d_182
                                    value_189 = _Cell(value_188)
                                    _stmt_stack[-1].append(value_189)
                                    value_190 = _Cell(True)
                                    _stmt_stack[-1].append(value_190)
                                    value_191 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_185, value_187, value_189, value_190)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_192 = local_t2p_l1825_e924b29b3d_182
                                value_193 = value_192
                            value_194 = _roots.keep(value_193)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_195 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_195)
                return value_195
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_aa23a79562 = False
def fn____npm_cache_packages_e149b34141797f1bdf_aa23a79562(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_aa23a79562"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_aa23a79562, unit_0ff292b212bb
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_aa23a79562:
        from pcc_npm_zod.units.v4.core import json_schema_processors_4f9652e92f as unit_0ff292b212bb
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_aa23a79562 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_55ef5b3669.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn____npm_cache_packages_e149b34141797f1bdf_5f5c375398 = False
def fn____npm_cache_packages_e149b34141797f1bdf_5f5c375398(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_5f5c375398"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_5f5c375398, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_5f5c375398:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_5f5c375398 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("voidProcessor")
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_a6f0f2777a = False
def fn____npm_cache_packages_e149b34141797f1bdf_a6f0f2777a(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_a6f0f2777a"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_a6f0f2777a, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_a6f0f2777a:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_a6f0f2777a = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("allProcessors")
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
