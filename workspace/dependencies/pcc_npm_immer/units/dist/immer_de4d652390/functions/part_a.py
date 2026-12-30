# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_immer._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_immer import _values as _storage
_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_a4d87e9e5f = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_a4d87e9e5f(state, local_t2p_l317_421895d534_0, local_t2p_l318_9016ab678c_1, local_t2p_l319_55f9447d0a_2, local_t2p_l320_011cf9de93_3):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_a4d87e9e5f"
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_a4d87e9e5f, unit_232313f05355, unit_36bf0d881db7, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_92e2750ee2ae, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_a4d87e9e5f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_5 as unit_36bf0d881db7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_b as unit_92e2750ee2ae
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_a4d87e9e5f = True
    with state._heap.frame(state, (local_t2p_l317_421895d534_0, local_t2p_l318_9016ab678c_1, local_t2p_l319_55f9447d0a_2, local_t2p_l320_011cf9de93_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = _Cell("___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:7619")
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("leaveScope")
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(1.0)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell("")
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(True)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(True)
                _stmt_stack[-1].append(value_10)
                def value_11():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_92e2750ee2ae.fn____npm_cache_packages_77ff974cddf37ce0f2_280def20b7(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_11()
                    return _Function(unit_92e2750ee2ae.fn____npm_cache_packages_77ff974cddf37ce0f2_280def20b7, invoke, clone, state._function_code(unit_92e2750ee2ae.fn____npm_cache_packages_77ff974cddf37ce0f2_280def20b7), (state, ))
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
                        value_18 = local_t2p_l320_011cf9de93_3.get()
                        value_19 = _Cell(value_18)
                        value_20 = _Vector([value_19], 1)
                        local_t2p_l321_fbd27d887b_20 = _roots.bind(_Cell(value_20))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_22 = _roots.keep(local_t2p_l321_fbd27d887b_20)
                    value_23 = value_22
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell("leaveScope")
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(True)
                _stmt_stack[-1].append(value_26)
                value_27 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_15, value_17, value_24, value_25, value_26)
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
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_28 = local_t2p_l320_011cf9de93_3.get()
                        _stmt_stack[-1].append(value_28)
                        value_29 = _Cell(value_28)
                        _stmt_stack[-1].append(value_29)
                        value_30 = _Cell("drafts_")
                        _stmt_stack[-1].append(value_30)
                        value_31 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_29, value_30)
                        _stmt_stack[-1].append(value_31)
                        local_t2p_l322_de35ee4485_31 = value_31
                        _roots.scopes[-1].append(local_t2p_l322_de35ee4485_31)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_33 = local_t2p_l322_de35ee4485_31
                        value_34 = _Cell(value_33)
                        _stmt_stack[-1].append(value_34)
                        value_35 = "forEach"
                        value_36 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_35,))
                        _stmt_stack[-1].append(value_36)
                        value_37 = _Cell(value_36)
                        _stmt_stack[-1].append(value_37)
                        value_38 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_34, value_37)
                        _stmt_stack[-1].append(value_38)
                        local_t2p_l323_ed570822ba_38 = value_38
                        _roots.scopes[-1].append(local_t2p_l323_ed570822ba_38)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_40 = local_t2p_l322_de35ee4485_31
                        value_41 = _Cell(value_40)
                        _stmt_stack[-1].append(value_41)
                        value_42 = local_t2p_l323_ed570822ba_38
                        value_43 = _Cell(value_42)
                        _stmt_stack[-1].append(value_43)
                        value_44 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_41, value_43)
                        _stmt_stack[-1].append(value_44)
                        local_t2p_l324_b4cf9a5979_44 = value_44
                        _roots.scopes[-1].append(local_t2p_l324_b4cf9a5979_44)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_46 = local_t2p_l324_b4cf9a5979_44
                    value_47 = _Cell(value_46)
                    _stmt_stack[-1].append(value_47)
                    value_48 = local_t2p_l322_de35ee4485_31
                    value_49 = _Cell(value_48)
                    _stmt_stack[-1].append(value_49)
                    value_50 = local_t2p_l323_ed570822ba_38
                    value_51 = _Cell(value_50)
                    _stmt_stack[-1].append(value_51)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_52 = _Cell("___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:7811")
                            _stmt_stack[-1].append(value_52)
                            value_53 = _Cell("revokeDraft")
                            _stmt_stack[-1].append(value_53)
                            value_54 = _Cell(1.0)
                            _stmt_stack[-1].append(value_54)
                            value_55 = _Cell("")
                            _stmt_stack[-1].append(value_55)
                            value_56 = _Cell(True)
                            _stmt_stack[-1].append(value_56)
                            value_57 = _Cell(True)
                            _stmt_stack[-1].append(value_57)
                            def value_58():
                                def invoke(argument0, argument1, argument2, argument3):
                                    return unit_36bf0d881db7.fn____npm_cache_packages_77ff974cddf37ce0f2_60791b4d32(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                def clone():
                                    return value_58()
                                return _Function(unit_36bf0d881db7.fn____npm_cache_packages_77ff974cddf37ce0f2_60791b4d32, invoke, clone, state._function_code(unit_36bf0d881db7.fn____npm_cache_packages_77ff974cddf37ce0f2_60791b4d32), (state, ))
                            value_59 = _roots.keep(value_58())
                            value_60 = _Cell(value_59)
                            _stmt_stack[-1].append(value_60)
                            value_61 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_52, value_53, value_54, value_55, value_56, value_57, value_60)
                            _stmt_stack[-1].append(value_61)
                            value_62 = _Cell(value_61)
                            _stmt_stack[-1].append(value_62)
                            value_63 = _roots.keep(_Vector([value_62], 1))
                            local_t2p_l325_70cef00322_63 = _roots.bind(_Cell(value_63))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_65 = _roots.keep(local_t2p_l325_70cef00322_63)
                        value_66 = value_65
                    value_67 = _Cell(value_66)
                    _stmt_stack[-1].append(value_67)
                    value_68 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_47, value_49, value_51, value_67)
                    _stmt_stack[-1].append(value_68)
                    value_69 = value_68
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_70 = local_t2p_l320_011cf9de93_3.get()
                        local_t2p_l326_c078a6d1d4_70 = value_70
                        _roots.scopes[-1].append(local_t2p_l326_c078a6d1d4_70)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_72 = "drafts_"
                        value_73 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_72,))
                        local_t2p_l327_e6eb69a503_73 = value_73
                        _roots.scopes[-1].append(local_t2p_l327_e6eb69a503_73)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        try:
                            value_75 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                            local_t2p_l328_670452ffce_75 = value_75
                            _roots.scopes[-1].append(local_t2p_l328_670452ffce_75)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_77 = local_t2p_l326_c078a6d1d4_70
                            value_78 = _Cell(value_77)
                            _stmt_stack[-1].append(value_78)
                            value_79 = local_t2p_l327_e6eb69a503_73
                            value_80 = _Cell(value_79)
                            _stmt_stack[-1].append(value_80)
                            value_81 = local_t2p_l328_670452ffce_75
                            value_82 = _Cell(value_81)
                            _stmt_stack[-1].append(value_82)
                            value_83 = _Cell(True)
                            _stmt_stack[-1].append(value_83)
                            value_84 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_78, value_80, value_82, value_83)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_85 = local_t2p_l328_670452ffce_75
                        value_86 = value_85
                    value_87 = _roots.keep(value_86)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_2ad13b4e30 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_2ad13b4e30(state, local_t2p_l755_ee96717f92_0, local_t2p_l756_af3588b420_1, local_t2p_l757_7ae637eae5_2, local_t2p_l758_dbb6fcd482_3):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_2ad13b4e30"
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_2ad13b4e30, unit_36bf0d881db7, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_2ad13b4e30:
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_5 as unit_36bf0d881db7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_2ad13b4e30 = True
    with state._heap.frame(state, (local_t2p_l755_ee96717f92_0, local_t2p_l756_af3588b420_1, local_t2p_l757_7ae637eae5_2, local_t2p_l758_dbb6fcd482_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l758_dbb6fcd482_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l755_ee96717f92_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l756_af3588b420_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l757_7ae637eae5_2.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l758_dbb6fcd482_3.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(0.0)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_14, value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_36bf0d881db7.fn____npm_cache_packages_77ff974cddf37ce0f2_ef6e62f514(state, value_6, value_8, value_10, value_12, value_17)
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

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_1e61680eef = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_1e61680eef(state, local_t2p_l836_70b0063153_0, local_t2p_l837_b176fe1916_1, local_t2p_l838_d87e7a1018_2, local_t2p_l839_a396722b54_3):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_1e61680eef"
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_1e61680eef, unit_2bc0b27e3f94, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_1e61680eef:
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_f as unit_2bc0b27e3f94
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_1e61680eef = True
    with state._heap.frame(state, (local_t2p_l836_70b0063153_0, local_t2p_l837_b176fe1916_1, local_t2p_l838_d87e7a1018_2, local_t2p_l839_a396722b54_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l837_b176fe1916_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l839_a396722b54_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l836_70b0063153_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l839_a396722b54_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l839_a396722b54_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_2bc0b27e3f94.fn____npm_cache_packages_77ff974cddf37ce0f2_b5b34980fe(state, value_6, value_8, value_10, value_15, value_20)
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

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_8fa96277dd = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_8fa96277dd(state, local_t2p_l1269_3d3f5a42c0_0, local_t2p_l1270_8ea8a6f395_1, local_t2p_l1271_b9456dd8da_2):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_8fa96277dd"
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_8fa96277dd, unit_7b3fe7ddb961, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_8fa96277dd:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_8fa96277dd = True
    with state._heap.frame(state, (local_t2p_l1269_3d3f5a42c0_0, local_t2p_l1270_8ea8a6f395_1, local_t2p_l1271_b9456dd8da_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_4 = local_t2p_l1270_8ea8a6f395_1.get()
                        local_t2p_l1272_9f2f24446b_4 = value_4
                        _roots.scopes[-1].append(local_t2p_l1272_9f2f24446b_4)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_6 = "useStrictShallowCopy_"
                        value_7 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_6,))
                        local_t2p_l1273_f9a4ae6046_7 = value_7
                        _roots.scopes[-1].append(local_t2p_l1273_f9a4ae6046_7)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        try:
                            value_9 = local_t2p_l1271_b9456dd8da_2.get()
                            local_t2p_l1274_8901729a71_9 = value_9
                            _roots.scopes[-1].append(local_t2p_l1274_8901729a71_9)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_11 = local_t2p_l1272_9f2f24446b_4
                            value_12 = _Cell(value_11)
                            _stmt_stack[-1].append(value_12)
                            value_13 = local_t2p_l1273_f9a4ae6046_7
                            value_14 = _Cell(value_13)
                            _stmt_stack[-1].append(value_14)
                            value_15 = local_t2p_l1274_8901729a71_9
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
                        value_19 = local_t2p_l1274_8901729a71_9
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

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_6143f5984a = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_6143f5984a(state, local_t2p_l1289_4acf7b4858_0, local_t2p_l1290_1f4f246d68_1, local_t2p_l1291_6c83bfb5c3_2):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_6143f5984a"
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_6143f5984a, unit_609a8d483fcd
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_6143f5984a:
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_c as unit_609a8d483fcd
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_6143f5984a = True
    with state._heap.frame(state, (local_t2p_l1289_4acf7b4858_0, local_t2p_l1290_1f4f246d68_1, local_t2p_l1291_6c83bfb5c3_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l1289_4acf7b4858_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l1290_1f4f246d68_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_609a8d483fcd.fn____npm_cache_packages_77ff974cddf37ce0f2_0c3530cae9(state, value_5, value_7)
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

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_085b8adef1 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_085b8adef1(state, local_t2p_l1379_4a04cc4616_0, local_t2p_l1380_0cf11bbdad_1, local_t2p_l1381_01a430b33d_2, local_t2p_l1382_39d7107cdb_3, local_t2p_l1383_af411e62a2_4, local_t2p_l1384_fdd4fd397e_5, local_t2p_l1385_7ba36f6e3a_6, local_t2p_l1386_3afbee3b07_7):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_085b8adef1"
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_085b8adef1, unit_014911dcc996, unit_232313f05355, unit_4d89f1d7a209, unit_609a8d483fcd, unit_73e301235121, unit_76991e6ba1af, unit_8bbb157562b1, unit_92e2750ee2ae, unit_96befe66df6e, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_c3722fe670d9, unit_c5fed1039dd5, unit_d3902b21be09, unit_d79bc5f7d0bd, unit_e3b8b841a18a, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_085b8adef1:
        from pcc_npm_immer.units.dist import immer_de4d652390 as unit_014911dcc996
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_c as unit_609a8d483fcd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_4 as unit_76991e6ba1af
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_b as unit_92e2750ee2ae
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_9 as unit_96befe66df6e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_7 as unit_c3722fe670d9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_0 as unit_d3902b21be09
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_8 as unit_e3b8b841a18a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_085b8adef1 = True
    with state._heap.frame(state, (local_t2p_l1379_4a04cc4616_0, local_t2p_l1380_0cf11bbdad_1, local_t2p_l1381_01a430b33d_2, local_t2p_l1382_39d7107cdb_3, local_t2p_l1383_af411e62a2_4, local_t2p_l1384_fdd4fd397e_5, local_t2p_l1385_7ba36f6e3a_6, local_t2p_l1386_3afbee3b07_7,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_9 = _Cell("result")
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(True)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                local_t2p_l1387_105cce1737_11 = _roots.bind(_Cell(value_11))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_13 = local_t2p_l1384_fdd4fd397e_5.get()
                        _stmt_stack[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsTypeof_132606____0bac68399c(state, value_14)
                        value_16 = value_15
                        value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_16,))
                        _stmt_stack[-1].append(value_17)
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = "function"
                        value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_19,))
                        _stmt_stack[-1].append(value_20)
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_18, value_21)
                        value_23 = value_22
                        value_24 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_23,))
                        _stmt_stack[-1].append(value_24)
                        local_t2p_l1388_4c3a0f93fa_24 = value_24
                        _roots.scopes[-1].append(local_t2p_l1388_4c3a0f93fa_24)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_26 = local_t2p_l1388_4c3a0f93fa_24
                    value_27 = _Cell(value_26)
                    _stmt_stack[-1].append(value_27)
                    value_28 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_27)
                    if value_28:
                        value_30 = local_t2p_l1385_7ba36f6e3a_6.get()
                        _stmt_stack[-1].append(value_30)
                        value_31 = _Cell(value_30)
                        _stmt_stack[-1].append(value_31)
                        value_32 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsTypeof_132606____0bac68399c(state, value_31)
                        value_33 = value_32
                        value_34 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_33,))
                        _stmt_stack[-1].append(value_34)
                        value_35 = _Cell(value_34)
                        _stmt_stack[-1].append(value_35)
                        value_36 = "function"
                        value_37 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_36,))
                        _stmt_stack[-1].append(value_37)
                        value_38 = _Cell(value_37)
                        _stmt_stack[-1].append(value_38)
                        value_39 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_35, value_38)
                        value_40 = not (value_39)
                        value_41 = value_40
                        value_42 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_41,))
                        _stmt_stack[-1].append(value_42)
                        value_29 = value_42
                    else:
                        value_43 = local_t2p_l1388_4c3a0f93fa_24
                        value_29 = value_43
                    value_44 = _roots.keep(value_29)
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_45)
                if value_46:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_47 = _Cell("defaultBase")
                            _stmt_stack[-1].append(value_47)
                            value_48 = _Cell(False)
                            _stmt_stack[-1].append(value_48)
                            value_49 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_47, value_48)
                            _stmt_stack[-1].append(value_49)
                            local_t2p_l1389_9c7da1fcaa_49 = value_49
                            _roots.scopes[-1].append(local_t2p_l1389_9c7da1fcaa_49)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_51 = _Cell("self")
                            _stmt_stack[-1].append(value_51)
                            value_52 = _Cell(False)
                            _stmt_stack[-1].append(value_52)
                            value_53 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_51, value_52)
                            _stmt_stack[-1].append(value_53)
                            local_t2p_l1390_68d6b882e2_53 = value_53
                            _roots.scopes[-1].append(local_t2p_l1390_68d6b882e2_53)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_55 = local_t2p_l1389_9c7da1fcaa_49
                            value_56 = _Cell(value_55)
                            _stmt_stack[-1].append(value_56)
                            value_57 = local_t2p_l1385_7ba36f6e3a_6.get()
                            _stmt_stack[-1].append(value_57)
                            value_58 = _Cell(value_57)
                            _stmt_stack[-1].append(value_58)
                            value_59 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_56, value_58)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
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
                                    try:
                                        value_60 = local_t2p_l1384_fdd4fd397e_5.get()
                                        local_t2p_l1391_81777cf70c_60 = value_60
                                        _roots.scopes[-1].append(local_t2p_l1391_81777cf70c_60)
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    try:
                                        value_62 = local_t2p_l1391_81777cf70c_60
                                        local_t2p_l1385_7ba36f6e3a_6.value = value_62
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_63 = local_t2p_l1391_81777cf70c_60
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
                            value_66 = local_t2p_l1390_68d6b882e2_53
                            value_67 = _Cell(value_66)
                            _stmt_stack[-1].append(value_67)
                            value_68 = local_t2p_l1380_0cf11bbdad_1.get()
                            _stmt_stack[-1].append(value_68)
                            value_69 = _Cell(value_68)
                            _stmt_stack[-1].append(value_69)
                            value_70 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_67, value_69)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_71 = _Cell("curriedProduce")
                            _stmt_stack[-1].append(value_71)
                            value_72 = _Cell(0.0)
                            _stmt_stack[-1].append(value_72)
                            value_73 = _Cell("")
                            _stmt_stack[-1].append(value_73)
                            value_74 = _Cell(True)
                            _stmt_stack[-1].append(value_74)
                            value_75 = _Cell(True)
                            _stmt_stack[-1].append(value_75)
                            value_76 = local_t2p_l1379_4a04cc4616_0.get()
                            _stmt_stack[-1].append(value_76)
                            value_77 = _Cell(value_76)
                            _stmt_stack[-1].append(value_77)
                            value_78 = _roots.keep(local_t2p_l1385_7ba36f6e3a_6)
                            value_79 = _Cell(value_78)
                            _stmt_stack[-1].append(value_79)
                            value_80 = local_t2p_l1389_9c7da1fcaa_49
                            value_81 = _Cell(value_80)
                            _stmt_stack[-1].append(value_81)
                            value_82 = local_t2p_l1390_68d6b882e2_53
                            value_83 = _Cell(value_82)
                            _stmt_stack[-1].append(value_83)
                            def value_84(capture0, capture1, capture2, capture3):
                                def invoke(argument4, argument5, argument6, argument7):
                                    return unit_609a8d483fcd.fn____npm_cache_packages_77ff974cddf37ce0f2_5843fd6b89(state, capture0, capture1, capture2, capture3, _Cell(argument4), _Cell(argument5), _Cell(argument6), _Cell(argument7))
                                def clone():
                                    value_85 = capture0.get()
                                    value_86 = _Cell(value_85)
                                    value_87 = capture1.get()
                                    value_88 = _Cell(value_87)
                                    value_89 = capture2.get()
                                    value_90 = _Cell(value_89)
                                    value_91 = capture3.get()
                                    value_92 = _Cell(value_91)
                                    return value_84(value_86, value_88, value_90, value_92)
                                return _Function(unit_609a8d483fcd.fn____npm_cache_packages_77ff974cddf37ce0f2_5843fd6b89, invoke, clone, state._function_code(unit_609a8d483fcd.fn____npm_cache_packages_77ff974cddf37ce0f2_5843fd6b89), (state, capture0, capture1, capture2, capture3,))
                            value_93 = _roots.keep(value_84(value_77, value_79, value_81, value_83))
                            value_94 = _Cell(value_93)
                            _stmt_stack[-1].append(value_94)
                            value_95 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_71, value_72, value_73, value_74, value_75, value_94)
                            _stmt_stack[-1].append(value_95)
                            raise _Return(value_95)
                        except (_Return, _Thrown) as _stmt_error:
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
                value_96 = local_t2p_l1385_7ba36f6e3a_6.get()
                _stmt_stack[-1].append(value_96)
                value_97 = _Cell(value_96)
                _stmt_stack[-1].append(value_97)
                value_98 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsTypeof_132606____0bac68399c(state, value_97)
                value_99 = value_98
                value_100 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_99,))
                _stmt_stack[-1].append(value_100)
                value_101 = _Cell(value_100)
                _stmt_stack[-1].append(value_101)
                value_102 = "function"
                value_103 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_102,))
                _stmt_stack[-1].append(value_103)
                value_104 = _Cell(value_103)
                _stmt_stack[-1].append(value_104)
                value_105 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_101, value_104)
                value_106 = not (value_105)
                value_107 = value_106
                value_108 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_107,))
                _stmt_stack[-1].append(value_108)
                value_109 = _Cell(value_108)
                _stmt_stack[-1].append(value_109)
                value_110 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_109)
                if value_110:
                    _stmt_stack.append([])
                    try:
                        value_111 = _Cell("___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:1900")
                        _stmt_stack[-1].append(value_111)
                        value_112 = _Cell("die")
                        _stmt_stack[-1].append(value_112)
                        value_113 = _Cell(1.0)
                        _stmt_stack[-1].append(value_113)
                        value_114 = _Cell("")
                        _stmt_stack[-1].append(value_114)
                        value_115 = _Cell(True)
                        _stmt_stack[-1].append(value_115)
                        value_116 = _Cell(True)
                        _stmt_stack[-1].append(value_116)
                        def value_117():
                            def invoke(argument0, argument1, argument2, argument3):
                                return unit_c3722fe670d9.fn____npm_cache_packages_77ff974cddf37ce0f2_59eb871365(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                            def clone():
                                return value_117()
                            return _Function(unit_c3722fe670d9.fn____npm_cache_packages_77ff974cddf37ce0f2_59eb871365, invoke, clone, state._function_code(unit_c3722fe670d9.fn____npm_cache_packages_77ff974cddf37ce0f2_59eb871365), (state, ))
                        value_118 = _roots.keep(value_117())
                        value_119 = _Cell(value_118)
                        _stmt_stack[-1].append(value_119)
                        value_120 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_111, value_112, value_113, value_114, value_115, value_116, value_119)
                        _stmt_stack[-1].append(value_120)
                        value_121 = _Cell(value_120)
                        _stmt_stack[-1].append(value_121)
                        value_122 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_122)
                        value_123 = _Cell(value_122)
                        _stmt_stack[-1].append(value_123)
                        with _roots.heap.scope_context:
                            try:
                                value_124 = 6.0
                                value_125 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_124,))
                                value_126 = _Cell(value_125)
                                value_127 = _Vector([value_126], 1)
                                local_t2p_l1392_2607ed0ebc_127 = _roots.bind(_Cell(value_127))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_129 = _roots.keep(local_t2p_l1392_2607ed0ebc_127)
                            value_130 = value_129
                        value_131 = _Cell(value_130)
                        _stmt_stack[-1].append(value_131)
                        value_132 = _Cell("die")
                        _stmt_stack[-1].append(value_132)
                        value_133 = _Cell(True)
                        _stmt_stack[-1].append(value_133)
                        value_134 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_121, value_123, value_131, value_132, value_133)
                        _stmt_stack[-1].append(value_134)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_135 = local_t2p_l1386_3afbee3b07_7.get()
                        _stmt_stack[-1].append(value_135)
                        value_136 = _Cell(value_135)
                        _stmt_stack[-1].append(value_136)
                        with _roots.heap.scope_context:
                            try:
                                value_137 = 0.0
                                value_138 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_137,))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_139 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                            _stmt_stack[-1].append(value_139)
                            value_140 = value_139
                        value_141 = _Cell(value_140)
                        _stmt_stack[-1].append(value_141)
                        value_142 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_136, value_141)
                        value_143 = not (value_142)
                        value_144 = value_143
                        value_145 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_144,))
                        _stmt_stack[-1].append(value_145)
                        local_t2p_l1393_f40d76a80a_145 = value_145
                        _roots.scopes[-1].append(local_t2p_l1393_f40d76a80a_145)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_147 = local_t2p_l1393_f40d76a80a_145
                    value_148 = _Cell(value_147)
                    _stmt_stack[-1].append(value_148)
                    value_149 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_148)
                    if value_149:
                        value_151 = local_t2p_l1386_3afbee3b07_7.get()
                        _stmt_stack[-1].append(value_151)
                        value_152 = _Cell(value_151)
                        _stmt_stack[-1].append(value_152)
                        value_153 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsTypeof_132606____0bac68399c(state, value_152)
                        value_154 = value_153
                        value_155 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_154,))
                        _stmt_stack[-1].append(value_155)
                        value_156 = _Cell(value_155)
                        _stmt_stack[-1].append(value_156)
                        value_157 = "function"
                        value_158 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_157,))
                        _stmt_stack[-1].append(value_158)
                        value_159 = _Cell(value_158)
                        _stmt_stack[-1].append(value_159)
                        value_160 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_156, value_159)
                        value_161 = not (value_160)
                        value_162 = value_161
                        value_163 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_162,))
                        _stmt_stack[-1].append(value_163)
                        value_150 = value_163
                    else:
                        value_164 = local_t2p_l1393_f40d76a80a_145
                        value_150 = value_164
                    value_165 = _roots.keep(value_150)
                value_166 = _Cell(value_165)
                _stmt_stack[-1].append(value_166)
                value_167 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_166)
                if value_167:
                    _stmt_stack.append([])
                    try:
                        value_168 = _Cell("___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:1900")
                        _stmt_stack[-1].append(value_168)
                        value_169 = _Cell("die")
                        _stmt_stack[-1].append(value_169)
                        value_170 = _Cell(1.0)
                        _stmt_stack[-1].append(value_170)
                        value_171 = _Cell("")
                        _stmt_stack[-1].append(value_171)
                        value_172 = _Cell(True)
                        _stmt_stack[-1].append(value_172)
                        value_173 = _Cell(True)
                        _stmt_stack[-1].append(value_173)
                        def value_174():
                            def invoke(argument0, argument1, argument2, argument3):
                                return unit_c3722fe670d9.fn____npm_cache_packages_77ff974cddf37ce0f2_59eb871365(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                            def clone():
                                return value_174()
                            return _Function(unit_c3722fe670d9.fn____npm_cache_packages_77ff974cddf37ce0f2_59eb871365, invoke, clone, state._function_code(unit_c3722fe670d9.fn____npm_cache_packages_77ff974cddf37ce0f2_59eb871365), (state, ))
                        value_175 = _roots.keep(value_174())
                        value_176 = _Cell(value_175)
                        _stmt_stack[-1].append(value_176)
                        value_177 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_168, value_169, value_170, value_171, value_172, value_173, value_176)
                        _stmt_stack[-1].append(value_177)
                        value_178 = _Cell(value_177)
                        _stmt_stack[-1].append(value_178)
                        value_179 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_179)
                        value_180 = _Cell(value_179)
                        _stmt_stack[-1].append(value_180)
                        with _roots.heap.scope_context:
                            try:
                                value_181 = 7.0
                                value_182 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_181,))
                                value_183 = _Cell(value_182)
                                value_184 = _Vector([value_183], 1)
                                local_t2p_l1394_5457be2611_184 = _roots.bind(_Cell(value_184))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_186 = _roots.keep(local_t2p_l1394_5457be2611_184)
                            value_187 = value_186
                        value_188 = _Cell(value_187)
                        _stmt_stack[-1].append(value_188)
                        value_189 = _Cell("die")
                        _stmt_stack[-1].append(value_189)
                        value_190 = _Cell(True)
                        _stmt_stack[-1].append(value_190)
                        value_191 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_178, value_180, value_188, value_189, value_190)
                        _stmt_stack[-1].append(value_191)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_192 = local_t2p_l1387_105cce1737_11.get()
                _stmt_stack[-1].append(value_192)
                value_193 = _Cell(value_192)
                _stmt_stack[-1].append(value_193)
                value_194 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_194)
                value_195 = _Cell(value_194)
                _stmt_stack[-1].append(value_195)
                value_196 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_193, value_195)
            except (_Return, _Thrown) as _stmt_error:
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
                value_197 = _Cell("___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:2362")
                _stmt_stack[-1].append(value_197)
                value_198 = _Cell("isDraftable")
                _stmt_stack[-1].append(value_198)
                value_199 = _Cell(1.0)
                _stmt_stack[-1].append(value_199)
                value_200 = _Cell("")
                _stmt_stack[-1].append(value_200)
                value_201 = _Cell(True)
                _stmt_stack[-1].append(value_201)
                value_202 = _Cell(True)
                _stmt_stack[-1].append(value_202)
                def value_203():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_76991e6ba1af.fn____npm_cache_packages_77ff974cddf37ce0f2_2067e6d6cd(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_203()
                    return _Function(unit_76991e6ba1af.fn____npm_cache_packages_77ff974cddf37ce0f2_2067e6d6cd, invoke, clone, state._function_code(unit_76991e6ba1af.fn____npm_cache_packages_77ff974cddf37ce0f2_2067e6d6cd), (state, ))
                value_204 = _roots.keep(value_203())
                value_205 = _Cell(value_204)
                _stmt_stack[-1].append(value_205)
                value_206 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_197, value_198, value_199, value_200, value_201, value_202, value_205)
                _stmt_stack[-1].append(value_206)
                value_207 = _Cell(value_206)
                _stmt_stack[-1].append(value_207)
                value_208 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_208)
                value_209 = _Cell(value_208)
                _stmt_stack[-1].append(value_209)
                with _roots.heap.scope_context:
                    try:
                        value_210 = local_t2p_l1384_fdd4fd397e_5.get()
                        value_211 = _Cell(value_210)
                        value_212 = _Vector([value_211], 1)
                        local_t2p_l1395_1bd7a035ca_212 = _roots.bind(_Cell(value_212))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_214 = _roots.keep(local_t2p_l1395_1bd7a035ca_212)
                    value_215 = value_214
                value_216 = _Cell(value_215)
                _stmt_stack[-1].append(value_216)
                value_217 = _Cell("isDraftable")
                _stmt_stack[-1].append(value_217)
                value_218 = _Cell(True)
                _stmt_stack[-1].append(value_218)
                value_219 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_207, value_209, value_216, value_217, value_218)
                _stmt_stack[-1].append(value_219)
                value_220 = _Cell(value_219)
                _stmt_stack[-1].append(value_220)
                value_221 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_220)
                if value_221:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_222 = _Cell("scope")
                            _stmt_stack[-1].append(value_222)
                            value_223 = _Cell(False)
                            _stmt_stack[-1].append(value_223)
                            value_224 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_222, value_223)
                            _stmt_stack[-1].append(value_224)
                            local_t2p_l1396_0bf571c5f2_224 = _roots.bind(_Cell(value_224))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_226 = _Cell("proxy")
                            _stmt_stack[-1].append(value_226)
                            value_227 = _Cell(False)
                            _stmt_stack[-1].append(value_227)
                            value_228 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_226, value_227)
                            _stmt_stack[-1].append(value_228)
                            local_t2p_l1397_5bbd5d7212_228 = _roots.bind(_Cell(value_228))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_230 = _Cell("hasError")
                            _stmt_stack[-1].append(value_230)
                            value_231 = _Cell(True)
                            _stmt_stack[-1].append(value_231)
                            value_232 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_230, value_231)
                            _stmt_stack[-1].append(value_232)
                            local_t2p_l1398_3ea74f2555_232 = _roots.bind(_Cell(value_232))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_234 = local_t2p_l1396_0bf571c5f2_224.get()
                            _stmt_stack[-1].append(value_234)
                            value_235 = _Cell(value_234)
                            _stmt_stack[-1].append(value_235)
                            value_236 = _Cell("___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:7720")
                            _stmt_stack[-1].append(value_236)
                            value_237 = _Cell("enterScope")
                            _stmt_stack[-1].append(value_237)
                            value_238 = _Cell(1.0)
                            _stmt_stack[-1].append(value_238)
                            value_239 = _Cell("")
                            _stmt_stack[-1].append(value_239)
                            value_240 = _Cell(True)
                            _stmt_stack[-1].append(value_240)
                            value_241 = _Cell(True)
                            _stmt_stack[-1].append(value_241)
                            def value_242():
                                def invoke(argument0, argument1, argument2, argument3):
                                    return unit_d3902b21be09.fn____npm_cache_packages_77ff974cddf37ce0f2_284244ce7c(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                def clone():
                                    return value_242()
                                return _Function(unit_d3902b21be09.fn____npm_cache_packages_77ff974cddf37ce0f2_284244ce7c, invoke, clone, state._function_code(unit_d3902b21be09.fn____npm_cache_packages_77ff974cddf37ce0f2_284244ce7c), (state, ))
                            value_243 = _roots.keep(value_242())
                            value_244 = _Cell(value_243)
                            _stmt_stack[-1].append(value_244)
                            value_245 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_236, value_237, value_238, value_239, value_240, value_241, value_244)
                            _stmt_stack[-1].append(value_245)
                            value_246 = _Cell(value_245)
                            _stmt_stack[-1].append(value_246)
                            value_247 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                            _stmt_stack[-1].append(value_247)
                            value_248 = _Cell(value_247)
                            _stmt_stack[-1].append(value_248)
                            with _roots.heap.scope_context:
                                try:
                                    value_249 = local_t2p_l1380_0cf11bbdad_1.get()
                                    value_250 = _Cell(value_249)
                                    value_251 = _Vector([value_250], 1)
                                    local_t2p_l1399_366d1f1bdd_251 = _roots.bind(_Cell(value_251))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_253 = _roots.keep(local_t2p_l1399_366d1f1bdd_251)
                                value_254 = value_253
                            value_255 = _Cell(value_254)
                            _stmt_stack[-1].append(value_255)
                            value_256 = _Cell("enterScope")
                            _stmt_stack[-1].append(value_256)
                            value_257 = _Cell(True)
                            _stmt_stack[-1].append(value_257)
                            value_258 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_246, value_248, value_255, value_256, value_257)
                            _stmt_stack[-1].append(value_258)
                            value_259 = _Cell(value_258)
                            _stmt_stack[-1].append(value_259)
                            value_260 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_235, value_259)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_261 = local_t2p_l1397_5bbd5d7212_228.get()
                            _stmt_stack[-1].append(value_261)
                            value_262 = _Cell(value_261)
                            _stmt_stack[-1].append(value_262)
                            value_263 = _Cell("___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:22449")
                            _stmt_stack[-1].append(value_263)
                            value_264 = _Cell("createProxy")
                            _stmt_stack[-1].append(value_264)
                            value_265 = _Cell(2.0)
                            _stmt_stack[-1].append(value_265)
                            value_266 = _Cell("")
                            _stmt_stack[-1].append(value_266)
                            value_267 = _Cell(True)
                            _stmt_stack[-1].append(value_267)
                            value_268 = _Cell(True)
                            _stmt_stack[-1].append(value_268)
                            def value_269():
                                def invoke(argument0, argument1, argument2, argument3):
                                    return unit_96befe66df6e.fn____npm_cache_packages_77ff974cddf37ce0f2_d3a6255d57(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                def clone():
                                    return value_269()
                                return _Function(unit_96befe66df6e.fn____npm_cache_packages_77ff974cddf37ce0f2_d3a6255d57, invoke, clone, state._function_code(unit_96befe66df6e.fn____npm_cache_packages_77ff974cddf37ce0f2_d3a6255d57), (state, ))
                            value_270 = _roots.keep(value_269())
                            value_271 = _Cell(value_270)
                            _stmt_stack[-1].append(value_271)
                            value_272 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_263, value_264, value_265, value_266, value_267, value_268, value_271)
                            _stmt_stack[-1].append(value_272)
                            value_273 = _Cell(value_272)
                            _stmt_stack[-1].append(value_273)
                            value_274 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                            _stmt_stack[-1].append(value_274)
                            value_275 = _Cell(value_274)
                            _stmt_stack[-1].append(value_275)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_276 = local_t2p_l1384_fdd4fd397e_5.get()
                                    _stmt_stack[-1].append(value_276)
                                    value_277 = _Cell(value_276)
                                    _stmt_stack[-1].append(value_277)
                                    with _roots.heap.scope_context:
                                        try:
                                            value_278 = 0.0
                                            value_279 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_278,))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_280 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        _stmt_stack[-1].append(value_280)
                                        value_281 = value_280
                                    value_282 = _Cell(value_281)
                                    _stmt_stack[-1].append(value_282)
                                    value_283 = _roots.keep(_Vector([value_277, value_282], 2))
                                    local_t2p_l1400_13202c67ed_283 = _roots.bind(_Cell(value_283))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_285 = _roots.keep(local_t2p_l1400_13202c67ed_283)
                                value_286 = value_285
                            value_287 = _Cell(value_286)
                            _stmt_stack[-1].append(value_287)
                            value_288 = _Cell("createProxy")
                            _stmt_stack[-1].append(value_288)
                            value_289 = _Cell(True)
                            _stmt_stack[-1].append(value_289)
                            value_290 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_273, value_275, value_287, value_288, value_289)
                            _stmt_stack[-1].append(value_290)
                            value_291 = _Cell(value_290)
                            _stmt_stack[-1].append(value_291)
                            value_292 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_262, value_291)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_293 = local_t2p_l1398_3ea74f2555_232.get()
                            _stmt_stack[-1].append(value_293)
                            value_294 = _Cell(value_293)
                            _stmt_stack[-1].append(value_294)
                            value_295 = True
                            value_296 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_295,))
                            _stmt_stack[-1].append(value_296)
                            value_297 = _Cell(value_296)
                            _stmt_stack[-1].append(value_297)
                            value_298 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_294, value_297)
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_299 = None
                            try:
                                try:
                                    with _roots.heap.statement_context:
                                        def value_301():
                                            with _roots.heap.scope_context:
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_302 = local_t2p_l1385_7ba36f6e3a_6.get()
                                                        _stmt_stack[-1].append(value_302)
                                                        value_303 = _Cell(value_302)
                                                        _stmt_stack[-1].append(value_303)
                                                        value_304 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                        _stmt_stack[-1].append(value_304)
                                                        value_305 = _Cell(value_304)
                                                        _stmt_stack[-1].append(value_305)
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_306 = local_t2p_l1397_5bbd5d7212_228.get()
                                                                _stmt_stack[-1].append(value_306)
                                                                value_307 = _Cell(value_306)
                                                                _stmt_stack[-1].append(value_307)
                                                                value_308 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_307)
                                                                _stmt_stack[-1].append(value_308)
                                                                value_309 = _Cell(value_308)
                                                                _stmt_stack[-1].append(value_309)
                                                                value_310 = _roots.keep(_Vector([value_309], 1))
                                                                local_t2p_l1401_297f19986d_310 = _roots.bind(_Cell(value_310))
                                                            value_312 = _roots.keep(local_t2p_l1401_297f19986d_310)
                                                            value_313 = value_312
                                                        value_314 = _Cell(value_313)
                                                        _stmt_stack[-1].append(value_314)
                                                        value_315 = _Cell("recipe")
                                                        _stmt_stack[-1].append(value_315)
                                                        value_316 = _Cell(True)
                                                        _stmt_stack[-1].append(value_316)
                                                        value_317 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_303, value_305, value_314, value_315, value_316)
                                                        _stmt_stack[-1].append(value_317)
                                                        local_t2p_l1402_bacab908d2_317 = value_317
                                                        _roots.scopes[-1].append(local_t2p_l1402_bacab908d2_317)
                                                    with _roots.heap.statement_context:
                                                        value_319 = local_t2p_l1387_105cce1737_11.get()
                                                        _stmt_stack[-1].append(value_319)
                                                        value_320 = _Cell(value_319)
                                                        _stmt_stack[-1].append(value_320)
                                                        value_321 = local_t2p_l1402_bacab908d2_317
                                                        value_322 = _Cell(value_321)
                                                        _stmt_stack[-1].append(value_322)
                                                        value_323 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_320, value_322)
                                                    value_324 = local_t2p_l1402_bacab908d2_317
                                                    value_325 = value_324
                                                value_326 = _roots.keep(value_325)
                                            return value_326
                                        value_327 = _roots.keep(value_301())
                                    with _roots.heap.statement_context:
                                        def value_328():
                                            with _roots.heap.scope_context:
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_329 = False
                                                        value_330 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_329,))
                                                        local_t2p_l1403_a9d081a42f_330 = value_330
                                                        _roots.scopes[-1].append(local_t2p_l1403_a9d081a42f_330)
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    with _roots.heap.statement_context:
                                                        value_332 = local_t2p_l1398_3ea74f2555_232.get()
                                                        _stmt_stack[-1].append(value_332)
                                                        value_333 = _Cell(value_332)
                                                        _stmt_stack[-1].append(value_333)
                                                        value_334 = local_t2p_l1403_a9d081a42f_330
                                                        value_335 = _Cell(value_334)
                                                        _stmt_stack[-1].append(value_335)
                                                        value_336 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_333, value_335)
                                                    value_337 = local_t2p_l1403_a9d081a42f_330
                                                    value_338 = value_337
                                                value_339 = _roots.keep(value_338)
                                            return value_339
                                        value_340 = _roots.keep(value_328())
                                except _Thrown as value_300:
                                    raise
                            except BaseException as value_300:
                                value_299 = value_300
                            if not isinstance(value_299, (_Exit, _Abort)):
                                try:
                                    with _Unwinding(state, value_299):
                                        def value_341():
                                            with _roots.heap.statement_context:
                                                value_342 = local_t2p_l1398_3ea74f2555_232.get()
                                                _stmt_stack[-1].append(value_342)
                                                value_343 = _Cell(value_342)
                                                _stmt_stack[-1].append(value_343)
                                                value_344 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_343)
                                                _stmt_stack[-1].append(value_344)
                                                value_345 = _Cell(value_344)
                                                _stmt_stack[-1].append(value_345)
                                                value_346 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_345)
                                                if value_346:
                                                    with _roots.heap.statement_context:
                                                        value_347 = _Cell("___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:7504")
                                                        _stmt_stack[-1].append(value_347)
                                                        value_348 = _Cell("revokeScope")
                                                        _stmt_stack[-1].append(value_348)
                                                        value_349 = _Cell(1.0)
                                                        _stmt_stack[-1].append(value_349)
                                                        value_350 = _Cell("")
                                                        _stmt_stack[-1].append(value_350)
                                                        value_351 = _Cell(True)
                                                        _stmt_stack[-1].append(value_351)
                                                        value_352 = _Cell(True)
                                                        _stmt_stack[-1].append(value_352)
                                                        def value_353():
                                                            def invoke(argument0, argument1, argument2, argument3):
                                                                return unit_c3722fe670d9.fn____npm_cache_packages_77ff974cddf37ce0f2_f7f8252e42(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                                            def clone():
                                                                return value_353()
                                                            return _Function(unit_c3722fe670d9.fn____npm_cache_packages_77ff974cddf37ce0f2_f7f8252e42, invoke, clone, state._function_code(unit_c3722fe670d9.fn____npm_cache_packages_77ff974cddf37ce0f2_f7f8252e42), (state, ))
                                                        value_354 = _roots.keep(value_353())
                                                        value_355 = _Cell(value_354)
                                                        _stmt_stack[-1].append(value_355)
                                                        value_356 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_347, value_348, value_349, value_350, value_351, value_352, value_355)
                                                        _stmt_stack[-1].append(value_356)
                                                        value_357 = _Cell(value_356)
                                                        _stmt_stack[-1].append(value_357)
                                                        value_358 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                        _stmt_stack[-1].append(value_358)
                                                        value_359 = _Cell(value_358)
                                                        _stmt_stack[-1].append(value_359)
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_360 = local_t2p_l1396_0bf571c5f2_224.get()
                                                                _stmt_stack[-1].append(value_360)
                                                                value_361 = _Cell(value_360)
                                                                _stmt_stack[-1].append(value_361)
                                                                value_362 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_361)
                                                                _stmt_stack[-1].append(value_362)
                                                                value_363 = _Cell(value_362)
                                                                _stmt_stack[-1].append(value_363)
                                                                value_364 = _roots.keep(_Vector([value_363], 1))
                                                                local_t2p_l1404_188807efad_364 = _roots.bind(_Cell(value_364))
                                                            value_366 = _roots.keep(local_t2p_l1404_188807efad_364)
                                                            value_367 = value_366
                                                        value_368 = _Cell(value_367)
                                                        _stmt_stack[-1].append(value_368)
                                                        value_369 = _Cell("revokeScope")
                                                        _stmt_stack[-1].append(value_369)
                                                        value_370 = _Cell(True)
                                                        _stmt_stack[-1].append(value_370)
                                                        value_371 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_357, value_359, value_368, value_369, value_370)
                                                        _stmt_stack[-1].append(value_371)
                                                else:
                                                    with _roots.heap.statement_context:
                                                        value_372 = _Cell("___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:7619")
                                                        _stmt_stack[-1].append(value_372)
                                                        value_373 = _Cell("leaveScope")
                                                        _stmt_stack[-1].append(value_373)
                                                        value_374 = _Cell(1.0)
                                                        _stmt_stack[-1].append(value_374)
                                                        value_375 = _Cell("")
                                                        _stmt_stack[-1].append(value_375)
                                                        value_376 = _Cell(True)
                                                        _stmt_stack[-1].append(value_376)
                                                        value_377 = _Cell(True)
                                                        _stmt_stack[-1].append(value_377)
                                                        def value_378():
                                                            def invoke(argument0, argument1, argument2, argument3):
                                                                return unit_92e2750ee2ae.fn____npm_cache_packages_77ff974cddf37ce0f2_280def20b7(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                                            def clone():
                                                                return value_378()
                                                            return _Function(unit_92e2750ee2ae.fn____npm_cache_packages_77ff974cddf37ce0f2_280def20b7, invoke, clone, state._function_code(unit_92e2750ee2ae.fn____npm_cache_packages_77ff974cddf37ce0f2_280def20b7), (state, ))
                                                        value_379 = _roots.keep(value_378())
                                                        value_380 = _Cell(value_379)
                                                        _stmt_stack[-1].append(value_380)
                                                        value_381 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_372, value_373, value_374, value_375, value_376, value_377, value_380)
                                                        _stmt_stack[-1].append(value_381)
                                                        value_382 = _Cell(value_381)
                                                        _stmt_stack[-1].append(value_382)
                                                        value_383 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                        _stmt_stack[-1].append(value_383)
                                                        value_384 = _Cell(value_383)
                                                        _stmt_stack[-1].append(value_384)
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_385 = local_t2p_l1396_0bf571c5f2_224.get()
                                                                _stmt_stack[-1].append(value_385)
                                                                value_386 = _Cell(value_385)
                                                                _stmt_stack[-1].append(value_386)
                                                                value_387 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_386)
                                                                _stmt_stack[-1].append(value_387)
                                                                value_388 = _Cell(value_387)
                                                                _stmt_stack[-1].append(value_388)
                                                                value_389 = _roots.keep(_Vector([value_388], 1))
                                                                local_t2p_l1405_b7bec9590d_389 = _roots.bind(_Cell(value_389))
                                                            value_391 = _roots.keep(local_t2p_l1405_b7bec9590d_389)
                                                            value_392 = value_391
                                                        value_393 = _Cell(value_392)
                                                        _stmt_stack[-1].append(value_393)
                                                        value_394 = _Cell("leaveScope")
                                                        _stmt_stack[-1].append(value_394)
                                                        value_395 = _Cell(True)
                                                        _stmt_stack[-1].append(value_395)
                                                        value_396 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_382, value_384, value_393, value_394, value_395)
                                                        _stmt_stack[-1].append(value_396)
                                        value_341()
                                except BaseException as value_300:
                                    value_299 = value_300
                            if value_299 is not None:
                                raise value_299
                        _stmt_stack.append([])
                        try:
                            value_397 = _Cell("___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:7299")
                            _stmt_stack[-1].append(value_397)
                            value_398 = _Cell("usePatchesInScope")
                            _stmt_stack[-1].append(value_398)
                            value_399 = _Cell(2.0)
                            _stmt_stack[-1].append(value_399)
                            value_400 = _Cell("")
                            _stmt_stack[-1].append(value_400)
                            value_401 = _Cell(True)
                            _stmt_stack[-1].append(value_401)
                            value_402 = _Cell(True)
                            _stmt_stack[-1].append(value_402)
                            def value_403():
                                def invoke(argument0, argument1, argument2, argument3):
                                    return unit_c3722fe670d9.fn____npm_cache_packages_77ff974cddf37ce0f2_46de6878f8(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                def clone():
                                    return value_403()
                                return _Function(unit_c3722fe670d9.fn____npm_cache_packages_77ff974cddf37ce0f2_46de6878f8, invoke, clone, state._function_code(unit_c3722fe670d9.fn____npm_cache_packages_77ff974cddf37ce0f2_46de6878f8), (state, ))
                            value_404 = _roots.keep(value_403())
                            value_405 = _Cell(value_404)
                            _stmt_stack[-1].append(value_405)
                            value_406 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_397, value_398, value_399, value_400, value_401, value_402, value_405)
                            _stmt_stack[-1].append(value_406)
                            value_407 = _Cell(value_406)
                            _stmt_stack[-1].append(value_407)
                            value_408 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                            _stmt_stack[-1].append(value_408)
                            value_409 = _Cell(value_408)
                            _stmt_stack[-1].append(value_409)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_410 = local_t2p_l1396_0bf571c5f2_224.get()
                                    _stmt_stack[-1].append(value_410)
                                    value_411 = _Cell(value_410)
                                    _stmt_stack[-1].append(value_411)
                                    value_412 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_411)
                                    _stmt_stack[-1].append(value_412)
                                    value_413 = _Cell(value_412)
                                    _stmt_stack[-1].append(value_413)
                                    value_414 = local_t2p_l1386_3afbee3b07_7.get()
                                    _stmt_stack[-1].append(value_414)
                                    value_415 = _Cell(value_414)
                                    _stmt_stack[-1].append(value_415)
                                    value_416 = _roots.keep(_Vector([value_413, value_415], 2))
                                    local_t2p_l1406_76b3f97177_416 = _roots.bind(_Cell(value_416))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_418 = _roots.keep(local_t2p_l1406_76b3f97177_416)
                                value_419 = value_418
                            value_420 = _Cell(value_419)
                            _stmt_stack[-1].append(value_420)
                            value_421 = _Cell("usePatchesInScope")
                            _stmt_stack[-1].append(value_421)
                            value_422 = _Cell(True)
                            _stmt_stack[-1].append(value_422)
                            value_423 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_407, value_409, value_420, value_421, value_422)
                            _stmt_stack[-1].append(value_423)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_424 = _Cell("___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:8030")
                            _stmt_stack[-1].append(value_424)
                            value_425 = _Cell("processResult")
                            _stmt_stack[-1].append(value_425)
                            value_426 = _Cell(2.0)
                            _stmt_stack[-1].append(value_426)
                            value_427 = _Cell("")
                            _stmt_stack[-1].append(value_427)
                            value_428 = _Cell(True)
                            _stmt_stack[-1].append(value_428)
                            value_429 = _Cell(True)
                            _stmt_stack[-1].append(value_429)
                            def value_430():
                                def invoke(argument0, argument1, argument2, argument3):
                                    return unit_e3b8b841a18a.fn____npm_cache_packages_77ff974cddf37ce0f2_a149ced527(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                def clone():
                                    return value_430()
                                return _Function(unit_e3b8b841a18a.fn____npm_cache_packages_77ff974cddf37ce0f2_a149ced527, invoke, clone, state._function_code(unit_e3b8b841a18a.fn____npm_cache_packages_77ff974cddf37ce0f2_a149ced527), (state, ))
                            value_431 = _roots.keep(value_430())
                            value_432 = _Cell(value_431)
                            _stmt_stack[-1].append(value_432)
                            value_433 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_424, value_425, value_426, value_427, value_428, value_429, value_432)
                            _stmt_stack[-1].append(value_433)
                            value_434 = _Cell(value_433)
                            _stmt_stack[-1].append(value_434)
                            value_435 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                            _stmt_stack[-1].append(value_435)
                            value_436 = _Cell(value_435)
                            _stmt_stack[-1].append(value_436)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_437 = local_t2p_l1387_105cce1737_11.get()
                                    _stmt_stack[-1].append(value_437)
                                    value_438 = _Cell(value_437)
                                    _stmt_stack[-1].append(value_438)
                                    value_439 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_438)
                                    _stmt_stack[-1].append(value_439)
                                    value_440 = _Cell(value_439)
                                    _stmt_stack[-1].append(value_440)
                                    value_441 = local_t2p_l1396_0bf571c5f2_224.get()
                                    _stmt_stack[-1].append(value_441)
                                    value_442 = _Cell(value_441)
                                    _stmt_stack[-1].append(value_442)
                                    value_443 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_442)
                                    _stmt_stack[-1].append(value_443)
                                    value_444 = _Cell(value_443)
                                    _stmt_stack[-1].append(value_444)
                                    value_445 = _roots.keep(_Vector([value_440, value_444], 2))
                                    local_t2p_l1407_8ae3dcc2cb_445 = _roots.bind(_Cell(value_445))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_447 = _roots.keep(local_t2p_l1407_8ae3dcc2cb_445)
                                value_448 = value_447
                            value_449 = _Cell(value_448)
                            _stmt_stack[-1].append(value_449)
                            value_450 = _Cell("processResult")
                            _stmt_stack[-1].append(value_450)
                            value_451 = _Cell(True)
                            _stmt_stack[-1].append(value_451)
                            value_452 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_434, value_436, value_449, value_450, value_451)
                            _stmt_stack[-1].append(value_452)
                            raise _Return(value_452)
                        except (_Return, _Thrown) as _stmt_error:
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
                                value_453 = local_t2p_l1384_fdd4fd397e_5.get()
                                _stmt_stack[-1].append(value_453)
                                value_454 = _Cell(value_453)
                                _stmt_stack[-1].append(value_454)
                                value_455 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_454)
                                value_456 = not (value_455)
                                value_457 = value_456
                                value_458 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_457,))
                                _stmt_stack[-1].append(value_458)
                                local_t2p_l1408_9f7670c680_458 = value_458
                                _roots.scopes[-1].append(local_t2p_l1408_9f7670c680_458)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_460 = local_t2p_l1408_9f7670c680_458
                            value_461 = _Cell(value_460)
                            _stmt_stack[-1].append(value_461)
                            value_462 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_461)
                            if value_462:
                                value_464 = local_t2p_l1408_9f7670c680_458
                                value_463 = value_464
                            else:
                                value_465 = local_t2p_l1384_fdd4fd397e_5.get()
                                _stmt_stack[-1].append(value_465)
                                value_466 = _Cell(value_465)
                                _stmt_stack[-1].append(value_466)
                                value_467 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsTypeof_132606____0bac68399c(state, value_466)
                                value_468 = value_467
                                value_469 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_468,))
                                _stmt_stack[-1].append(value_469)
                                value_470 = _Cell(value_469)
                                _stmt_stack[-1].append(value_470)
                                value_471 = "object"
                                value_472 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_471,))
                                _stmt_stack[-1].append(value_472)
                                value_473 = _Cell(value_472)
                                _stmt_stack[-1].append(value_473)
                                value_474 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_470, value_473)
                                value_475 = not (value_474)
                                value_476 = value_475
                                value_477 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_476,))
                                _stmt_stack[-1].append(value_477)
                                value_463 = value_477
                            value_478 = _roots.keep(value_463)
                        value_479 = _Cell(value_478)
                        _stmt_stack[-1].append(value_479)
                        value_480 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_479)
                        if value_480:
                            with _roots.heap.statement_context:
                                with _roots.heap.scope_context:
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_481 = local_t2p_l1385_7ba36f6e3a_6.get()
                                            _stmt_stack[-1].append(value_481)
                                            value_482 = _Cell(value_481)
                                            _stmt_stack[-1].append(value_482)
                                            value_483 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                            _stmt_stack[-1].append(value_483)
                                            value_484 = _Cell(value_483)
                                            _stmt_stack[-1].append(value_484)
                                            def value_485():
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_486 = local_t2p_l1384_fdd4fd397e_5.get()
                                                        value_487 = _Cell(value_486)
                                                        value_488 = _Vector([value_487], 1)
                                                        local_t2p_l1409_8ad94046d1_488 = _roots.bind(_Cell(value_488))
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    value_490 = _roots.keep(local_t2p_l1409_8ad94046d1_488)
                                                    value_491 = value_490
                                                return value_491
                                            value_492 = _roots.keep(value_485())
                                            value_493 = _Cell(value_492)
                                            _stmt_stack[-1].append(value_493)
                                            value_494 = _Cell("recipe")
                                            _stmt_stack[-1].append(value_494)
                                            value_495 = _Cell(True)
                                            _stmt_stack[-1].append(value_495)
                                            value_496 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_482, value_484, value_493, value_494, value_495)
                                            _stmt_stack[-1].append(value_496)
                                            local_t2p_l1410_94bf5acd57_496 = value_496
                                            _roots.scopes[-1].append(local_t2p_l1410_94bf5acd57_496)
                                        _stmt_stack.append([])
                                        try:
                                            value_498 = local_t2p_l1387_105cce1737_11.get()
                                            _stmt_stack[-1].append(value_498)
                                            value_499 = _Cell(value_498)
                                            _stmt_stack[-1].append(value_499)
                                            value_500 = local_t2p_l1410_94bf5acd57_496
                                            value_501 = _Cell(value_500)
                                            _stmt_stack[-1].append(value_501)
                                            value_502 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_499, value_501)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_503 = local_t2p_l1410_94bf5acd57_496
                                        value_504 = value_503
                                    value_505 = _roots.keep(value_504)
                            with _roots.heap.statement_context:
                                value_506 = local_t2p_l1387_105cce1737_11.get()
                                _stmt_stack[-1].append(value_506)
                                value_507 = _Cell(value_506)
                                _stmt_stack[-1].append(value_507)
                                value_508 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_507)
                                _stmt_stack[-1].append(value_508)
                                value_509 = _Cell(value_508)
                                _stmt_stack[-1].append(value_509)
                                with _roots.heap.scope_context:
                                    try:
                                        value_510 = 0.0
                                        value_511 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_510,))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_512 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                    _stmt_stack[-1].append(value_512)
                                    value_513 = value_512
                                value_514 = _Cell(value_513)
                                _stmt_stack[-1].append(value_514)
                                value_515 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_509, value_514)
                                value_516 = value_515
                                value_517 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_516,))
                                _stmt_stack[-1].append(value_517)
                                value_518 = _Cell(value_517)
                                _stmt_stack[-1].append(value_518)
                                value_519 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_518)
                                if value_519:
                                    with _roots.heap.statement_context:
                                        def value_520():
                                            with _roots.heap.scope_context:
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_521 = local_t2p_l1384_fdd4fd397e_5.get()
                                                        local_t2p_l1411_4909ad9f3c_521 = value_521
                                                        _roots.scopes[-1].append(local_t2p_l1411_4909ad9f3c_521)
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    with _roots.heap.statement_context:
                                                        value_523 = local_t2p_l1387_105cce1737_11.get()
                                                        _stmt_stack[-1].append(value_523)
                                                        value_524 = _Cell(value_523)
                                                        _stmt_stack[-1].append(value_524)
                                                        value_525 = local_t2p_l1411_4909ad9f3c_521
                                                        value_526 = _Cell(value_525)
                                                        _stmt_stack[-1].append(value_526)
                                                        value_527 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_524, value_526)
                                                    value_528 = local_t2p_l1411_4909ad9f3c_521
                                                    value_529 = value_528
                                                value_530 = _roots.keep(value_529)
                                            return value_530
                                        value_531 = _roots.keep(value_520())
                                else:
                                    pass
                            with _roots.heap.statement_context:
                                value_532 = local_t2p_l1387_105cce1737_11.get()
                                _stmt_stack[-1].append(value_532)
                                value_533 = _Cell(value_532)
                                _stmt_stack[-1].append(value_533)
                                value_534 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_533)
                                _stmt_stack[-1].append(value_534)
                                value_535 = _Cell(value_534)
                                _stmt_stack[-1].append(value_535)
                                value_536 = state.global____npm_cache_packages_77ff974cddf37ce0f2_afd67f157c.get()
                                _stmt_stack[-1].append(value_536)
                                value_537 = _Cell(value_536)
                                _stmt_stack[-1].append(value_537)
                                value_538 = _Cell("NOTHING")
                                _stmt_stack[-1].append(value_538)
                                value_539 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_537, value_538)
                                _stmt_stack[-1].append(value_539)
                                value_540 = _Cell(value_539)
                                _stmt_stack[-1].append(value_540)
                                value_541 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_535, value_540)
                                value_542 = value_541
                                value_543 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_542,))
                                _stmt_stack[-1].append(value_543)
                                value_544 = _Cell(value_543)
                                _stmt_stack[-1].append(value_544)
                                value_545 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_544)
                                if value_545:
                                    with _roots.heap.statement_context:
                                        def value_546():
                                            with _roots.heap.scope_context:
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        with _roots.heap.scope_context:
                                                            try:
                                                                value_547 = 0.0
                                                                value_548 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_547,))
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            value_549 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                            _stmt_stack[-1].append(value_549)
                                                            value_550 = value_549
                                                        local_t2p_l1412_ae748a23bd_550 = value_550
                                                        _roots.scopes[-1].append(local_t2p_l1412_ae748a23bd_550)
                                                    with _roots.heap.statement_context:
                                                        value_552 = local_t2p_l1387_105cce1737_11.get()
                                                        _stmt_stack[-1].append(value_552)
                                                        value_553 = _Cell(value_552)
                                                        _stmt_stack[-1].append(value_553)
                                                        value_554 = local_t2p_l1412_ae748a23bd_550
                                                        value_555 = _Cell(value_554)
                                                        _stmt_stack[-1].append(value_555)
                                                        value_556 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_553, value_555)
                                                    value_557 = local_t2p_l1412_ae748a23bd_550
                                                    value_558 = value_557
                                                value_559 = _roots.keep(value_558)
                                            return value_559
                                        value_560 = _roots.keep(value_546())
                                else:
                                    pass
                            _stmt_stack.append([])
                            try:
                                value_561 = local_t2p_l1380_0cf11bbdad_1.get()
                                _stmt_stack[-1].append(value_561)
                                value_562 = _Cell(value_561)
                                _stmt_stack[-1].append(value_562)
                                value_563 = _Cell("autoFreeze_")
                                _stmt_stack[-1].append(value_563)
                                value_564 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_562, value_563)
                                _stmt_stack[-1].append(value_564)
                                value_565 = _Cell(value_564)
                                _stmt_stack[-1].append(value_565)
                                value_566 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_565)
                                if value_566:
                                    _stmt_stack.append([])
                                    try:
                                        value_567 = _Cell("___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:5906")
                                        _stmt_stack[-1].append(value_567)
                                        value_568 = _Cell("freeze")
                                        _stmt_stack[-1].append(value_568)
                                        value_569 = _Cell(1.0)
                                        _stmt_stack[-1].append(value_569)
                                        value_570 = _Cell("")
                                        _stmt_stack[-1].append(value_570)
                                        value_571 = _Cell(True)
                                        _stmt_stack[-1].append(value_571)
                                        value_572 = _Cell(True)
                                        _stmt_stack[-1].append(value_572)
                                        def value_573():
                                            def invoke(argument0, argument1, argument2, argument3):
                                                return fn____npm_cache_packages_77ff974cddf37ce0f2_1e61680eef(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                            def clone():
                                                return value_573()
                                            return _Function(fn____npm_cache_packages_77ff974cddf37ce0f2_1e61680eef, invoke, clone, state._function_code(fn____npm_cache_packages_77ff974cddf37ce0f2_1e61680eef), (state, ))
                                        value_574 = _roots.keep(value_573())
                                        value_575 = _Cell(value_574)
                                        _stmt_stack[-1].append(value_575)
                                        value_576 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_567, value_568, value_569, value_570, value_571, value_572, value_575)
                                        _stmt_stack[-1].append(value_576)
                                        value_577 = _Cell(value_576)
                                        _stmt_stack[-1].append(value_577)
                                        value_578 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        _stmt_stack[-1].append(value_578)
                                        value_579 = _Cell(value_578)
                                        _stmt_stack[-1].append(value_579)
                                        def value_580():
                                            with _roots.heap.scope_context:
                                                _stmt_stack.append([])
                                                try:
                                                    value_581 = local_t2p_l1387_105cce1737_11.get()
                                                    _stmt_stack[-1].append(value_581)
                                                    value_582 = _Cell(value_581)
                                                    _stmt_stack[-1].append(value_582)
                                                    value_583 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_582)
                                                    _stmt_stack[-1].append(value_583)
                                                    value_584 = _Cell(value_583)
                                                    _stmt_stack[-1].append(value_584)
                                                    value_585 = True
                                                    value_586 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_585,))
                                                    _stmt_stack[-1].append(value_586)
                                                    value_587 = _Cell(value_586)
                                                    _stmt_stack[-1].append(value_587)
                                                    value_588 = _roots.keep(_Vector([value_584, value_587], 2))
                                                    local_t2p_l1413_db7f8324f5_588 = _roots.bind(_Cell(value_588))
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_590 = _roots.keep(local_t2p_l1413_db7f8324f5_588)
                                                value_591 = value_590
                                            return value_591
                                        value_592 = _roots.keep(value_580())
                                        value_593 = _Cell(value_592)
                                        _stmt_stack[-1].append(value_593)
                                        value_594 = _Cell("freeze")
                                        _stmt_stack[-1].append(value_594)
                                        value_595 = _Cell(True)
                                        _stmt_stack[-1].append(value_595)
                                        value_596 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_577, value_579, value_593, value_594, value_595)
                                        _stmt_stack[-1].append(value_596)
                                    except (_Return, _Thrown) as _stmt_error:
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
                            with _roots.heap.statement_context:
                                value_597 = local_t2p_l1386_3afbee3b07_7.get()
                                _stmt_stack[-1].append(value_597)
                                value_598 = _Cell(value_597)
                                _stmt_stack[-1].append(value_598)
                                value_599 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_598)
                                if value_599:
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_600 = _Cell("p")
                                            _stmt_stack[-1].append(value_600)
                                            value_601 = _Cell(False)
                                            _stmt_stack[-1].append(value_601)
                                            value_602 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_600, value_601)
                                            _stmt_stack[-1].append(value_602)
                                            local_t2p_l1414_bb53569d08_602 = _roots.bind(_Cell(value_602))
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        _stmt_stack.append([])
                                        try:
                                            value_604 = _Cell("ip")
                                            _stmt_stack[-1].append(value_604)
                                            value_605 = _Cell(False)
                                            _stmt_stack[-1].append(value_605)
                                            value_606 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_604, value_605)
                                            _stmt_stack[-1].append(value_606)
                                            local_t2p_l1415_7f79b0c548_606 = _roots.bind(_Cell(value_606))
                                        except (_Return, _Thrown) as _stmt_error:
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
                                            value_608 = local_t2p_l1414_bb53569d08_602.get()
                                            _stmt_stack[-1].append(value_608)
                                            value_609 = _Cell(value_608)
                                            _stmt_stack[-1].append(value_609)
                                            def value_610():
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_611 = _Vector([], 0)
                                                        local_t2p_l1416_b1b9360b0e_611 = _roots.bind(_Cell(value_611))
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    value_613 = _roots.keep(local_t2p_l1416_b1b9360b0e_611)
                                                    value_614 = value_613
                                                return value_614
                                            value_615 = _roots.keep(value_610())
                                            value_616 = _Cell(value_615)
                                            _stmt_stack[-1].append(value_616)
                                            value_617 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_616)
                                            _stmt_stack[-1].append(value_617)
                                            value_618 = _Cell(value_617)
                                            _stmt_stack[-1].append(value_618)
                                            value_619 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_609, value_618)
                                        with _roots.heap.statement_context:
                                            value_620 = local_t2p_l1415_7f79b0c548_606.get()
                                            _stmt_stack[-1].append(value_620)
                                            value_621 = _Cell(value_620)
                                            _stmt_stack[-1].append(value_621)
                                            def value_622():
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_623 = _Vector([], 0)
                                                        local_t2p_l1417_99a0287a9e_623 = _roots.bind(_Cell(value_623))
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    value_625 = _roots.keep(local_t2p_l1417_99a0287a9e_623)
                                                    value_626 = value_625
                                                return value_626
                                            value_627 = _roots.keep(value_622())
                                            value_628 = _Cell(value_627)
                                            _stmt_stack[-1].append(value_628)
                                            value_629 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_628)
                                            _stmt_stack[-1].append(value_629)
                                            value_630 = _Cell(value_629)
                                            _stmt_stack[-1].append(value_630)
                                            value_631 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_621, value_630)
                                        with _roots.heap.statement_context:
                                            def value_632():
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_633 = _Cell("___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:6651")
                                                        _stmt_stack[-1].append(value_633)
                                                        value_634 = _Cell("getPlugin")
                                                        _stmt_stack[-1].append(value_634)
                                                        value_635 = _Cell(1.0)
                                                        _stmt_stack[-1].append(value_635)
                                                        value_636 = _Cell("")
                                                        _stmt_stack[-1].append(value_636)
                                                        value_637 = _Cell(True)
                                                        _stmt_stack[-1].append(value_637)
                                                        value_638 = _Cell(True)
                                                        _stmt_stack[-1].append(value_638)
                                                        def value_639():
                                                            def invoke(argument0, argument1, argument2, argument3):
                                                                return unit_c3722fe670d9.fn____npm_cache_packages_77ff974cddf37ce0f2_7ddfaa69e8(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                                            def clone():
                                                                return value_639()
                                                            return _Function(unit_c3722fe670d9.fn____npm_cache_packages_77ff974cddf37ce0f2_7ddfaa69e8, invoke, clone, state._function_code(unit_c3722fe670d9.fn____npm_cache_packages_77ff974cddf37ce0f2_7ddfaa69e8), (state, ))
                                                        value_640 = _roots.keep(value_639())
                                                        value_641 = _Cell(value_640)
                                                        _stmt_stack[-1].append(value_641)
                                                        value_642 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_633, value_634, value_635, value_636, value_637, value_638, value_641)
                                                        _stmt_stack[-1].append(value_642)
                                                        value_643 = _Cell(value_642)
                                                        _stmt_stack[-1].append(value_643)
                                                        value_644 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                        _stmt_stack[-1].append(value_644)
                                                        value_645 = _Cell(value_644)
                                                        _stmt_stack[-1].append(value_645)
                                                        with _roots.heap.scope_context:
                                                            try:
                                                                value_646 = "Patches"
                                                                value_647 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_646,))
                                                                value_648 = _Cell(value_647)
                                                                value_649 = _Vector([value_648], 1)
                                                                local_t2p_l1418_902e7ed3e9_649 = _roots.bind(_Cell(value_649))
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            value_651 = _roots.keep(local_t2p_l1418_902e7ed3e9_649)
                                                            value_652 = value_651
                                                        value_653 = _Cell(value_652)
                                                        _stmt_stack[-1].append(value_653)
                                                        value_654 = _Cell("getPlugin")
                                                        _stmt_stack[-1].append(value_654)
                                                        value_655 = _Cell(True)
                                                        _stmt_stack[-1].append(value_655)
                                                        value_656 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_643, value_645, value_653, value_654, value_655)
                                                        _stmt_stack[-1].append(value_656)
                                                        local_t2p_l1419_3bca362783_656 = value_656
                                                        _roots.scopes[-1].append(local_t2p_l1419_3bca362783_656)
                                                    with _roots.heap.statement_context:
                                                        value_658 = local_t2p_l1419_3bca362783_656
                                                        value_659 = _Cell(value_658)
                                                        _stmt_stack[-1].append(value_659)
                                                        value_660 = "generateReplacementPatches_"
                                                        value_661 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_660,))
                                                        _stmt_stack[-1].append(value_661)
                                                        value_662 = _Cell(value_661)
                                                        _stmt_stack[-1].append(value_662)
                                                        value_663 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_659, value_662)
                                                        _stmt_stack[-1].append(value_663)
                                                        local_t2p_l1420_5cc24457d0_663 = value_663
                                                        _roots.scopes[-1].append(local_t2p_l1420_5cc24457d0_663)
                                                    with _roots.heap.statement_context:
                                                        value_665 = local_t2p_l1419_3bca362783_656
                                                        value_666 = _Cell(value_665)
                                                        _stmt_stack[-1].append(value_666)
                                                        value_667 = local_t2p_l1420_5cc24457d0_663
                                                        value_668 = _Cell(value_667)
                                                        _stmt_stack[-1].append(value_668)
                                                        value_669 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_666, value_668)
                                                        _stmt_stack[-1].append(value_669)
                                                        local_t2p_l1421_7a7f85c6ff_669 = value_669
                                                        _roots.scopes[-1].append(local_t2p_l1421_7a7f85c6ff_669)
                                                    value_671 = local_t2p_l1421_7a7f85c6ff_669
                                                    value_672 = _Cell(value_671)
                                                    _stmt_stack[-1].append(value_672)
                                                    value_673 = local_t2p_l1419_3bca362783_656
                                                    value_674 = _Cell(value_673)
                                                    _stmt_stack[-1].append(value_674)
                                                    value_675 = local_t2p_l1420_5cc24457d0_663
                                                    value_676 = _Cell(value_675)
                                                    _stmt_stack[-1].append(value_676)
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            value_677 = local_t2p_l1384_fdd4fd397e_5.get()
                                                            _stmt_stack[-1].append(value_677)
                                                            value_678 = _Cell(value_677)
                                                            _stmt_stack[-1].append(value_678)
                                                            value_679 = local_t2p_l1387_105cce1737_11.get()
                                                            _stmt_stack[-1].append(value_679)
                                                            value_680 = _Cell(value_679)
                                                            _stmt_stack[-1].append(value_680)
                                                            value_681 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_680)
                                                            _stmt_stack[-1].append(value_681)
                                                            value_682 = _Cell(value_681)
                                                            _stmt_stack[-1].append(value_682)
                                                            value_683 = local_t2p_l1414_bb53569d08_602.get()
                                                            _stmt_stack[-1].append(value_683)
                                                            value_684 = _Cell(value_683)
                                                            _stmt_stack[-1].append(value_684)
                                                            value_685 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_684)
                                                            _stmt_stack[-1].append(value_685)
                                                            value_686 = _Cell(value_685)
                                                            _stmt_stack[-1].append(value_686)
                                                            value_687 = local_t2p_l1415_7f79b0c548_606.get()
                                                            _stmt_stack[-1].append(value_687)
                                                            value_688 = _Cell(value_687)
                                                            _stmt_stack[-1].append(value_688)
                                                            value_689 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_688)
                                                            _stmt_stack[-1].append(value_689)
                                                            value_690 = _Cell(value_689)
                                                            _stmt_stack[-1].append(value_690)
                                                            value_691 = _roots.keep(_Vector([value_678, value_682, value_686, value_690], 4))
                                                            local_t2p_l1422_0c1ef68a4a_691 = _roots.bind(_Cell(value_691))
                                                        value_693 = _roots.keep(local_t2p_l1422_0c1ef68a4a_691)
                                                        value_694 = value_693
                                                    value_695 = _Cell(value_694)
                                                    _stmt_stack[-1].append(value_695)
                                                    value_696 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_672, value_674, value_676, value_695)
                                                    _stmt_stack[-1].append(value_696)
                                                    value_697 = value_696
                                                return value_697
                                            value_698 = _roots.keep(value_632())
                                        with _roots.heap.statement_context:
                                            value_699 = local_t2p_l1386_3afbee3b07_7.get()
                                            _stmt_stack[-1].append(value_699)
                                            value_700 = _Cell(value_699)
                                            _stmt_stack[-1].append(value_700)
                                            value_701 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                            _stmt_stack[-1].append(value_701)
                                            value_702 = _Cell(value_701)
                                            _stmt_stack[-1].append(value_702)
                                            def value_703():
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_704 = local_t2p_l1414_bb53569d08_602.get()
                                                        _stmt_stack[-1].append(value_704)
                                                        value_705 = _Cell(value_704)
                                                        _stmt_stack[-1].append(value_705)
                                                        value_706 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_705)
                                                        _stmt_stack[-1].append(value_706)
                                                        value_707 = _Cell(value_706)
                                                        _stmt_stack[-1].append(value_707)
                                                        value_708 = local_t2p_l1415_7f79b0c548_606.get()
                                                        _stmt_stack[-1].append(value_708)
                                                        value_709 = _Cell(value_708)
                                                        _stmt_stack[-1].append(value_709)
                                                        value_710 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_709)
                                                        _stmt_stack[-1].append(value_710)
                                                        value_711 = _Cell(value_710)
                                                        _stmt_stack[-1].append(value_711)
                                                        value_712 = _roots.keep(_Vector([value_707, value_711], 2))
                                                        local_t2p_l1423_b61c97da51_712 = _roots.bind(_Cell(value_712))
                                                    value_714 = _roots.keep(local_t2p_l1423_b61c97da51_712)
                                                    value_715 = value_714
                                                return value_715
                                            value_716 = _roots.keep(value_703())
                                            value_717 = _Cell(value_716)
                                            _stmt_stack[-1].append(value_717)
                                            value_718 = _Cell("patchListener")
                                            _stmt_stack[-1].append(value_718)
                                            value_719 = _Cell(True)
                                            _stmt_stack[-1].append(value_719)
                                            value_720 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_700, value_702, value_717, value_718, value_719)
                                            _stmt_stack[-1].append(value_720)
                                else:
                                    pass
                            _stmt_stack.append([])
                            try:
                                value_721 = local_t2p_l1387_105cce1737_11.get()
                                _stmt_stack[-1].append(value_721)
                                value_722 = _Cell(value_721)
                                _stmt_stack[-1].append(value_722)
                                value_723 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_722)
                                _stmt_stack[-1].append(value_723)
                                raise _Return(value_723)
                            except (_Return, _Thrown) as _stmt_error:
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
                            _stmt_stack.append([])
                            try:
                                value_724 = _Cell("___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:1900")
                                _stmt_stack[-1].append(value_724)
                                value_725 = _Cell("die")
                                _stmt_stack[-1].append(value_725)
                                value_726 = _Cell(1.0)
                                _stmt_stack[-1].append(value_726)
                                value_727 = _Cell("")
                                _stmt_stack[-1].append(value_727)
                                value_728 = _Cell(True)
                                _stmt_stack[-1].append(value_728)
                                value_729 = _Cell(True)
                                _stmt_stack[-1].append(value_729)
                                def value_730():
                                    def invoke(argument0, argument1, argument2, argument3):
                                        return unit_c3722fe670d9.fn____npm_cache_packages_77ff974cddf37ce0f2_59eb871365(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                    def clone():
                                        return value_730()
                                    return _Function(unit_c3722fe670d9.fn____npm_cache_packages_77ff974cddf37ce0f2_59eb871365, invoke, clone, state._function_code(unit_c3722fe670d9.fn____npm_cache_packages_77ff974cddf37ce0f2_59eb871365), (state, ))
                                value_731 = _roots.keep(value_730())
                                value_732 = _Cell(value_731)
                                _stmt_stack[-1].append(value_732)
                                value_733 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_724, value_725, value_726, value_727, value_728, value_729, value_732)
                                _stmt_stack[-1].append(value_733)
                                value_734 = _Cell(value_733)
                                _stmt_stack[-1].append(value_734)
                                value_735 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                _stmt_stack[-1].append(value_735)
                                value_736 = _Cell(value_735)
                                _stmt_stack[-1].append(value_736)
                                with _roots.heap.scope_context:
                                    try:
                                        value_737 = 1.0
                                        value_738 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_737,))
                                        value_739 = _Cell(value_738)
                                        value_740 = local_t2p_l1384_fdd4fd397e_5.get()
                                        value_741 = _Cell(value_740)
                                        value_742 = _Vector([value_739, value_741], 2)
                                        local_t2p_l1424_668479c746_742 = _roots.bind(_Cell(value_742))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_744 = _roots.keep(local_t2p_l1424_668479c746_742)
                                    value_745 = value_744
                                value_746 = _Cell(value_745)
                                _stmt_stack[-1].append(value_746)
                                value_747 = _Cell("die")
                                _stmt_stack[-1].append(value_747)
                                value_748 = _Cell(True)
                                _stmt_stack[-1].append(value_748)
                                value_749 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_734, value_736, value_746, value_747, value_748)
                                _stmt_stack[-1].append(value_749)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_750 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_750)
                raise _Return(value_750)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_84cae6f95b = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_84cae6f95b(state, local_t2p_l2145_586903718d_0, local_t2p_l2146_336636d9f4_1, local_t2p_l2147_f4b405b5bc_2, local_t2p_l2148_b0c31e9121_3):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_84cae6f95b"
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_84cae6f95b, unit_c5fed1039dd5, unit_d3902b21be09
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_84cae6f95b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_0 as unit_d3902b21be09
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_84cae6f95b = True
    with state._heap.frame(state, (local_t2p_l2145_586903718d_0, local_t2p_l2146_336636d9f4_1, local_t2p_l2147_f4b405b5bc_2, local_t2p_l2148_b0c31e9121_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l2146_336636d9f4_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l2148_b0c31e9121_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l2145_586903718d_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l2148_b0c31e9121_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l2148_b0c31e9121_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_d3902b21be09.fn____npm_cache_packages_77ff974cddf37ce0f2_023a1d7aba(state, value_6, value_8, value_10, value_15, value_20)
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

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_294f015602 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_294f015602(state, local_t2p_l2644_0ead6f4b59_0, local_t2p_l2645_da16324bab_1, local_t2p_l2646_8ecc23b773_2, local_t2p_l2647_a934dd05c8_3, local_t2p_l2648_5156f2e91c_4):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_294f015602"
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_294f015602, unit_014911dcc996, unit_232313f05355, unit_76991e6ba1af, unit_8bbb157562b1, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_294f015602:
        from pcc_npm_immer.units.dist import immer_de4d652390 as unit_014911dcc996
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_4 as unit_76991e6ba1af
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_294f015602 = True
    with state._heap.frame(state, (local_t2p_l2644_0ead6f4b59_0, local_t2p_l2645_da16324bab_1, local_t2p_l2646_8ecc23b773_2, local_t2p_l2647_a934dd05c8_3, local_t2p_l2648_5156f2e91c_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = _Cell("___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:4647")
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell("latest")
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(1.0)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell("")
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(True)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(True)
                _stmt_stack[-1].append(value_11)
                def value_12():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_76991e6ba1af.fn____npm_cache_packages_77ff974cddf37ce0f2_188bc59231(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_12()
                    return _Function(unit_76991e6ba1af.fn____npm_cache_packages_77ff974cddf37ce0f2_188bc59231, invoke, clone, state._function_code(unit_76991e6ba1af.fn____npm_cache_packages_77ff974cddf37ce0f2_188bc59231), (state, ))
                value_13 = _roots.keep(value_12())
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_6, value_7, value_8, value_9, value_10, value_11, value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_19 = local_t2p_l2647_a934dd05c8_3.get()
                        _stmt_stack[-1].append(value_19)
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = state.global____npm_cache_packages_77ff974cddf37ce0f2_978b8cd868.get()
                        _stmt_stack[-1].append(value_21)
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = _Cell("DRAFT_STATE")
                        _stmt_stack[-1].append(value_23)
                        value_24 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_22, value_23)
                        _stmt_stack[-1].append(value_24)
                        value_25 = _Cell(value_24)
                        _stmt_stack[-1].append(value_25)
                        value_26 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_20, value_25)
                        _stmt_stack[-1].append(value_26)
                        value_27 = _Cell(value_26)
                        _stmt_stack[-1].append(value_27)
                        value_28 = _roots.keep(_Vector([value_27], 1))
                        local_t2p_l2649_3240fbff18_28 = _roots.bind(_Cell(value_28))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_30 = _roots.keep(local_t2p_l2649_3240fbff18_28)
                    value_31 = value_30
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell("latest")
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(True)
                _stmt_stack[-1].append(value_34)
                value_35 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_16, value_18, value_32, value_33, value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell("size")
                _stmt_stack[-1].append(value_37)
                value_38 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_36, value_37)
                _stmt_stack[-1].append(value_38)
                _roots.operands[0].append(value_38)
                return value_38
            except (_Return, _Thrown) as _stmt_error:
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
                value_39 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_39)
                return value_39
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_b5ef986e65 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_b5ef986e65(state, local_t2p_l2885_8148a133b5_0, local_t2p_l2886_4d7394d300_1, local_t2p_l2887_2942209dab_2, local_t2p_l2888_dbea72fed7_3, local_t2p_l2889_9fbe72d862_4, local_t2p_l2890_a92042bd63_5, local_t2p_l2891_dcab88f2e5_6):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_b5ef986e65"
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_b5ef986e65, unit_29c5323b51b8, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_b5ef986e65:
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_6 as unit_29c5323b51b8
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_b5ef986e65 = True
    with state._heap.frame(state, (local_t2p_l2885_8148a133b5_0, local_t2p_l2886_4d7394d300_1, local_t2p_l2887_2942209dab_2, local_t2p_l2888_dbea72fed7_3, local_t2p_l2889_9fbe72d862_4, local_t2p_l2890_a92042bd63_5, local_t2p_l2891_dcab88f2e5_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l2885_8148a133b5_0.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l2886_4d7394d300_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l2887_2942209dab_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l2889_9fbe72d862_4.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l2888_dbea72fed7_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l2890_a92042bd63_5.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(0.0)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_19, value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = local_t2p_l2890_a92042bd63_5.get()
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(1.0)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_24, value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = local_t2p_l2891_dcab88f2e5_6.get()
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = unit_29c5323b51b8.fn____npm_cache_packages_77ff974cddf37ce0f2_d081684916(state, value_9, value_11, value_13, value_15, value_17, value_22, value_27, value_29)
                _stmt_stack[-1].append(value_30)
                _roots.operands[0].append(value_30)
                return value_30
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_f3132c7624 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_f3132c7624(state):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_f3132c7624"
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_f3132c7624, unit_014911dcc996
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_f3132c7624:
        from pcc_npm_immer.units.dist import immer_de4d652390 as unit_014911dcc996
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_f3132c7624 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_77ff974cddf37ce0f2_3361ff0dcc.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_bf25612169 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_bf25612169(state):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_bf25612169"
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_bf25612169, unit_8bbb157562b1, unit_9efdf695ef3d
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_bf25612169:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_3 as unit_9efdf695ef3d
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_bf25612169 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:2292")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell("isDraft")
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(1.0)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("")
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(True)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(True)
                _stmt_stack[-1].append(value_6)
                def value_7():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_9efdf695ef3d.fn____npm_cache_packages_77ff974cddf37ce0f2_1b4c740200(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_7()
                    return _Function(unit_9efdf695ef3d.fn____npm_cache_packages_77ff974cddf37ce0f2_1b4c740200, invoke, clone, state._function_code(unit_9efdf695ef3d.fn____npm_cache_packages_77ff974cddf37ce0f2_1b4c740200), (state, ))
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
