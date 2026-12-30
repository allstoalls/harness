# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_immer._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_immer import _values as _storage
_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_34d47b3a53 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_34d47b3a53(state, local_t2p_l63_db453540ac_0, local_t2p_l64_adcd6ff785_1, local_t2p_l65_f9c133897b_2, local_t2p_l66_5e235f308e_3):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_34d47b3a53"
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_34d47b3a53, unit_014911dcc996, unit_232313f05355, unit_8bbb157562b1, unit_978244ecfe9e, unit_9efdf695ef3d, unit_ac73ed8aef22, unit_c3722fe670d9, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_34d47b3a53:
        from pcc_npm_immer.units.dist import immer_de4d652390 as unit_014911dcc996
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_3 as unit_9efdf695ef3d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_7 as unit_c3722fe670d9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_34d47b3a53 = True
    with state._heap.frame(state, (local_t2p_l63_db453540ac_0, local_t2p_l64_adcd6ff785_1, local_t2p_l65_f9c133897b_2, local_t2p_l66_5e235f308e_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = _Cell("___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:2292")
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("isDraft")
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
                        return unit_9efdf695ef3d.fn____npm_cache_packages_77ff974cddf37ce0f2_1b4c740200(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_11()
                    return _Function(unit_9efdf695ef3d.fn____npm_cache_packages_77ff974cddf37ce0f2_1b4c740200, invoke, clone, state._function_code(unit_9efdf695ef3d.fn____npm_cache_packages_77ff974cddf37ce0f2_1b4c740200), (state, ))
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
                        value_18 = local_t2p_l66_5e235f308e_3.get()
                        value_19 = _Cell(value_18)
                        value_20 = _Vector([value_19], 1)
                        local_t2p_l67_c324e1f797_20 = _roots.bind(_Cell(value_20))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_22 = _roots.keep(local_t2p_l67_c324e1f797_20)
                    value_23 = value_22
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell("isDraft")
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(True)
                _stmt_stack[-1].append(value_26)
                value_27 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_15, value_17, value_24, value_25, value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_28)
                value_30 = not (value_29)
                value_31 = value_30
                value_32 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_31,))
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_33)
                if value_34:
                    _stmt_stack.append([])
                    try:
                        value_35 = _Cell("___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:1900")
                        _stmt_stack[-1].append(value_35)
                        value_36 = _Cell("die")
                        _stmt_stack[-1].append(value_36)
                        value_37 = _Cell(1.0)
                        _stmt_stack[-1].append(value_37)
                        value_38 = _Cell("")
                        _stmt_stack[-1].append(value_38)
                        value_39 = _Cell(True)
                        _stmt_stack[-1].append(value_39)
                        value_40 = _Cell(True)
                        _stmt_stack[-1].append(value_40)
                        def value_41():
                            def invoke(argument0, argument1, argument2, argument3):
                                return unit_c3722fe670d9.fn____npm_cache_packages_77ff974cddf37ce0f2_59eb871365(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                            def clone():
                                return value_41()
                            return _Function(unit_c3722fe670d9.fn____npm_cache_packages_77ff974cddf37ce0f2_59eb871365, invoke, clone, state._function_code(unit_c3722fe670d9.fn____npm_cache_packages_77ff974cddf37ce0f2_59eb871365), (state, ))
                        value_42 = _roots.keep(value_41())
                        value_43 = _Cell(value_42)
                        _stmt_stack[-1].append(value_43)
                        value_44 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_35, value_36, value_37, value_38, value_39, value_40, value_43)
                        _stmt_stack[-1].append(value_44)
                        value_45 = _Cell(value_44)
                        _stmt_stack[-1].append(value_45)
                        value_46 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_46)
                        value_47 = _Cell(value_46)
                        _stmt_stack[-1].append(value_47)
                        with _roots.heap.scope_context:
                            try:
                                value_48 = 15.0
                                value_49 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_48,))
                                value_50 = _Cell(value_49)
                                value_51 = local_t2p_l66_5e235f308e_3.get()
                                value_52 = _Cell(value_51)
                                value_53 = _Vector([value_50, value_52], 2)
                                local_t2p_l68_7c1e8a52bd_53 = _roots.bind(_Cell(value_53))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_55 = _roots.keep(local_t2p_l68_7c1e8a52bd_53)
                            value_56 = value_55
                        value_57 = _Cell(value_56)
                        _stmt_stack[-1].append(value_57)
                        value_58 = _Cell("die")
                        _stmt_stack[-1].append(value_58)
                        value_59 = _Cell(True)
                        _stmt_stack[-1].append(value_59)
                        value_60 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_45, value_47, value_57, value_58, value_59)
                        _stmt_stack[-1].append(value_60)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_61 = local_t2p_l66_5e235f308e_3.get()
                _stmt_stack[-1].append(value_61)
                value_62 = _Cell(value_61)
                _stmt_stack[-1].append(value_62)
                value_63 = state.global____npm_cache_packages_77ff974cddf37ce0f2_978b8cd868.get()
                _stmt_stack[-1].append(value_63)
                value_64 = _Cell(value_63)
                _stmt_stack[-1].append(value_64)
                value_65 = _Cell("DRAFT_STATE")
                _stmt_stack[-1].append(value_65)
                value_66 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_64, value_65)
                _stmt_stack[-1].append(value_66)
                value_67 = _Cell(value_66)
                _stmt_stack[-1].append(value_67)
                value_68 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_62, value_67)
                _stmt_stack[-1].append(value_68)
                value_69 = _Cell(value_68)
                _stmt_stack[-1].append(value_69)
                value_70 = _Cell("base_")
                _stmt_stack[-1].append(value_70)
                value_71 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_69, value_70)
                _stmt_stack[-1].append(value_71)
                _roots.operands[0].append(value_71)
                return value_71
            except (_Return, _Thrown) as _stmt_error:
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
                value_72 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_72)
                return value_72
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_ef6e62f514 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_ef6e62f514(state, local_t2p_l750_a99328a5cb_0, local_t2p_l751_0ff01b33b6_1, local_t2p_l752_f592c34038_2, local_t2p_l753_373fe7cb50_3, local_t2p_l754_13cbea76dc_4):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_ef6e62f514"
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_ef6e62f514, unit_978244ecfe9e, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_ef6e62f514:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_ef6e62f514 = True
    with state._heap.frame(state, (local_t2p_l750_a99328a5cb_0, local_t2p_l751_0ff01b33b6_1, local_t2p_l752_f592c34038_2, local_t2p_l753_373fe7cb50_3, local_t2p_l754_13cbea76dc_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = "Cannot use a proxy that has been revoked. Did you pass an object from inside an immer function to an async process? "
                value_7 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_6,))
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l754_13cbea76dc_4.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_8, value_10)
                _stmt_stack[-1].append(value_11)
                _roots.operands[0].append(value_11)
                return value_11
            except (_Return, _Thrown) as _stmt_error:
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
                value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_12)
                return value_12
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_621b852293 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_621b852293(state, local_t2p_l781_c47e86511d_0, local_t2p_l782_9fb05ece17_1, local_t2p_l783_2669cbf378_2, local_t2p_l784_c1f4f6aa18_3):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_621b852293"
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_621b852293, unit_c5fed1039dd5, unit_de913ad79b15
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_621b852293:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_1 as unit_de913ad79b15
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_621b852293 = True
    with state._heap.frame(state, (local_t2p_l781_c47e86511d_0, local_t2p_l782_9fb05ece17_1, local_t2p_l783_2669cbf378_2, local_t2p_l784_c1f4f6aa18_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l782_9fb05ece17_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l784_c1f4f6aa18_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l781_c47e86511d_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l784_c1f4f6aa18_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_de913ad79b15.fn____npm_cache_packages_77ff974cddf37ce0f2_02130fda3e(state, value_6, value_8, value_10, value_15)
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

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_98ae698aa8 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_98ae698aa8(state, local_t2p_l828_23cbb029ff_0, local_t2p_l829_99e41982d7_1, local_t2p_l830_503ec3ddf1_2, local_t2p_l831_ccd751c3fb_3):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_98ae698aa8"
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_98ae698aa8, unit_92e2750ee2ae, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_98ae698aa8:
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_b as unit_92e2750ee2ae
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_98ae698aa8 = True
    with state._heap.frame(state, (local_t2p_l828_23cbb029ff_0, local_t2p_l829_99e41982d7_1, local_t2p_l830_503ec3ddf1_2, local_t2p_l831_ccd751c3fb_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l829_99e41982d7_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l831_ccd751c3fb_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l828_23cbb029ff_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l831_ccd751c3fb_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_92e2750ee2ae.fn____npm_cache_packages_77ff974cddf37ce0f2_8e35c149e5(state, value_6, value_8, value_10, value_15)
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

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_ccd0af1a80 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_ccd0af1a80(state, local_t2p_l840_306f836722_0, local_t2p_l841_64d3f155f0_1, local_t2p_l842_6642327029_2, local_t2p_l843_fa5e63dcb0_3):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_ccd0af1a80"
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_ccd0af1a80, unit_232313f05355, unit_8bbb157562b1, unit_d79bc5f7d0bd, unit_e12c1b0cf352
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_ccd0af1a80:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_a as unit_e12c1b0cf352
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_ccd0af1a80 = True
    with state._heap.frame(state, (local_t2p_l840_306f836722_0, local_t2p_l841_64d3f155f0_1, local_t2p_l842_6642327029_2, local_t2p_l843_fa5e63dcb0_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = _Cell("___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:5906")
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("freeze")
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
                        return unit_e12c1b0cf352.fn____npm_cache_packages_77ff974cddf37ce0f2_1e61680eef(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_11()
                    return _Function(unit_e12c1b0cf352.fn____npm_cache_packages_77ff974cddf37ce0f2_1e61680eef, invoke, clone, state._function_code(unit_e12c1b0cf352.fn____npm_cache_packages_77ff974cddf37ce0f2_1e61680eef), (state, ))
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
                        value_18 = local_t2p_l843_fa5e63dcb0_3.get()
                        value_19 = _Cell(value_18)
                        value_20 = True
                        value_21 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_20,))
                        value_22 = _Cell(value_21)
                        value_23 = _Vector([value_19, value_22], 2)
                        local_t2p_l844_629c53ca5e_23 = _roots.bind(_Cell(value_23))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_25 = _roots.keep(local_t2p_l844_629c53ca5e_23)
                    value_26 = value_25
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell("freeze")
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(True)
                _stmt_stack[-1].append(value_29)
                value_30 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_15, value_17, value_27, value_28, value_29)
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

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_60791b4d32 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_60791b4d32(state, local_t2p_l861_4b34706d3a_0, local_t2p_l862_a313879781_1, local_t2p_l863_185c50f04b_2, local_t2p_l864_9b48ecaf9c_3):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_60791b4d32"
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_60791b4d32, unit_c5fed1039dd5, unit_d3902b21be09
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_60791b4d32:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_0 as unit_d3902b21be09
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_60791b4d32 = True
    with state._heap.frame(state, (local_t2p_l861_4b34706d3a_0, local_t2p_l862_a313879781_1, local_t2p_l863_185c50f04b_2, local_t2p_l864_9b48ecaf9c_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l862_a313879781_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l864_9b48ecaf9c_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l861_4b34706d3a_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l864_9b48ecaf9c_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_d3902b21be09.fn____npm_cache_packages_77ff974cddf37ce0f2_f8a5f3f332(state, value_6, value_8, value_10, value_15)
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

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_eb159f10cf = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_eb159f10cf(state, local_t2p_l1346_ad29a86e6d_0, local_t2p_l1347_9a48aa4f2f_1, local_t2p_l1348_742556e8e3_2, local_t2p_l1349_ff749b0420_3, local_t2p_l1350_ddfdc68450_4, local_t2p_l1351_23c3010850_5, local_t2p_l1352_e7558644dc_6, local_t2p_l1353_bd557e7b70_7):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_eb159f10cf"
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_eb159f10cf, unit_9efdf695ef3d, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_eb159f10cf:
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_3 as unit_9efdf695ef3d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_eb159f10cf = True
    with state._heap.frame(state, (local_t2p_l1346_ad29a86e6d_0, local_t2p_l1347_9a48aa4f2f_1, local_t2p_l1348_742556e8e3_2, local_t2p_l1349_ff749b0420_3, local_t2p_l1350_ddfdc68450_4, local_t2p_l1351_23c3010850_5, local_t2p_l1352_e7558644dc_6, local_t2p_l1353_bd557e7b70_7,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l1346_ad29a86e6d_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l1347_9a48aa4f2f_1.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l1348_742556e8e3_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l1349_ff749b0420_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l1353_bd557e7b70_7.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l1350_ddfdc68450_4.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l1351_23c3010850_5.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = local_t2p_l1353_bd557e7b70_7.get()
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(0.0)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_24, value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = unit_9efdf695ef3d.fn____npm_cache_packages_77ff974cddf37ce0f2_2cdb11f3a0(state, value_10, value_12, value_14, value_16, value_18, value_20, value_22, value_27)
                _stmt_stack[-1].append(value_28)
                _roots.operands[0].append(value_28)
                return value_28
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_1a504c2991 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_1a504c2991(state, local_t2p_l1431_9c67c33386_0, local_t2p_l1432_f66f0d12da_1, local_t2p_l1433_0edc1c16a8_2, local_t2p_l1434_1598aff987_3, local_t2p_l1435_bc94475ec9_4, local_t2p_l1436_130cf73c22_5, local_t2p_l1437_9a268fad33_6):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_1a504c2991"
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_1a504c2991, unit_232313f05355, unit_7b3fe7ddb961, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_1a504c2991:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_1a504c2991 = True
    with state._heap.frame(state, (local_t2p_l1431_9c67c33386_0, local_t2p_l1432_f66f0d12da_1, local_t2p_l1433_0edc1c16a8_2, local_t2p_l1434_1598aff987_3, local_t2p_l1435_bc94475ec9_4, local_t2p_l1436_130cf73c22_5, local_t2p_l1437_9a268fad33_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l1432_f66f0d12da_1.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                with _roots.heap.scope_context:
                    try:
                        value_12 = _Vector([], 0)
                        local_t2p_l1438_abc0c0ef06_12 = _roots.bind(_Cell(value_12))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_14 = local_t2p_l1438_abc0c0ef06_12.get()
                        _stmt_stack[-1].append(value_14)
                        value_15 = local_t2p_l1437_9a268fad33_6.get()
                        _stmt_stack[-1].append(value_15)
                        value_16 = value_14.capacity
                        try:
                            value_14.cells.append(_Cell(value_15))
                            value_17 = len(value_14.cells)
                            value_14.capacity = value_16 if value_17 <= value_16 else max(value_17, max(1, value_16 * 2))
                            if value_14.capacity != value_16:
                                value_14.owner = object()
                        except (MemoryError, OverflowError):
                            raise PortableFault(1, None)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_18 = _roots.keep(local_t2p_l1438_abc0c0ef06_12)
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = local_t2p_l1433_0edc1c16a8_2.get()
                        _stmt_stack[-1].append(value_20)
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSpreadInto_288579____b1ff4e4db0(state, value_19, value_21)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_23 = _roots.keep(local_t2p_l1438_abc0c0ef06_12)
                    value_24 = value_23
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell("base")
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(True)
                _stmt_stack[-1].append(value_27)
                value_28 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_9, value_11, value_25, value_26, value_27)
                _stmt_stack[-1].append(value_28)
                _roots.operands[0].append(value_28)
                return value_28
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_9ef844054b = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_9ef844054b(state, local_t2p_l1503_c15165fe78_0, local_t2p_l1504_5bcf5dec1c_1, local_t2p_l1505_d5ef840ef8_2, local_t2p_l1506_64be332e84_3):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_9ef844054b"
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_9ef844054b, unit_232313f05355, unit_4d89f1d7a209, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_9efdf695ef3d, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_e2be5241c219, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_9ef844054b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_3 as unit_9efdf695ef3d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_e as unit_e2be5241c219
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_9ef844054b = True
    with state._heap.frame(state, (local_t2p_l1503_c15165fe78_0, local_t2p_l1504_5bcf5dec1c_1, local_t2p_l1505_d5ef840ef8_2, local_t2p_l1506_64be332e84_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_5 = local_t2p_l1504_5bcf5dec1c_1.get()
                        local_t2p_l1507_9728d5a870_5 = value_5
                        _roots.scopes[-1].append(local_t2p_l1507_9728d5a870_5)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_7 = "autoFreeze_"
                        value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_7,))
                        local_t2p_l1508_b6b480bde9_8 = value_8
                        _roots.scopes[-1].append(local_t2p_l1508_b6b480bde9_8)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        try:
                            value_10 = True
                            value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_10,))
                            local_t2p_l1509_b53483743d_11 = value_11
                            _roots.scopes[-1].append(local_t2p_l1509_b53483743d_11)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_13 = local_t2p_l1507_9728d5a870_5
                            value_14 = _Cell(value_13)
                            _stmt_stack[-1].append(value_14)
                            value_15 = local_t2p_l1508_b6b480bde9_8
                            value_16 = _Cell(value_15)
                            _stmt_stack[-1].append(value_16)
                            value_17 = local_t2p_l1509_b53483743d_11
                            value_18 = _Cell(value_17)
                            _stmt_stack[-1].append(value_18)
                            value_19 = _Cell(True)
                            _stmt_stack[-1].append(value_19)
                            value_20 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_14, value_16, value_18, value_19)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_21 = local_t2p_l1509_b53483743d_11
                        value_22 = value_21
                    value_23 = _roots.keep(value_22)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_24 = local_t2p_l1504_5bcf5dec1c_1.get()
                        local_t2p_l1510_6138a3bfe8_24 = value_24
                        _roots.scopes[-1].append(local_t2p_l1510_6138a3bfe8_24)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_26 = "useStrictShallowCopy_"
                        value_27 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_26,))
                        local_t2p_l1511_ccf4a2c3c8_27 = value_27
                        _roots.scopes[-1].append(local_t2p_l1511_ccf4a2c3c8_27)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        try:
                            value_29 = False
                            value_30 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_29,))
                            local_t2p_l1512_9bdb08a4b7_30 = value_30
                            _roots.scopes[-1].append(local_t2p_l1512_9bdb08a4b7_30)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_32 = local_t2p_l1510_6138a3bfe8_24
                            value_33 = _Cell(value_32)
                            _stmt_stack[-1].append(value_33)
                            value_34 = local_t2p_l1511_ccf4a2c3c8_27
                            value_35 = _Cell(value_34)
                            _stmt_stack[-1].append(value_35)
                            value_36 = local_t2p_l1512_9bdb08a4b7_30
                            value_37 = _Cell(value_36)
                            _stmt_stack[-1].append(value_37)
                            value_38 = _Cell(True)
                            _stmt_stack[-1].append(value_38)
                            value_39 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_33, value_35, value_37, value_38)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_40 = local_t2p_l1512_9bdb08a4b7_30
                        value_41 = value_40
                    value_42 = _roots.keep(value_41)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_43 = local_t2p_l1504_5bcf5dec1c_1.get()
                        local_t2p_l1513_dfad8940a9_43 = value_43
                        _roots.scopes[-1].append(local_t2p_l1513_dfad8940a9_43)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_45 = "useStrictIteration_"
                        value_46 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_45,))
                        local_t2p_l1514_fb6db232c5_46 = value_46
                        _roots.scopes[-1].append(local_t2p_l1514_fb6db232c5_46)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        try:
                            value_48 = True
                            value_49 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_48,))
                            local_t2p_l1515_03dadc0f6a_49 = value_49
                            _roots.scopes[-1].append(local_t2p_l1515_03dadc0f6a_49)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_51 = local_t2p_l1513_dfad8940a9_43
                            value_52 = _Cell(value_51)
                            _stmt_stack[-1].append(value_52)
                            value_53 = local_t2p_l1514_fb6db232c5_46
                            value_54 = _Cell(value_53)
                            _stmt_stack[-1].append(value_54)
                            value_55 = local_t2p_l1515_03dadc0f6a_49
                            value_56 = _Cell(value_55)
                            _stmt_stack[-1].append(value_56)
                            value_57 = _Cell(True)
                            _stmt_stack[-1].append(value_57)
                            value_58 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_52, value_54, value_56, value_57)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_59 = local_t2p_l1515_03dadc0f6a_49
                        value_60 = value_59
                    value_61 = _roots.keep(value_60)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_62 = local_t2p_l1504_5bcf5dec1c_1.get()
                        local_t2p_l1516_06f61a9aa2_62 = value_62
                        _roots.scopes[-1].append(local_t2p_l1516_06f61a9aa2_62)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_64 = "produce"
                        value_65 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_64,))
                        local_t2p_l1517_e1e7112b94_65 = value_65
                        _roots.scopes[-1].append(local_t2p_l1517_e1e7112b94_65)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_67 = _Cell("")
                            _stmt_stack[-1].append(value_67)
                            value_68 = _Cell(3.0)
                            _stmt_stack[-1].append(value_68)
                            value_69 = _Cell("")
                            _stmt_stack[-1].append(value_69)
                            value_70 = _Cell(False)
                            _stmt_stack[-1].append(value_70)
                            value_71 = _Cell(True)
                            _stmt_stack[-1].append(value_71)
                            value_72 = local_t2p_l1503_c15165fe78_0.get()
                            _stmt_stack[-1].append(value_72)
                            value_73 = _Cell(value_72)
                            _stmt_stack[-1].append(value_73)
                            value_74 = local_t2p_l1504_5bcf5dec1c_1.get()
                            _stmt_stack[-1].append(value_74)
                            value_75 = _Cell(value_74)
                            _stmt_stack[-1].append(value_75)
                            def value_76(capture0, capture1):
                                def invoke(argument2, argument3, argument4, argument5):
                                    return unit_e2be5241c219.fn____npm_cache_packages_77ff974cddf37ce0f2_da653866c0(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                                def clone():
                                    value_77 = capture0.get()
                                    value_78 = _Cell(value_77)
                                    value_79 = capture1.get()
                                    value_80 = _storage._copy_e18b50ad06c684(value_79, True)
                                    value_81 = _Cell(value_80)
                                    return value_76(value_78, value_81)
                                return _Function(unit_e2be5241c219.fn____npm_cache_packages_77ff974cddf37ce0f2_da653866c0, invoke, clone, state._function_code(unit_e2be5241c219.fn____npm_cache_packages_77ff974cddf37ce0f2_da653866c0), (state, capture0, capture1,))
                            value_82 = _roots.keep(value_76(value_73, value_75))
                            value_83 = _Cell(value_82)
                            _stmt_stack[-1].append(value_83)
                            value_84 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_67, value_68, value_69, value_70, value_71, value_83)
                            _stmt_stack[-1].append(value_84)
                            local_t2p_l1518_a18278d261_84 = value_84
                            _roots.scopes[-1].append(local_t2p_l1518_a18278d261_84)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_86 = local_t2p_l1516_06f61a9aa2_62
                            value_87 = _Cell(value_86)
                            _stmt_stack[-1].append(value_87)
                            value_88 = local_t2p_l1517_e1e7112b94_65
                            value_89 = _Cell(value_88)
                            _stmt_stack[-1].append(value_89)
                            value_90 = local_t2p_l1518_a18278d261_84
                            value_91 = _Cell(value_90)
                            _stmt_stack[-1].append(value_91)
                            value_92 = _Cell(True)
                            _stmt_stack[-1].append(value_92)
                            value_93 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_87, value_89, value_91, value_92)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_94 = local_t2p_l1518_a18278d261_84
                        value_95 = value_94
                    value_96 = _roots.keep(value_95)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_97 = local_t2p_l1504_5bcf5dec1c_1.get()
                        local_t2p_l1519_3a6d5b8c39_97 = value_97
                        _roots.scopes[-1].append(local_t2p_l1519_3a6d5b8c39_97)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_99 = "produceWithPatches"
                        value_100 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_99,))
                        local_t2p_l1520_c39725d8eb_100 = value_100
                        _roots.scopes[-1].append(local_t2p_l1520_c39725d8eb_100)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_102 = _Cell("")
                            _stmt_stack[-1].append(value_102)
                            value_103 = _Cell(2.0)
                            _stmt_stack[-1].append(value_103)
                            value_104 = _Cell("")
                            _stmt_stack[-1].append(value_104)
                            value_105 = _Cell(False)
                            _stmt_stack[-1].append(value_105)
                            value_106 = _Cell(True)
                            _stmt_stack[-1].append(value_106)
                            value_107 = local_t2p_l1503_c15165fe78_0.get()
                            _stmt_stack[-1].append(value_107)
                            value_108 = _Cell(value_107)
                            _stmt_stack[-1].append(value_108)
                            value_109 = local_t2p_l1504_5bcf5dec1c_1.get()
                            _stmt_stack[-1].append(value_109)
                            value_110 = _Cell(value_109)
                            _stmt_stack[-1].append(value_110)
                            def value_111(capture0, capture1):
                                def invoke(argument2, argument3, argument4, argument5):
                                    return unit_9efdf695ef3d.fn____npm_cache_packages_77ff974cddf37ce0f2_dcad3318d0(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                                def clone():
                                    value_112 = capture0.get()
                                    value_113 = _Cell(value_112)
                                    value_114 = capture1.get()
                                    value_115 = _storage._copy_e18b50ad06c684(value_114, True)
                                    value_116 = _Cell(value_115)
                                    return value_111(value_113, value_116)
                                return _Function(unit_9efdf695ef3d.fn____npm_cache_packages_77ff974cddf37ce0f2_dcad3318d0, invoke, clone, state._function_code(unit_9efdf695ef3d.fn____npm_cache_packages_77ff974cddf37ce0f2_dcad3318d0), (state, capture0, capture1,))
                            value_117 = _roots.keep(value_111(value_108, value_110))
                            value_118 = _Cell(value_117)
                            _stmt_stack[-1].append(value_118)
                            value_119 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_102, value_103, value_104, value_105, value_106, value_118)
                            _stmt_stack[-1].append(value_119)
                            local_t2p_l1521_01997123cb_119 = value_119
                            _roots.scopes[-1].append(local_t2p_l1521_01997123cb_119)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_121 = local_t2p_l1519_3a6d5b8c39_97
                            value_122 = _Cell(value_121)
                            _stmt_stack[-1].append(value_122)
                            value_123 = local_t2p_l1520_c39725d8eb_100
                            value_124 = _Cell(value_123)
                            _stmt_stack[-1].append(value_124)
                            value_125 = local_t2p_l1521_01997123cb_119
                            value_126 = _Cell(value_125)
                            _stmt_stack[-1].append(value_126)
                            value_127 = _Cell(True)
                            _stmt_stack[-1].append(value_127)
                            value_128 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_122, value_124, value_126, value_127)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_129 = local_t2p_l1521_01997123cb_119
                        value_130 = value_129
                    value_131 = _roots.keep(value_130)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_132 = local_t2p_l1505_d5ef840ef8_2.get()
                        local_t2p_l1522_212f692a1a_132 = value_132
                        _roots.scopes[-1].append(local_t2p_l1522_212f692a1a_132)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_134 = local_t2p_l1522_212f692a1a_132
                    value_135 = value_134.tag
                    value_136 = value_135 == 0
                    value_137 = value_136
                    if not value_136:
                        value_138 = local_t2p_l1522_212f692a1a_132
                        value_139 = value_138.tag
                        value_140 = value_139 == 1
                        value_137 = value_140
                    if value_137:
                        value_142 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_142)
                        value_141 = value_142
                    else:
                        value_143 = local_t2p_l1522_212f692a1a_132
                        value_144 = _Cell(value_143)
                        _stmt_stack[-1].append(value_144)
                        value_145 = _Cell("autoFreeze")
                        _stmt_stack[-1].append(value_145)
                        value_146 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_144, value_145)
                        _stmt_stack[-1].append(value_146)
                        value_141 = value_146
                    value_147 = _roots.keep(value_141)
                value_148 = _Cell(value_147)
                _stmt_stack[-1].append(value_148)
                value_149 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsTypeof_132606____0bac68399c(state, value_148)
                value_150 = value_149
                value_151 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_150,))
                _stmt_stack[-1].append(value_151)
                value_152 = _Cell(value_151)
                _stmt_stack[-1].append(value_152)
                value_153 = "boolean"
                value_154 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_153,))
                _stmt_stack[-1].append(value_154)
                value_155 = _Cell(value_154)
                _stmt_stack[-1].append(value_155)
                value_156 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_152, value_155)
                value_157 = value_156
                value_158 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_157,))
                _stmt_stack[-1].append(value_158)
                value_159 = _Cell(value_158)
                _stmt_stack[-1].append(value_159)
                value_160 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_159)
                if value_160:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_161 = local_t2p_l1504_5bcf5dec1c_1.get()
                                local_t2p_l1523_60ece38d42_161 = value_161
                                _roots.scopes[-1].append(local_t2p_l1523_60ece38d42_161)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_163 = local_t2p_l1523_60ece38d42_161
                                value_164 = _Cell(value_163)
                                _stmt_stack[-1].append(value_164)
                                value_165 = "setAutoFreeze"
                                value_166 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_165,))
                                _stmt_stack[-1].append(value_166)
                                value_167 = _Cell(value_166)
                                _stmt_stack[-1].append(value_167)
                                value_168 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_164, value_167)
                                _stmt_stack[-1].append(value_168)
                                local_t2p_l1524_0d5aecad37_168 = value_168
                                _roots.scopes[-1].append(local_t2p_l1524_0d5aecad37_168)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_170 = local_t2p_l1523_60ece38d42_161
                                value_171 = _Cell(value_170)
                                _stmt_stack[-1].append(value_171)
                                value_172 = local_t2p_l1524_0d5aecad37_168
                                value_173 = _Cell(value_172)
                                _stmt_stack[-1].append(value_173)
                                value_174 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_171, value_173)
                                _stmt_stack[-1].append(value_174)
                                local_t2p_l1525_6ce5f32d6a_174 = value_174
                                _roots.scopes[-1].append(local_t2p_l1525_6ce5f32d6a_174)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_176 = local_t2p_l1525_6ce5f32d6a_174
                            value_177 = _Cell(value_176)
                            _stmt_stack[-1].append(value_177)
                            value_178 = local_t2p_l1523_60ece38d42_161
                            value_179 = _Cell(value_178)
                            _stmt_stack[-1].append(value_179)
                            value_180 = local_t2p_l1524_0d5aecad37_168
                            value_181 = _Cell(value_180)
                            _stmt_stack[-1].append(value_181)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_182 = local_t2p_l1505_d5ef840ef8_2.get()
                                    _stmt_stack[-1].append(value_182)
                                    value_183 = _Cell(value_182)
                                    _stmt_stack[-1].append(value_183)
                                    value_184 = _Cell("autoFreeze")
                                    _stmt_stack[-1].append(value_184)
                                    value_185 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_183, value_184)
                                    _stmt_stack[-1].append(value_185)
                                    value_186 = _Cell(value_185)
                                    _stmt_stack[-1].append(value_186)
                                    value_187 = _roots.keep(_Vector([value_186], 1))
                                    local_t2p_l1526_ae5860fdbb_187 = _roots.bind(_Cell(value_187))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_189 = _roots.keep(local_t2p_l1526_ae5860fdbb_187)
                                value_190 = value_189
                            value_191 = _Cell(value_190)
                            _stmt_stack[-1].append(value_191)
                            value_192 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_177, value_179, value_181, value_191)
                            _stmt_stack[-1].append(value_192)
                            value_193 = value_192
                    except (_Return, _Thrown) as _stmt_error:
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
                    try:
                        value_194 = local_t2p_l1505_d5ef840ef8_2.get()
                        local_t2p_l1527_b5c3df7bb0_194 = value_194
                        _roots.scopes[-1].append(local_t2p_l1527_b5c3df7bb0_194)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_196 = local_t2p_l1527_b5c3df7bb0_194
                    value_197 = value_196.tag
                    value_198 = value_197 == 0
                    value_199 = value_198
                    if not value_198:
                        value_200 = local_t2p_l1527_b5c3df7bb0_194
                        value_201 = value_200.tag
                        value_202 = value_201 == 1
                        value_199 = value_202
                    if value_199:
                        value_204 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_204)
                        value_203 = value_204
                    else:
                        value_205 = local_t2p_l1527_b5c3df7bb0_194
                        value_206 = _Cell(value_205)
                        _stmt_stack[-1].append(value_206)
                        value_207 = _Cell("useStrictShallowCopy")
                        _stmt_stack[-1].append(value_207)
                        value_208 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_206, value_207)
                        _stmt_stack[-1].append(value_208)
                        value_203 = value_208
                    value_209 = _roots.keep(value_203)
                value_210 = _Cell(value_209)
                _stmt_stack[-1].append(value_210)
                value_211 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsTypeof_132606____0bac68399c(state, value_210)
                value_212 = value_211
                value_213 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_212,))
                _stmt_stack[-1].append(value_213)
                value_214 = _Cell(value_213)
                _stmt_stack[-1].append(value_214)
                value_215 = "boolean"
                value_216 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_215,))
                _stmt_stack[-1].append(value_216)
                value_217 = _Cell(value_216)
                _stmt_stack[-1].append(value_217)
                value_218 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_214, value_217)
                value_219 = value_218
                value_220 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_219,))
                _stmt_stack[-1].append(value_220)
                value_221 = _Cell(value_220)
                _stmt_stack[-1].append(value_221)
                value_222 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_221)
                if value_222:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_223 = local_t2p_l1504_5bcf5dec1c_1.get()
                                local_t2p_l1528_573427bb05_223 = value_223
                                _roots.scopes[-1].append(local_t2p_l1528_573427bb05_223)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_225 = local_t2p_l1528_573427bb05_223
                                value_226 = _Cell(value_225)
                                _stmt_stack[-1].append(value_226)
                                value_227 = "setUseStrictShallowCopy"
                                value_228 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_227,))
                                _stmt_stack[-1].append(value_228)
                                value_229 = _Cell(value_228)
                                _stmt_stack[-1].append(value_229)
                                value_230 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_226, value_229)
                                _stmt_stack[-1].append(value_230)
                                local_t2p_l1529_2cdfe32e2a_230 = value_230
                                _roots.scopes[-1].append(local_t2p_l1529_2cdfe32e2a_230)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_232 = local_t2p_l1528_573427bb05_223
                                value_233 = _Cell(value_232)
                                _stmt_stack[-1].append(value_233)
                                value_234 = local_t2p_l1529_2cdfe32e2a_230
                                value_235 = _Cell(value_234)
                                _stmt_stack[-1].append(value_235)
                                value_236 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_233, value_235)
                                _stmt_stack[-1].append(value_236)
                                local_t2p_l1530_bff00b1b89_236 = value_236
                                _roots.scopes[-1].append(local_t2p_l1530_bff00b1b89_236)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_238 = local_t2p_l1530_bff00b1b89_236
                            value_239 = _Cell(value_238)
                            _stmt_stack[-1].append(value_239)
                            value_240 = local_t2p_l1528_573427bb05_223
                            value_241 = _Cell(value_240)
                            _stmt_stack[-1].append(value_241)
                            value_242 = local_t2p_l1529_2cdfe32e2a_230
                            value_243 = _Cell(value_242)
                            _stmt_stack[-1].append(value_243)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_244 = local_t2p_l1505_d5ef840ef8_2.get()
                                    _stmt_stack[-1].append(value_244)
                                    value_245 = _Cell(value_244)
                                    _stmt_stack[-1].append(value_245)
                                    value_246 = _Cell("useStrictShallowCopy")
                                    _stmt_stack[-1].append(value_246)
                                    value_247 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_245, value_246)
                                    _stmt_stack[-1].append(value_247)
                                    value_248 = _Cell(value_247)
                                    _stmt_stack[-1].append(value_248)
                                    value_249 = _roots.keep(_Vector([value_248], 1))
                                    local_t2p_l1531_b5bcb4915c_249 = _roots.bind(_Cell(value_249))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_251 = _roots.keep(local_t2p_l1531_b5bcb4915c_249)
                                value_252 = value_251
                            value_253 = _Cell(value_252)
                            _stmt_stack[-1].append(value_253)
                            value_254 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_239, value_241, value_243, value_253)
                            _stmt_stack[-1].append(value_254)
                            value_255 = value_254
                    except (_Return, _Thrown) as _stmt_error:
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
                    try:
                        value_256 = local_t2p_l1505_d5ef840ef8_2.get()
                        local_t2p_l1532_3de3f6f628_256 = value_256
                        _roots.scopes[-1].append(local_t2p_l1532_3de3f6f628_256)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_258 = local_t2p_l1532_3de3f6f628_256
                    value_259 = value_258.tag
                    value_260 = value_259 == 0
                    value_261 = value_260
                    if not value_260:
                        value_262 = local_t2p_l1532_3de3f6f628_256
                        value_263 = value_262.tag
                        value_264 = value_263 == 1
                        value_261 = value_264
                    if value_261:
                        value_266 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_266)
                        value_265 = value_266
                    else:
                        value_267 = local_t2p_l1532_3de3f6f628_256
                        value_268 = _Cell(value_267)
                        _stmt_stack[-1].append(value_268)
                        value_269 = _Cell("useStrictIteration")
                        _stmt_stack[-1].append(value_269)
                        value_270 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_268, value_269)
                        _stmt_stack[-1].append(value_270)
                        value_265 = value_270
                    value_271 = _roots.keep(value_265)
                value_272 = _Cell(value_271)
                _stmt_stack[-1].append(value_272)
                value_273 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsTypeof_132606____0bac68399c(state, value_272)
                value_274 = value_273
                value_275 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_274,))
                _stmt_stack[-1].append(value_275)
                value_276 = _Cell(value_275)
                _stmt_stack[-1].append(value_276)
                value_277 = "boolean"
                value_278 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_277,))
                _stmt_stack[-1].append(value_278)
                value_279 = _Cell(value_278)
                _stmt_stack[-1].append(value_279)
                value_280 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_276, value_279)
                value_281 = value_280
                value_282 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_281,))
                _stmt_stack[-1].append(value_282)
                value_283 = _Cell(value_282)
                _stmt_stack[-1].append(value_283)
                value_284 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_283)
                if value_284:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_285 = local_t2p_l1504_5bcf5dec1c_1.get()
                                local_t2p_l1533_4e7cc570f9_285 = value_285
                                _roots.scopes[-1].append(local_t2p_l1533_4e7cc570f9_285)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_287 = local_t2p_l1533_4e7cc570f9_285
                                value_288 = _Cell(value_287)
                                _stmt_stack[-1].append(value_288)
                                value_289 = "setUseStrictIteration"
                                value_290 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_289,))
                                _stmt_stack[-1].append(value_290)
                                value_291 = _Cell(value_290)
                                _stmt_stack[-1].append(value_291)
                                value_292 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_288, value_291)
                                _stmt_stack[-1].append(value_292)
                                local_t2p_l1534_2f0126af09_292 = value_292
                                _roots.scopes[-1].append(local_t2p_l1534_2f0126af09_292)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_294 = local_t2p_l1533_4e7cc570f9_285
                                value_295 = _Cell(value_294)
                                _stmt_stack[-1].append(value_295)
                                value_296 = local_t2p_l1534_2f0126af09_292
                                value_297 = _Cell(value_296)
                                _stmt_stack[-1].append(value_297)
                                value_298 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_295, value_297)
                                _stmt_stack[-1].append(value_298)
                                local_t2p_l1535_5856fc5108_298 = value_298
                                _roots.scopes[-1].append(local_t2p_l1535_5856fc5108_298)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_300 = local_t2p_l1535_5856fc5108_298
                            value_301 = _Cell(value_300)
                            _stmt_stack[-1].append(value_301)
                            value_302 = local_t2p_l1533_4e7cc570f9_285
                            value_303 = _Cell(value_302)
                            _stmt_stack[-1].append(value_303)
                            value_304 = local_t2p_l1534_2f0126af09_292
                            value_305 = _Cell(value_304)
                            _stmt_stack[-1].append(value_305)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_306 = local_t2p_l1505_d5ef840ef8_2.get()
                                    _stmt_stack[-1].append(value_306)
                                    value_307 = _Cell(value_306)
                                    _stmt_stack[-1].append(value_307)
                                    value_308 = _Cell("useStrictIteration")
                                    _stmt_stack[-1].append(value_308)
                                    value_309 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_307, value_308)
                                    _stmt_stack[-1].append(value_309)
                                    value_310 = _Cell(value_309)
                                    _stmt_stack[-1].append(value_310)
                                    value_311 = _roots.keep(_Vector([value_310], 1))
                                    local_t2p_l1536_d8bb7059b9_311 = _roots.bind(_Cell(value_311))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_313 = _roots.keep(local_t2p_l1536_d8bb7059b9_311)
                                value_314 = value_313
                            value_315 = _Cell(value_314)
                            _stmt_stack[-1].append(value_315)
                            value_316 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_301, value_303, value_305, value_315)
                            _stmt_stack[-1].append(value_316)
                            value_317 = value_316
                    except (_Return, _Thrown) as _stmt_error:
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
                value_318 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_318)
                return value_318
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_dacdd95ac0 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_dacdd95ac0(state, local_t2p_l1583_a645ce4491_0, local_t2p_l1584_dc044e874b_1, local_t2p_l1585_321631bf4c_2, local_t2p_l1586_768e866e13_3, local_t2p_l1587_003c71ccc2_4, local_t2p_l1588_00f54d98b5_5, local_t2p_l1589_cb5f17c588_6):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_dacdd95ac0"
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_dacdd95ac0, unit_96befe66df6e, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_dacdd95ac0:
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_9 as unit_96befe66df6e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_dacdd95ac0 = True
    with state._heap.frame(state, (local_t2p_l1583_a645ce4491_0, local_t2p_l1584_dc044e874b_1, local_t2p_l1585_321631bf4c_2, local_t2p_l1586_768e866e13_3, local_t2p_l1587_003c71ccc2_4, local_t2p_l1588_00f54d98b5_5, local_t2p_l1589_cb5f17c588_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l1583_a645ce4491_0.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l1584_dc044e874b_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l1585_321631bf4c_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l1589_cb5f17c588_6.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l1586_768e866e13_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l1587_003c71ccc2_4.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l1588_00f54d98b5_5.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l1589_cb5f17c588_6.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(0.0)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_23, value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = local_t2p_l1589_cb5f17c588_6.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(1.0)
                _stmt_stack[-1].append(value_29)
                value_30 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_28, value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = local_t2p_l1589_cb5f17c588_6.get()
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(2.0)
                _stmt_stack[-1].append(value_34)
                value_35 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_33, value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = local_t2p_l1589_cb5f17c588_6.get()
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell(3.0)
                _stmt_stack[-1].append(value_39)
                value_40 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_38, value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = _Cell(value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = unit_96befe66df6e.fn____npm_cache_packages_77ff974cddf37ce0f2_31b07529b0(state, value_9, value_11, value_13, value_15, value_17, value_19, value_21, value_26, value_31, value_36, value_41)
                _stmt_stack[-1].append(value_42)
                _roots.operands[0].append(value_42)
                return value_42
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_7a1adec42f = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_7a1adec42f(state, local_t2p_l2021_6c11494aa6_0, local_t2p_l2022_abd7266ad3_1, local_t2p_l2023_216a383f8e_2, local_t2p_l2024_1b5c157ef9_3, local_t2p_l2025_8c86e5e9eb_4, local_t2p_l2026_c3ce8ca4e1_5, local_t2p_l2027_7b6740b37e_6, local_t2p_l2028_c3e23506d4_7, local_t2p_l2029_00806345f5_8):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_7a1adec42f"
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_7a1adec42f, unit_29c5323b51b8, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_7a1adec42f:
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_6 as unit_29c5323b51b8
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_7a1adec42f = True
    with state._heap.frame(state, (local_t2p_l2021_6c11494aa6_0, local_t2p_l2022_abd7266ad3_1, local_t2p_l2023_216a383f8e_2, local_t2p_l2024_1b5c157ef9_3, local_t2p_l2025_8c86e5e9eb_4, local_t2p_l2026_c3ce8ca4e1_5, local_t2p_l2027_7b6740b37e_6, local_t2p_l2028_c3e23506d4_7, local_t2p_l2029_00806345f5_8,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_10 = local_t2p_l2021_6c11494aa6_0.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l2022_abd7266ad3_1.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l2023_216a383f8e_2.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l2024_1b5c157ef9_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l2025_8c86e5e9eb_4.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l2029_00806345f5_8.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l2026_c3ce8ca4e1_5.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l2027_7b6740b37e_6.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l2028_c3e23506d4_7.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = local_t2p_l2029_00806345f5_8.get()
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(0.0)
                _stmt_stack[-1].append(value_30)
                value_31 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_29, value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = local_t2p_l2029_00806345f5_8.get()
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(1.0)
                _stmt_stack[-1].append(value_35)
                value_36 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_34, value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell(value_36)
                _stmt_stack[-1].append(value_37)
                value_38 = unit_29c5323b51b8.fn____npm_cache_packages_77ff974cddf37ce0f2_c95c53c13e(state, value_11, value_13, value_15, value_17, value_19, value_21, value_23, value_25, value_27, value_32, value_37)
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
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_d9f0534759 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_d9f0534759(state, local_t2p_l2053_417bc2a860_0, local_t2p_l2054_6957ba8b43_1, local_t2p_l2055_903339b70d_2, local_t2p_l2056_5152425bb9_3, local_t2p_l2057_144e9cf091_4, local_t2p_l2058_19d22b17ee_5):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_d9f0534759"
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_d9f0534759, unit_014911dcc996, unit_232313f05355, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_76991e6ba1af, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_de913ad79b15, unit_e2be5241c219, unit_eb829ee37b31, unit_f27a6b9cd6f7, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_d9f0534759:
        from pcc_npm_immer.units.dist import immer_de4d652390 as unit_014911dcc996
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_4 as unit_76991e6ba1af
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_1 as unit_de913ad79b15
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_e as unit_e2be5241c219
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_d9f0534759 = True
    with state._heap.frame(state, (local_t2p_l2053_417bc2a860_0, local_t2p_l2054_6957ba8b43_1, local_t2p_l2055_903339b70d_2, local_t2p_l2056_5152425bb9_3, local_t2p_l2057_144e9cf091_4, local_t2p_l2058_19d22b17ee_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = _Cell("cloned")
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(False)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_7, value_8)
                _stmt_stack[-1].append(value_9)
                local_t2p_l2059_8a28fed5bd_9 = _roots.bind(_Cell(value_9))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_11 = _Cell("___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:2362")
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell("isDraftable")
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(1.0)
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell("")
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(True)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(True)
                _stmt_stack[-1].append(value_16)
                def value_17():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_76991e6ba1af.fn____npm_cache_packages_77ff974cddf37ce0f2_2067e6d6cd(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_17()
                    return _Function(unit_76991e6ba1af.fn____npm_cache_packages_77ff974cddf37ce0f2_2067e6d6cd, invoke, clone, state._function_code(unit_76991e6ba1af.fn____npm_cache_packages_77ff974cddf37ce0f2_2067e6d6cd), (state, ))
                value_18 = _roots.keep(value_17())
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_11, value_12, value_13, value_14, value_15, value_16, value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                with _roots.heap.scope_context:
                    try:
                        value_24 = local_t2p_l2058_19d22b17ee_5.get()
                        value_25 = _Cell(value_24)
                        value_26 = _Vector([value_25], 1)
                        local_t2p_l2060_27627d0809_26 = _roots.bind(_Cell(value_26))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_28 = _roots.keep(local_t2p_l2060_27627d0809_26)
                    value_29 = value_28
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell("isDraftable")
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(True)
                _stmt_stack[-1].append(value_32)
                value_33 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_21, value_23, value_30, value_31, value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_34)
                value_36 = not (value_35)
                value_37 = value_36
                value_38 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_37,))
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_39)
                if value_40:
                    try:
                        value_41 = local_t2p_l2058_19d22b17ee_5.get()
                        _roots.operands[0].append(value_41)
                        return value_41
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
                        value_42 = _Cell("Array")
                        _stmt_stack[-1].append(value_42)
                        value_43 = _Cell(True)
                        _stmt_stack[-1].append(value_43)
                        value_44 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_42, value_43)
                        _stmt_stack[-1].append(value_44)
                        local_t2p_l2061_8bd6a5e5f5_44 = value_44
                        _roots.scopes[-1].append(local_t2p_l2061_8bd6a5e5f5_44)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_46 = local_t2p_l2061_8bd6a5e5f5_44
                        value_47 = _Cell(value_46)
                        _stmt_stack[-1].append(value_47)
                        value_48 = "isArray"
                        value_49 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_48,))
                        _stmt_stack[-1].append(value_49)
                        value_50 = _Cell(value_49)
                        _stmt_stack[-1].append(value_50)
                        value_51 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_47, value_50)
                        _stmt_stack[-1].append(value_51)
                        local_t2p_l2062_97c7cb64ef_51 = value_51
                        _roots.scopes[-1].append(local_t2p_l2062_97c7cb64ef_51)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_53 = local_t2p_l2061_8bd6a5e5f5_44
                        value_54 = _Cell(value_53)
                        _stmt_stack[-1].append(value_54)
                        value_55 = local_t2p_l2062_97c7cb64ef_51
                        value_56 = _Cell(value_55)
                        _stmt_stack[-1].append(value_56)
                        value_57 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_54, value_56)
                        _stmt_stack[-1].append(value_57)
                        local_t2p_l2063_eb7db15486_57 = value_57
                        _roots.scopes[-1].append(local_t2p_l2063_eb7db15486_57)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_59 = local_t2p_l2063_eb7db15486_57
                    value_60 = _Cell(value_59)
                    _stmt_stack[-1].append(value_60)
                    value_61 = local_t2p_l2061_8bd6a5e5f5_44
                    value_62 = _Cell(value_61)
                    _stmt_stack[-1].append(value_62)
                    value_63 = local_t2p_l2062_97c7cb64ef_51
                    value_64 = _Cell(value_63)
                    _stmt_stack[-1].append(value_64)
                    with _roots.heap.scope_context:
                        try:
                            value_65 = local_t2p_l2058_19d22b17ee_5.get()
                            value_66 = _Cell(value_65)
                            value_67 = _Vector([value_66], 1)
                            local_t2p_l2064_4787004fb5_67 = _roots.bind(_Cell(value_67))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_69 = _roots.keep(local_t2p_l2064_4787004fb5_67)
                        value_70 = value_69
                    value_71 = _Cell(value_70)
                    _stmt_stack[-1].append(value_71)
                    value_72 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_60, value_62, value_64, value_71)
                    _stmt_stack[-1].append(value_72)
                    value_73 = value_72
                value_74 = _Cell(value_73)
                _stmt_stack[-1].append(value_74)
                value_75 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_74)
                if value_75:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_76 = local_t2p_l2058_19d22b17ee_5.get()
                                local_t2p_l2065_f818bd569b_76 = value_76
                                _roots.scopes[-1].append(local_t2p_l2065_f818bd569b_76)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_78 = local_t2p_l2065_f818bd569b_76
                                value_79 = _Cell(value_78)
                                _stmt_stack[-1].append(value_79)
                                value_80 = "map"
                                value_81 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_80,))
                                _stmt_stack[-1].append(value_81)
                                value_82 = _Cell(value_81)
                                _stmt_stack[-1].append(value_82)
                                value_83 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_79, value_82)
                                _stmt_stack[-1].append(value_83)
                                local_t2p_l2066_d5a66c5a64_83 = value_83
                                _roots.scopes[-1].append(local_t2p_l2066_d5a66c5a64_83)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_85 = local_t2p_l2065_f818bd569b_76
                                value_86 = _Cell(value_85)
                                _stmt_stack[-1].append(value_86)
                                value_87 = local_t2p_l2066_d5a66c5a64_83
                                value_88 = _Cell(value_87)
                                _stmt_stack[-1].append(value_88)
                                value_89 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_86, value_88)
                                _stmt_stack[-1].append(value_89)
                                local_t2p_l2067_d8eca857ac_89 = value_89
                                _roots.scopes[-1].append(local_t2p_l2067_d8eca857ac_89)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_91 = local_t2p_l2067_d8eca857ac_89
                            value_92 = _Cell(value_91)
                            _stmt_stack[-1].append(value_92)
                            value_93 = local_t2p_l2065_f818bd569b_76
                            value_94 = _Cell(value_93)
                            _stmt_stack[-1].append(value_94)
                            value_95 = local_t2p_l2066_d5a66c5a64_83
                            value_96 = _Cell(value_95)
                            _stmt_stack[-1].append(value_96)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_97 = local_t2p_l2053_417bc2a860_0.get()
                                    _stmt_stack[-1].append(value_97)
                                    value_98 = _Cell(value_97)
                                    _stmt_stack[-1].append(value_98)
                                    value_99 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_98)
                                    _stmt_stack[-1].append(value_99)
                                    value_100 = _Cell(value_99)
                                    _stmt_stack[-1].append(value_100)
                                    value_101 = _roots.keep(_Vector([value_100], 1))
                                    local_t2p_l2068_5377bab668_101 = _roots.bind(_Cell(value_101))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_103 = _roots.keep(local_t2p_l2068_5377bab668_101)
                                value_104 = value_103
                            value_105 = _Cell(value_104)
                            _stmt_stack[-1].append(value_105)
                            value_106 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_92, value_94, value_96, value_105)
                            _stmt_stack[-1].append(value_106)
                            value_107 = value_106
                        _roots.operands[0].append(value_107)
                        return value_107
                    except (_Return, _Thrown) as _stmt_error:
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
                value_108 = _Cell("___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:4529")
                _stmt_stack[-1].append(value_108)
                value_109 = _Cell("isMap")
                _stmt_stack[-1].append(value_109)
                value_110 = _Cell(1.0)
                _stmt_stack[-1].append(value_110)
                value_111 = _Cell("")
                _stmt_stack[-1].append(value_111)
                value_112 = _Cell(True)
                _stmt_stack[-1].append(value_112)
                value_113 = _Cell(True)
                _stmt_stack[-1].append(value_113)
                def value_114():
                    def invoke(argument0, argument1, argument2, argument3):
                        return fn____npm_cache_packages_77ff974cddf37ce0f2_621b852293(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_114()
                    return _Function(fn____npm_cache_packages_77ff974cddf37ce0f2_621b852293, invoke, clone, state._function_code(fn____npm_cache_packages_77ff974cddf37ce0f2_621b852293), (state, ))
                value_115 = _roots.keep(value_114())
                value_116 = _Cell(value_115)
                _stmt_stack[-1].append(value_116)
                value_117 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_108, value_109, value_110, value_111, value_112, value_113, value_116)
                _stmt_stack[-1].append(value_117)
                value_118 = _Cell(value_117)
                _stmt_stack[-1].append(value_118)
                value_119 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_119)
                value_120 = _Cell(value_119)
                _stmt_stack[-1].append(value_120)
                with _roots.heap.scope_context:
                    try:
                        value_121 = local_t2p_l2058_19d22b17ee_5.get()
                        value_122 = _Cell(value_121)
                        value_123 = _Vector([value_122], 1)
                        local_t2p_l2069_8a3b829e20_123 = _roots.bind(_Cell(value_123))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_125 = _roots.keep(local_t2p_l2069_8a3b829e20_123)
                    value_126 = value_125
                value_127 = _Cell(value_126)
                _stmt_stack[-1].append(value_127)
                value_128 = _Cell("isMap")
                _stmt_stack[-1].append(value_128)
                value_129 = _Cell(True)
                _stmt_stack[-1].append(value_129)
                value_130 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_118, value_120, value_127, value_128, value_129)
                _stmt_stack[-1].append(value_130)
                value_131 = _Cell(value_130)
                _stmt_stack[-1].append(value_131)
                value_132 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_131)
                if value_132:
                    with _roots.heap.statement_context:
                        value_133 = _Cell("Map")
                        _stmt_stack[-1].append(value_133)
                        value_134 = _Cell(True)
                        _stmt_stack[-1].append(value_134)
                        value_135 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_133, value_134)
                        _stmt_stack[-1].append(value_135)
                        value_136 = _Cell(value_135)
                        _stmt_stack[-1].append(value_136)
                        with _roots.heap.scope_context:
                            with _roots.heap.statement_context:
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        def value_137():
                                            with _roots.heap.scope_context:
                                                _stmt_stack.append([])
                                                try:
                                                    value_138 = _Cell("Array")
                                                    _stmt_stack[-1].append(value_138)
                                                    value_139 = _Cell(True)
                                                    _stmt_stack[-1].append(value_139)
                                                    value_140 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_138, value_139)
                                                    _stmt_stack[-1].append(value_140)
                                                    local_t2p_l2070_dfad6d69bb_140 = value_140
                                                    _roots.scopes[-1].append(local_t2p_l2070_dfad6d69bb_140)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                _stmt_stack.append([])
                                                try:
                                                    value_142 = local_t2p_l2070_dfad6d69bb_140
                                                    value_143 = _Cell(value_142)
                                                    _stmt_stack[-1].append(value_143)
                                                    value_144 = "from"
                                                    value_145 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_144,))
                                                    _stmt_stack[-1].append(value_145)
                                                    value_146 = _Cell(value_145)
                                                    _stmt_stack[-1].append(value_146)
                                                    value_147 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_143, value_146)
                                                    _stmt_stack[-1].append(value_147)
                                                    local_t2p_l2071_b6da5a1728_147 = value_147
                                                    _roots.scopes[-1].append(local_t2p_l2071_b6da5a1728_147)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                _stmt_stack.append([])
                                                try:
                                                    value_149 = local_t2p_l2070_dfad6d69bb_140
                                                    value_150 = _Cell(value_149)
                                                    _stmt_stack[-1].append(value_150)
                                                    value_151 = local_t2p_l2071_b6da5a1728_147
                                                    value_152 = _Cell(value_151)
                                                    _stmt_stack[-1].append(value_152)
                                                    value_153 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_150, value_152)
                                                    _stmt_stack[-1].append(value_153)
                                                    local_t2p_l2072_1a51a01082_153 = value_153
                                                    _roots.scopes[-1].append(local_t2p_l2072_1a51a01082_153)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_155 = local_t2p_l2072_1a51a01082_153
                                                value_156 = _Cell(value_155)
                                                _stmt_stack[-1].append(value_156)
                                                value_157 = local_t2p_l2070_dfad6d69bb_140
                                                value_158 = _Cell(value_157)
                                                _stmt_stack[-1].append(value_158)
                                                value_159 = local_t2p_l2071_b6da5a1728_147
                                                value_160 = _Cell(value_159)
                                                _stmt_stack[-1].append(value_160)
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        with _roots.heap.scope_context:
                                                            try:
                                                                value_161 = local_t2p_l2058_19d22b17ee_5.get()
                                                                local_t2p_l2073_d9ae32f1cd_161 = value_161
                                                                _roots.scopes[-1].append(local_t2p_l2073_d9ae32f1cd_161)
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            with _roots.heap.statement_context:
                                                                value_163 = local_t2p_l2073_d9ae32f1cd_161
                                                                value_164 = _Cell(value_163)
                                                                _stmt_stack[-1].append(value_164)
                                                                value_165 = "entries"
                                                                value_166 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_165,))
                                                                _stmt_stack[-1].append(value_166)
                                                                value_167 = _Cell(value_166)
                                                                _stmt_stack[-1].append(value_167)
                                                                value_168 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_164, value_167)
                                                                _stmt_stack[-1].append(value_168)
                                                                local_t2p_l2074_aa09c032c7_168 = value_168
                                                                _roots.scopes[-1].append(local_t2p_l2074_aa09c032c7_168)
                                                            with _roots.heap.statement_context:
                                                                value_170 = local_t2p_l2073_d9ae32f1cd_161
                                                                value_171 = _Cell(value_170)
                                                                _stmt_stack[-1].append(value_171)
                                                                value_172 = local_t2p_l2074_aa09c032c7_168
                                                                value_173 = _Cell(value_172)
                                                                _stmt_stack[-1].append(value_173)
                                                                value_174 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_171, value_173)
                                                                _stmt_stack[-1].append(value_174)
                                                                local_t2p_l2075_a1551d4a7a_174 = value_174
                                                                _roots.scopes[-1].append(local_t2p_l2075_a1551d4a7a_174)
                                                            value_176 = local_t2p_l2075_a1551d4a7a_174
                                                            value_177 = _Cell(value_176)
                                                            _stmt_stack[-1].append(value_177)
                                                            value_178 = local_t2p_l2073_d9ae32f1cd_161
                                                            value_179 = _Cell(value_178)
                                                            _stmt_stack[-1].append(value_179)
                                                            value_180 = local_t2p_l2074_aa09c032c7_168
                                                            value_181 = _Cell(value_180)
                                                            _stmt_stack[-1].append(value_181)
                                                            with _roots.heap.scope_context:
                                                                try:
                                                                    value_182 = _Vector([], 0)
                                                                    local_t2p_l2076_9111a9729a_182 = _roots.bind(_Cell(value_182))
                                                                finally:
                                                                    if _stmt_heap.tables:
                                                                        _stmt_heap.work += 1
                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                            _stmt_heap.collect()
                                                                value_184 = _roots.keep(local_t2p_l2076_9111a9729a_182)
                                                                value_185 = value_184
                                                            value_186 = _Cell(value_185)
                                                            _stmt_stack[-1].append(value_186)
                                                            value_187 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_177, value_179, value_181, value_186)
                                                            _stmt_stack[-1].append(value_187)
                                                            value_188 = value_187
                                                        value_189 = _Cell(value_188)
                                                        _stmt_stack[-1].append(value_189)
                                                        value_190 = _roots.keep(_Vector([value_189], 1))
                                                        local_t2p_l2077_098d73c45b_190 = _roots.bind(_Cell(value_190))
                                                    value_192 = _roots.keep(local_t2p_l2077_098d73c45b_190)
                                                    value_193 = value_192
                                                value_194 = _Cell(value_193)
                                                _stmt_stack[-1].append(value_194)
                                                value_195 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_156, value_158, value_160, value_194)
                                                _stmt_stack[-1].append(value_195)
                                                value_196 = value_195
                                            return value_196
                                        value_197 = _roots.keep(value_137())
                                        local_t2p_l2078_8b5896a18e_197 = value_197
                                        _roots.scopes[-1].append(local_t2p_l2078_8b5896a18e_197)
                                    _stmt_stack.append([])
                                    try:
                                        value_199 = local_t2p_l2078_8b5896a18e_197
                                        value_200 = _Cell(value_199)
                                        _stmt_stack[-1].append(value_200)
                                        value_201 = "map"
                                        value_202 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_201,))
                                        _stmt_stack[-1].append(value_202)
                                        value_203 = _Cell(value_202)
                                        _stmt_stack[-1].append(value_203)
                                        value_204 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_200, value_203)
                                        _stmt_stack[-1].append(value_204)
                                        local_t2p_l2079_8512047026_204 = value_204
                                        _roots.scopes[-1].append(local_t2p_l2079_8512047026_204)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_206 = local_t2p_l2078_8b5896a18e_197
                                        value_207 = _Cell(value_206)
                                        _stmt_stack[-1].append(value_207)
                                        value_208 = local_t2p_l2079_8512047026_204
                                        value_209 = _Cell(value_208)
                                        _stmt_stack[-1].append(value_209)
                                        value_210 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_207, value_209)
                                        _stmt_stack[-1].append(value_210)
                                        local_t2p_l2080_34b6c3a29c_210 = value_210
                                        _roots.scopes[-1].append(local_t2p_l2080_34b6c3a29c_210)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_212 = local_t2p_l2080_34b6c3a29c_210
                                    value_213 = _Cell(value_212)
                                    _stmt_stack[-1].append(value_213)
                                    value_214 = local_t2p_l2078_8b5896a18e_197
                                    value_215 = _Cell(value_214)
                                    _stmt_stack[-1].append(value_215)
                                    value_216 = local_t2p_l2079_8512047026_204
                                    value_217 = _Cell(value_216)
                                    _stmt_stack[-1].append(value_217)
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_218 = _Cell("")
                                            _stmt_stack[-1].append(value_218)
                                            value_219 = _Cell(1.0)
                                            _stmt_stack[-1].append(value_219)
                                            value_220 = _Cell("")
                                            _stmt_stack[-1].append(value_220)
                                            value_221 = _Cell(False)
                                            _stmt_stack[-1].append(value_221)
                                            value_222 = _Cell(True)
                                            _stmt_stack[-1].append(value_222)
                                            value_223 = local_t2p_l2053_417bc2a860_0.get()
                                            _stmt_stack[-1].append(value_223)
                                            value_224 = _Cell(value_223)
                                            _stmt_stack[-1].append(value_224)
                                            def value_225(capture0):
                                                def invoke(argument1, argument2, argument3, argument4):
                                                    return unit_de913ad79b15.fn____npm_cache_packages_77ff974cddf37ce0f2_4bf965a383(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                                def clone():
                                                    value_226 = capture0.get()
                                                    value_227 = _Cell(value_226)
                                                    return value_225(value_227)
                                                return _Function(unit_de913ad79b15.fn____npm_cache_packages_77ff974cddf37ce0f2_4bf965a383, invoke, clone, state._function_code(unit_de913ad79b15.fn____npm_cache_packages_77ff974cddf37ce0f2_4bf965a383), (state, capture0,))
                                            value_228 = _roots.keep(value_225(value_224))
                                            value_229 = _Cell(value_228)
                                            _stmt_stack[-1].append(value_229)
                                            value_230 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_218, value_219, value_220, value_221, value_222, value_229)
                                            _stmt_stack[-1].append(value_230)
                                            value_231 = _Cell(value_230)
                                            _stmt_stack[-1].append(value_231)
                                            value_232 = _roots.keep(_Vector([value_231], 1))
                                            local_t2p_l2081_91e746e817_232 = _roots.bind(_Cell(value_232))
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_234 = _roots.keep(local_t2p_l2081_91e746e817_232)
                                        value_235 = value_234
                                    value_236 = _Cell(value_235)
                                    _stmt_stack[-1].append(value_236)
                                    value_237 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_213, value_215, value_217, value_236)
                                    _stmt_stack[-1].append(value_237)
                                    value_238 = value_237
                                value_239 = _Cell(value_238)
                                _stmt_stack[-1].append(value_239)
                                value_240 = _roots.keep(_Vector([value_239], 1))
                                local_t2p_l2082_b133ec412f_240 = _roots.bind(_Cell(value_240))
                            value_242 = _roots.keep(local_t2p_l2082_b133ec412f_240)
                            value_243 = value_242
                        value_244 = _Cell(value_243)
                        _stmt_stack[-1].append(value_244)
                        value_245 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2(state, value_136, value_244)
                        _stmt_stack[-1].append(value_245)
                        _roots.operands[0].append(value_245)
                        return value_245
                else:
                    pass
            with _roots.heap.statement_context:
                value_246 = _Cell("___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:4588")
                _stmt_stack[-1].append(value_246)
                value_247 = _Cell("isSet")
                _stmt_stack[-1].append(value_247)
                value_248 = _Cell(1.0)
                _stmt_stack[-1].append(value_248)
                value_249 = _Cell("")
                _stmt_stack[-1].append(value_249)
                value_250 = _Cell(True)
                _stmt_stack[-1].append(value_250)
                value_251 = _Cell(True)
                _stmt_stack[-1].append(value_251)
                def value_252():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_de913ad79b15.fn____npm_cache_packages_77ff974cddf37ce0f2_1be8e487fc(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_252()
                    return _Function(unit_de913ad79b15.fn____npm_cache_packages_77ff974cddf37ce0f2_1be8e487fc, invoke, clone, state._function_code(unit_de913ad79b15.fn____npm_cache_packages_77ff974cddf37ce0f2_1be8e487fc), (state, ))
                value_253 = _roots.keep(value_252())
                value_254 = _Cell(value_253)
                _stmt_stack[-1].append(value_254)
                value_255 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_246, value_247, value_248, value_249, value_250, value_251, value_254)
                _stmt_stack[-1].append(value_255)
                value_256 = _Cell(value_255)
                _stmt_stack[-1].append(value_256)
                value_257 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_257)
                value_258 = _Cell(value_257)
                _stmt_stack[-1].append(value_258)
                with _roots.heap.scope_context:
                    try:
                        value_259 = local_t2p_l2058_19d22b17ee_5.get()
                        value_260 = _Cell(value_259)
                        value_261 = _Vector([value_260], 1)
                        local_t2p_l2083_eb28528119_261 = _roots.bind(_Cell(value_261))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_263 = _roots.keep(local_t2p_l2083_eb28528119_261)
                    value_264 = value_263
                value_265 = _Cell(value_264)
                _stmt_stack[-1].append(value_265)
                value_266 = _Cell("isSet")
                _stmt_stack[-1].append(value_266)
                value_267 = _Cell(True)
                _stmt_stack[-1].append(value_267)
                value_268 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_256, value_258, value_265, value_266, value_267)
                _stmt_stack[-1].append(value_268)
                value_269 = _Cell(value_268)
                _stmt_stack[-1].append(value_269)
                value_270 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_269)
                if value_270:
                    with _roots.heap.statement_context:
                        value_271 = _Cell("Set")
                        _stmt_stack[-1].append(value_271)
                        value_272 = _Cell(True)
                        _stmt_stack[-1].append(value_272)
                        value_273 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_271, value_272)
                        _stmt_stack[-1].append(value_273)
                        value_274 = _Cell(value_273)
                        _stmt_stack[-1].append(value_274)
                        with _roots.heap.scope_context:
                            with _roots.heap.statement_context:
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        def value_275():
                                            with _roots.heap.scope_context:
                                                _stmt_stack.append([])
                                                try:
                                                    value_276 = _Cell("Array")
                                                    _stmt_stack[-1].append(value_276)
                                                    value_277 = _Cell(True)
                                                    _stmt_stack[-1].append(value_277)
                                                    value_278 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_276, value_277)
                                                    _stmt_stack[-1].append(value_278)
                                                    local_t2p_l2084_d8c24e59da_278 = value_278
                                                    _roots.scopes[-1].append(local_t2p_l2084_d8c24e59da_278)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                _stmt_stack.append([])
                                                try:
                                                    value_280 = local_t2p_l2084_d8c24e59da_278
                                                    value_281 = _Cell(value_280)
                                                    _stmt_stack[-1].append(value_281)
                                                    value_282 = "from"
                                                    value_283 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_282,))
                                                    _stmt_stack[-1].append(value_283)
                                                    value_284 = _Cell(value_283)
                                                    _stmt_stack[-1].append(value_284)
                                                    value_285 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_281, value_284)
                                                    _stmt_stack[-1].append(value_285)
                                                    local_t2p_l2085_1636a98ccb_285 = value_285
                                                    _roots.scopes[-1].append(local_t2p_l2085_1636a98ccb_285)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                _stmt_stack.append([])
                                                try:
                                                    value_287 = local_t2p_l2084_d8c24e59da_278
                                                    value_288 = _Cell(value_287)
                                                    _stmt_stack[-1].append(value_288)
                                                    value_289 = local_t2p_l2085_1636a98ccb_285
                                                    value_290 = _Cell(value_289)
                                                    _stmt_stack[-1].append(value_290)
                                                    value_291 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_288, value_290)
                                                    _stmt_stack[-1].append(value_291)
                                                    local_t2p_l2086_1afdb1e639_291 = value_291
                                                    _roots.scopes[-1].append(local_t2p_l2086_1afdb1e639_291)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_293 = local_t2p_l2086_1afdb1e639_291
                                                value_294 = _Cell(value_293)
                                                _stmt_stack[-1].append(value_294)
                                                value_295 = local_t2p_l2084_d8c24e59da_278
                                                value_296 = _Cell(value_295)
                                                _stmt_stack[-1].append(value_296)
                                                value_297 = local_t2p_l2085_1636a98ccb_285
                                                value_298 = _Cell(value_297)
                                                _stmt_stack[-1].append(value_298)
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_299 = local_t2p_l2058_19d22b17ee_5.get()
                                                        value_300 = _Cell(value_299)
                                                        value_301 = _Vector([value_300], 1)
                                                        local_t2p_l2087_7ab6240dc0_301 = _roots.bind(_Cell(value_301))
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    value_303 = _roots.keep(local_t2p_l2087_7ab6240dc0_301)
                                                    value_304 = value_303
                                                value_305 = _Cell(value_304)
                                                _stmt_stack[-1].append(value_305)
                                                value_306 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_294, value_296, value_298, value_305)
                                                _stmt_stack[-1].append(value_306)
                                                value_307 = value_306
                                            return value_307
                                        value_308 = _roots.keep(value_275())
                                        local_t2p_l2088_c9c74dd12a_308 = value_308
                                        _roots.scopes[-1].append(local_t2p_l2088_c9c74dd12a_308)
                                    _stmt_stack.append([])
                                    try:
                                        value_310 = local_t2p_l2088_c9c74dd12a_308
                                        value_311 = _Cell(value_310)
                                        _stmt_stack[-1].append(value_311)
                                        value_312 = "map"
                                        value_313 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_312,))
                                        _stmt_stack[-1].append(value_313)
                                        value_314 = _Cell(value_313)
                                        _stmt_stack[-1].append(value_314)
                                        value_315 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_311, value_314)
                                        _stmt_stack[-1].append(value_315)
                                        local_t2p_l2089_45b0b1a2e8_315 = value_315
                                        _roots.scopes[-1].append(local_t2p_l2089_45b0b1a2e8_315)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_317 = local_t2p_l2088_c9c74dd12a_308
                                        value_318 = _Cell(value_317)
                                        _stmt_stack[-1].append(value_318)
                                        value_319 = local_t2p_l2089_45b0b1a2e8_315
                                        value_320 = _Cell(value_319)
                                        _stmt_stack[-1].append(value_320)
                                        value_321 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_318, value_320)
                                        _stmt_stack[-1].append(value_321)
                                        local_t2p_l2090_40d09093cb_321 = value_321
                                        _roots.scopes[-1].append(local_t2p_l2090_40d09093cb_321)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_323 = local_t2p_l2090_40d09093cb_321
                                    value_324 = _Cell(value_323)
                                    _stmt_stack[-1].append(value_324)
                                    value_325 = local_t2p_l2088_c9c74dd12a_308
                                    value_326 = _Cell(value_325)
                                    _stmt_stack[-1].append(value_326)
                                    value_327 = local_t2p_l2089_45b0b1a2e8_315
                                    value_328 = _Cell(value_327)
                                    _stmt_stack[-1].append(value_328)
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_329 = local_t2p_l2053_417bc2a860_0.get()
                                            _stmt_stack[-1].append(value_329)
                                            value_330 = _Cell(value_329)
                                            _stmt_stack[-1].append(value_330)
                                            value_331 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_330)
                                            _stmt_stack[-1].append(value_331)
                                            value_332 = _Cell(value_331)
                                            _stmt_stack[-1].append(value_332)
                                            value_333 = _roots.keep(_Vector([value_332], 1))
                                            local_t2p_l2091_43a546c83e_333 = _roots.bind(_Cell(value_333))
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_335 = _roots.keep(local_t2p_l2091_43a546c83e_333)
                                        value_336 = value_335
                                    value_337 = _Cell(value_336)
                                    _stmt_stack[-1].append(value_337)
                                    value_338 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_324, value_326, value_328, value_337)
                                    _stmt_stack[-1].append(value_338)
                                    value_339 = value_338
                                value_340 = _Cell(value_339)
                                _stmt_stack[-1].append(value_340)
                                value_341 = _roots.keep(_Vector([value_340], 1))
                                local_t2p_l2092_76ee652a21_341 = _roots.bind(_Cell(value_341))
                            value_343 = _roots.keep(local_t2p_l2092_76ee652a21_341)
                            value_344 = value_343
                        value_345 = _Cell(value_344)
                        _stmt_stack[-1].append(value_345)
                        value_346 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2(state, value_274, value_345)
                        _stmt_stack[-1].append(value_346)
                        _roots.operands[0].append(value_346)
                        return value_346
                else:
                    pass
            _stmt_stack.append([])
            try:
                value_347 = local_t2p_l2059_8a28fed5bd_9.get()
                _stmt_stack[-1].append(value_347)
                value_348 = _Cell(value_347)
                _stmt_stack[-1].append(value_348)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_349 = _Cell("Object")
                        _stmt_stack[-1].append(value_349)
                        value_350 = _Cell(True)
                        _stmt_stack[-1].append(value_350)
                        value_351 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_349, value_350)
                        _stmt_stack[-1].append(value_351)
                        local_t2p_l2093_ff2a4a20bf_351 = value_351
                        _roots.scopes[-1].append(local_t2p_l2093_ff2a4a20bf_351)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_353 = local_t2p_l2093_ff2a4a20bf_351
                        value_354 = _Cell(value_353)
                        _stmt_stack[-1].append(value_354)
                        value_355 = "create"
                        value_356 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_355,))
                        _stmt_stack[-1].append(value_356)
                        value_357 = _Cell(value_356)
                        _stmt_stack[-1].append(value_357)
                        value_358 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_354, value_357)
                        _stmt_stack[-1].append(value_358)
                        local_t2p_l2094_42c33c169c_358 = value_358
                        _roots.scopes[-1].append(local_t2p_l2094_42c33c169c_358)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_360 = local_t2p_l2093_ff2a4a20bf_351
                        value_361 = _Cell(value_360)
                        _stmt_stack[-1].append(value_361)
                        value_362 = local_t2p_l2094_42c33c169c_358
                        value_363 = _Cell(value_362)
                        _stmt_stack[-1].append(value_363)
                        value_364 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_361, value_363)
                        _stmt_stack[-1].append(value_364)
                        local_t2p_l2095_3d3e3e9249_364 = value_364
                        _roots.scopes[-1].append(local_t2p_l2095_3d3e3e9249_364)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_366 = local_t2p_l2095_3d3e3e9249_364
                    value_367 = _Cell(value_366)
                    _stmt_stack[-1].append(value_367)
                    value_368 = local_t2p_l2093_ff2a4a20bf_351
                    value_369 = _Cell(value_368)
                    _stmt_stack[-1].append(value_369)
                    value_370 = local_t2p_l2094_42c33c169c_358
                    value_371 = _Cell(value_370)
                    _stmt_stack[-1].append(value_371)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_372 = state.global____npm_cache_packages_77ff974cddf37ce0f2_08252c2175.get()
                            _stmt_stack[-1].append(value_372)
                            value_373 = _Cell(value_372)
                            _stmt_stack[-1].append(value_373)
                            value_374 = _Cell("getPrototypeOf")
                            _stmt_stack[-1].append(value_374)
                            value_375 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_373, value_374)
                            _stmt_stack[-1].append(value_375)
                            value_376 = _Cell(value_375)
                            _stmt_stack[-1].append(value_376)
                            value_377 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                            _stmt_stack[-1].append(value_377)
                            value_378 = _Cell(value_377)
                            _stmt_stack[-1].append(value_378)
                            with _roots.heap.scope_context:
                                try:
                                    value_379 = local_t2p_l2058_19d22b17ee_5.get()
                                    value_380 = _Cell(value_379)
                                    value_381 = _Vector([value_380], 1)
                                    local_t2p_l2096_4af9f99203_381 = _roots.bind(_Cell(value_381))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_383 = _roots.keep(local_t2p_l2096_4af9f99203_381)
                                value_384 = value_383
                            value_385 = _Cell(value_384)
                            _stmt_stack[-1].append(value_385)
                            value_386 = _Cell("getPrototypeOf")
                            _stmt_stack[-1].append(value_386)
                            value_387 = _Cell(True)
                            _stmt_stack[-1].append(value_387)
                            value_388 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_376, value_378, value_385, value_386, value_387)
                            _stmt_stack[-1].append(value_388)
                            value_389 = _Cell(value_388)
                            _stmt_stack[-1].append(value_389)
                            value_390 = _roots.keep(_Vector([value_389], 1))
                            local_t2p_l2097_bcef4ff140_390 = _roots.bind(_Cell(value_390))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_392 = _roots.keep(local_t2p_l2097_bcef4ff140_390)
                        value_393 = value_392
                    value_394 = _Cell(value_393)
                    _stmt_stack[-1].append(value_394)
                    value_395 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_367, value_369, value_371, value_394)
                    _stmt_stack[-1].append(value_395)
                    value_396 = value_395
                value_397 = _Cell(value_396)
                _stmt_stack[-1].append(value_397)
                value_398 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_348, value_397)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_399 = _Cell("key")
                        _stmt_stack[-1].append(value_399)
                        value_400 = _Cell(False)
                        _stmt_stack[-1].append(value_400)
                        value_401 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_399, value_400)
                        _stmt_stack[-1].append(value_401)
                        local_t2p_l2098_c450038df6_401 = value_401
                        _roots.scopes[-1].append(local_t2p_l2098_c450038df6_401)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_403 = local_t2p_l2058_19d22b17ee_5.get()
                        _stmt_stack[-1].append(value_403)
                        value_404 = _Cell(value_403)
                        _stmt_stack[-1].append(value_404)
                        value_405 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForInStart_311950____7261e1a6dc(state, value_404)
                        _stmt_stack[-1].append(value_405)
                        local_t2p_l2099_6c4d28240f_405 = value_405
                        _roots.scopes[-1].append(local_t2p_l2099_6c4d28240f_405)
                    except (_Return, _Thrown) as _stmt_error:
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
                                value_407 = local_t2p_l2099_6c4d28240f_405
                                value_408 = _Cell(value_407)
                                _stmt_stack[-1].append(value_408)
                                value_409 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsForInNext_315752____1ec244e5d4(state, value_408)
                                value_410 = value_409
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            if not value_410:
                                break
                            try:
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_411 = _Cell("key")
                                        _stmt_stack[-1].append(value_411)
                                        value_412 = _Cell(False)
                                        _stmt_stack[-1].append(value_412)
                                        value_413 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_411, value_412)
                                        _stmt_stack[-1].append(value_413)
                                        local_t2p_l2100_975617c521_413 = _roots.bind(_Cell(value_413))
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_415 = local_t2p_l2100_975617c521_413.get()
                                        _stmt_stack[-1].append(value_415)
                                        value_416 = _Cell(value_415)
                                        _stmt_stack[-1].append(value_416)
                                        value_417 = local_t2p_l2099_6c4d28240f_405
                                        value_418 = _Cell(value_417)
                                        _stmt_stack[-1].append(value_418)
                                        value_419 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForInValue_316328____8e4a295f0b(state, value_418)
                                        _stmt_stack[-1].append(value_419)
                                        value_420 = _Cell(value_419)
                                        _stmt_stack[-1].append(value_420)
                                        value_421 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_416, value_420)
                                    except (_Return, _Thrown) as _stmt_error:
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
                                        def value_422():
                                            with _roots.heap.scope_context:
                                                _stmt_stack.append([])
                                                try:
                                                    value_423 = local_t2p_l2059_8a28fed5bd_9.get()
                                                    _stmt_stack[-1].append(value_423)
                                                    value_424 = _Cell(value_423)
                                                    _stmt_stack[-1].append(value_424)
                                                    value_425 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_424)
                                                    _stmt_stack[-1].append(value_425)
                                                    local_t2p_l2101_1e0f983156_425 = value_425
                                                    _roots.scopes[-1].append(local_t2p_l2101_1e0f983156_425)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                _stmt_stack.append([])
                                                try:
                                                    value_427 = local_t2p_l2100_975617c521_413.get()
                                                    _stmt_stack[-1].append(value_427)
                                                    value_428 = _Cell(value_427)
                                                    _stmt_stack[-1].append(value_428)
                                                    value_429 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_428)
                                                    _stmt_stack[-1].append(value_429)
                                                    local_t2p_l2102_2598e014ed_429 = value_429
                                                    _roots.scopes[-1].append(local_t2p_l2102_2598e014ed_429)
                                                except (_Return, _Thrown) as _stmt_error:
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
                                                    with _roots.heap.statement_context:
                                                        value_431 = local_t2p_l2053_417bc2a860_0.get()
                                                        _stmt_stack[-1].append(value_431)
                                                        value_432 = _Cell(value_431)
                                                        _stmt_stack[-1].append(value_432)
                                                        value_433 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_432)
                                                        _stmt_stack[-1].append(value_433)
                                                        value_434 = _Cell(value_433)
                                                        _stmt_stack[-1].append(value_434)
                                                        value_435 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                        _stmt_stack[-1].append(value_435)
                                                        value_436 = _Cell(value_435)
                                                        _stmt_stack[-1].append(value_436)
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_437 = local_t2p_l2058_19d22b17ee_5.get()
                                                                _stmt_stack[-1].append(value_437)
                                                                value_438 = _Cell(value_437)
                                                                _stmt_stack[-1].append(value_438)
                                                                value_439 = local_t2p_l2100_975617c521_413.get()
                                                                _stmt_stack[-1].append(value_439)
                                                                value_440 = _Cell(value_439)
                                                                _stmt_stack[-1].append(value_440)
                                                                value_441 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_440)
                                                                _stmt_stack[-1].append(value_441)
                                                                value_442 = _Cell(value_441)
                                                                _stmt_stack[-1].append(value_442)
                                                                value_443 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_438, value_442)
                                                                _stmt_stack[-1].append(value_443)
                                                                value_444 = _Cell(value_443)
                                                                _stmt_stack[-1].append(value_444)
                                                                value_445 = _roots.keep(_Vector([value_444], 1))
                                                                local_t2p_l2103_5cfb7cc800_445 = _roots.bind(_Cell(value_445))
                                                            value_447 = _roots.keep(local_t2p_l2103_5cfb7cc800_445)
                                                            value_448 = value_447
                                                        value_449 = _Cell(value_448)
                                                        _stmt_stack[-1].append(value_449)
                                                        value_450 = _Cell("deepClonePatchValue")
                                                        _stmt_stack[-1].append(value_450)
                                                        value_451 = _Cell(True)
                                                        _stmt_stack[-1].append(value_451)
                                                        value_452 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_434, value_436, value_449, value_450, value_451)
                                                        _stmt_stack[-1].append(value_452)
                                                        local_t2p_l2104_b1b175acc2_452 = value_452
                                                        _roots.scopes[-1].append(local_t2p_l2104_b1b175acc2_452)
                                                    with _roots.heap.statement_context:
                                                        value_454 = local_t2p_l2101_1e0f983156_425
                                                        value_455 = _Cell(value_454)
                                                        _stmt_stack[-1].append(value_455)
                                                        value_456 = local_t2p_l2102_2598e014ed_429
                                                        value_457 = _Cell(value_456)
                                                        _stmt_stack[-1].append(value_457)
                                                        value_458 = local_t2p_l2104_b1b175acc2_452
                                                        value_459 = _Cell(value_458)
                                                        _stmt_stack[-1].append(value_459)
                                                        value_460 = _Cell(True)
                                                        _stmt_stack[-1].append(value_460)
                                                        value_461 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_455, value_457, value_459, value_460)
                                                    value_462 = local_t2p_l2104_b1b175acc2_452
                                                    value_463 = value_462
                                                value_464 = _roots.keep(value_463)
                                            return value_464
                                        value_465 = _roots.keep(value_422())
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
            _stmt_stack.append([])
            try:
                value_466 = _Cell("___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:3913")
                _stmt_stack[-1].append(value_466)
                value_467 = _Cell("has")
                _stmt_stack[-1].append(value_467)
                value_468 = _Cell(2.0)
                _stmt_stack[-1].append(value_468)
                value_469 = _Cell("")
                _stmt_stack[-1].append(value_469)
                value_470 = _Cell(True)
                _stmt_stack[-1].append(value_470)
                value_471 = _Cell(True)
                _stmt_stack[-1].append(value_471)
                def value_472():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_e2be5241c219.fn____npm_cache_packages_77ff974cddf37ce0f2_31a6b77ea7(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_472()
                    return _Function(unit_e2be5241c219.fn____npm_cache_packages_77ff974cddf37ce0f2_31a6b77ea7, invoke, clone, state._function_code(unit_e2be5241c219.fn____npm_cache_packages_77ff974cddf37ce0f2_31a6b77ea7), (state, ))
                value_473 = _roots.keep(value_472())
                value_474 = _Cell(value_473)
                _stmt_stack[-1].append(value_474)
                value_475 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_466, value_467, value_468, value_469, value_470, value_471, value_474)
                _stmt_stack[-1].append(value_475)
                value_476 = _Cell(value_475)
                _stmt_stack[-1].append(value_476)
                value_477 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_477)
                value_478 = _Cell(value_477)
                _stmt_stack[-1].append(value_478)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_479 = local_t2p_l2058_19d22b17ee_5.get()
                        _stmt_stack[-1].append(value_479)
                        value_480 = _Cell(value_479)
                        _stmt_stack[-1].append(value_480)
                        value_481 = state.global____npm_cache_packages_77ff974cddf37ce0f2_b3e974251f.get()
                        _stmt_stack[-1].append(value_481)
                        value_482 = _Cell(value_481)
                        _stmt_stack[-1].append(value_482)
                        value_483 = _Cell("DRAFTABLE")
                        _stmt_stack[-1].append(value_483)
                        value_484 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_482, value_483)
                        _stmt_stack[-1].append(value_484)
                        value_485 = _Cell(value_484)
                        _stmt_stack[-1].append(value_485)
                        value_486 = _roots.keep(_Vector([value_480, value_485], 2))
                        local_t2p_l2105_801448df85_486 = _roots.bind(_Cell(value_486))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_488 = _roots.keep(local_t2p_l2105_801448df85_486)
                    value_489 = value_488
                value_490 = _Cell(value_489)
                _stmt_stack[-1].append(value_490)
                value_491 = _Cell("has")
                _stmt_stack[-1].append(value_491)
                value_492 = _Cell(True)
                _stmt_stack[-1].append(value_492)
                value_493 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_476, value_478, value_490, value_491, value_492)
                _stmt_stack[-1].append(value_493)
                value_494 = _Cell(value_493)
                _stmt_stack[-1].append(value_494)
                value_495 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_494)
                if value_495:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_496 = local_t2p_l2059_8a28fed5bd_9.get()
                                _stmt_stack[-1].append(value_496)
                                value_497 = _Cell(value_496)
                                _stmt_stack[-1].append(value_497)
                                value_498 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_497)
                                _stmt_stack[-1].append(value_498)
                                local_t2p_l2106_051697abad_498 = value_498
                                _roots.scopes[-1].append(local_t2p_l2106_051697abad_498)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_500 = state.global____npm_cache_packages_77ff974cddf37ce0f2_b3e974251f.get()
                                _stmt_stack[-1].append(value_500)
                                value_501 = _Cell(value_500)
                                _stmt_stack[-1].append(value_501)
                                value_502 = _Cell("DRAFTABLE")
                                _stmt_stack[-1].append(value_502)
                                value_503 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_501, value_502)
                                _stmt_stack[-1].append(value_503)
                                local_t2p_l2107_a0cbf44aea_503 = value_503
                                _roots.scopes[-1].append(local_t2p_l2107_a0cbf44aea_503)
                            except (_Return, _Thrown) as _stmt_error:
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
                                    value_505 = local_t2p_l2058_19d22b17ee_5.get()
                                    _stmt_stack[-1].append(value_505)
                                    value_506 = _Cell(value_505)
                                    _stmt_stack[-1].append(value_506)
                                    value_507 = state.global____npm_cache_packages_77ff974cddf37ce0f2_b3e974251f.get()
                                    _stmt_stack[-1].append(value_507)
                                    value_508 = _Cell(value_507)
                                    _stmt_stack[-1].append(value_508)
                                    value_509 = _Cell("DRAFTABLE")
                                    _stmt_stack[-1].append(value_509)
                                    value_510 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_508, value_509)
                                    _stmt_stack[-1].append(value_510)
                                    value_511 = _Cell(value_510)
                                    _stmt_stack[-1].append(value_511)
                                    value_512 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_506, value_511)
                                    _stmt_stack[-1].append(value_512)
                                    local_t2p_l2108_9e66f3446d_512 = value_512
                                    _roots.scopes[-1].append(local_t2p_l2108_9e66f3446d_512)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_514 = local_t2p_l2106_051697abad_498
                                    value_515 = _Cell(value_514)
                                    _stmt_stack[-1].append(value_515)
                                    value_516 = local_t2p_l2107_a0cbf44aea_503
                                    value_517 = _Cell(value_516)
                                    _stmt_stack[-1].append(value_517)
                                    value_518 = local_t2p_l2108_9e66f3446d_512
                                    value_519 = _Cell(value_518)
                                    _stmt_stack[-1].append(value_519)
                                    value_520 = _Cell(True)
                                    _stmt_stack[-1].append(value_520)
                                    value_521 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_515, value_517, value_519, value_520)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_522 = local_t2p_l2108_9e66f3446d_512
                                value_523 = value_522
                            value_524 = _roots.keep(value_523)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_525 = local_t2p_l2059_8a28fed5bd_9.get()
                _stmt_stack[-1].append(value_525)
                value_526 = _Cell(value_525)
                _stmt_stack[-1].append(value_526)
                value_527 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_526)
                _stmt_stack[-1].append(value_527)
                _roots.operands[0].append(value_527)
                return value_527
            except (_Return, _Thrown) as _stmt_error:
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
                value_528 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_528)
                return value_528
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_f501cc94db = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_f501cc94db(state, local_t2p_l2255_f5ea7e0899_0, local_t2p_l2256_ff1c995bc5_1, local_t2p_l2257_6d9a03741a_2, local_t2p_l2258_4d645b49bd_3, local_t2p_l2259_01420724b8_4, local_t2p_l2260_0b6b92a911_5):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_f501cc94db"
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_f501cc94db, unit_2bc0b27e3f94
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_f501cc94db:
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_f as unit_2bc0b27e3f94
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_f501cc94db = True
    with state._heap.frame(state, (local_t2p_l2255_f5ea7e0899_0, local_t2p_l2256_ff1c995bc5_1, local_t2p_l2257_6d9a03741a_2, local_t2p_l2258_4d645b49bd_3, local_t2p_l2259_01420724b8_4, local_t2p_l2260_0b6b92a911_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l2255_f5ea7e0899_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l2256_ff1c995bc5_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l2257_6d9a03741a_2.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l2259_01420724b8_4.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l2258_4d645b49bd_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_2bc0b27e3f94.fn____npm_cache_packages_77ff974cddf37ce0f2_75077722c1(state, value_8, value_10, value_12, value_14, value_16)
                _stmt_stack[-1].append(value_17)
                _roots.operands[0].append(value_17)
                return value_17
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_7212daa458 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_7212daa458(state, local_t2p_l2421_01107d367e_0, local_t2p_l2422_d11a2ed80d_1, local_t2p_l2423_81d544b1c5_2, local_t2p_l2424_712b84b5cb_3, local_t2p_l2425_df8ff3e925_4, local_t2p_l2426_d559016a14_5, local_t2p_l2427_473be28c5c_6):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_7212daa458"
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_7212daa458, unit_014911dcc996, unit_232313f05355, unit_4d89f1d7a209, unit_76991e6ba1af, unit_8bbb157562b1, unit_96befe66df6e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_7212daa458:
        from pcc_npm_immer.units.dist import immer_de4d652390 as unit_014911dcc996
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_4 as unit_76991e6ba1af
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_9 as unit_96befe66df6e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_7212daa458 = True
    with state._heap.frame(state, (local_t2p_l2421_01107d367e_0, local_t2p_l2422_d11a2ed80d_1, local_t2p_l2423_81d544b1c5_2, local_t2p_l2424_712b84b5cb_3, local_t2p_l2425_df8ff3e925_4, local_t2p_l2426_d559016a14_5, local_t2p_l2427_473be28c5c_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = _Cell("state")
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(False)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_8, value_9)
                _stmt_stack[-1].append(value_10)
                local_t2p_l2428_80b17c7690_10 = value_10
                _roots.scopes[-1].append(local_t2p_l2428_80b17c7690_10)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_12 = local_t2p_l2428_80b17c7690_10
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l2424_712b84b5cb_3.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = state.global____npm_cache_packages_77ff974cddf37ce0f2_978b8cd868.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell("DRAFT_STATE")
                _stmt_stack[-1].append(value_18)
                value_19 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_15, value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_13, value_22)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_24 = _Cell("___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:4647")
                        _stmt_stack[-1].append(value_24)
                        value_25 = _Cell("latest")
                        _stmt_stack[-1].append(value_25)
                        value_26 = _Cell(1.0)
                        _stmt_stack[-1].append(value_26)
                        value_27 = _Cell("")
                        _stmt_stack[-1].append(value_27)
                        value_28 = _Cell(True)
                        _stmt_stack[-1].append(value_28)
                        value_29 = _Cell(True)
                        _stmt_stack[-1].append(value_29)
                        def value_30():
                            def invoke(argument0, argument1, argument2, argument3):
                                return unit_76991e6ba1af.fn____npm_cache_packages_77ff974cddf37ce0f2_188bc59231(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                            def clone():
                                return value_30()
                            return _Function(unit_76991e6ba1af.fn____npm_cache_packages_77ff974cddf37ce0f2_188bc59231, invoke, clone, state._function_code(unit_76991e6ba1af.fn____npm_cache_packages_77ff974cddf37ce0f2_188bc59231), (state, ))
                        value_31 = _roots.keep(value_30())
                        value_32 = _Cell(value_31)
                        _stmt_stack[-1].append(value_32)
                        value_33 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_24, value_25, value_26, value_27, value_28, value_29, value_32)
                        _stmt_stack[-1].append(value_33)
                        value_34 = _Cell(value_33)
                        _stmt_stack[-1].append(value_34)
                        value_35 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_35)
                        value_36 = _Cell(value_35)
                        _stmt_stack[-1].append(value_36)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_37 = local_t2p_l2428_80b17c7690_10
                                value_38 = _Cell(value_37)
                                _stmt_stack[-1].append(value_38)
                                value_39 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_38)
                                _stmt_stack[-1].append(value_39)
                                value_40 = _Cell(value_39)
                                _stmt_stack[-1].append(value_40)
                                value_41 = _roots.keep(_Vector([value_40], 1))
                                local_t2p_l2429_f0a598bf9f_41 = _roots.bind(_Cell(value_41))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_43 = _roots.keep(local_t2p_l2429_f0a598bf9f_41)
                            value_44 = value_43
                        value_45 = _Cell(value_44)
                        _stmt_stack[-1].append(value_45)
                        value_46 = _Cell("latest")
                        _stmt_stack[-1].append(value_46)
                        value_47 = _Cell(True)
                        _stmt_stack[-1].append(value_47)
                        value_48 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_34, value_36, value_45, value_46, value_47)
                        _stmt_stack[-1].append(value_48)
                        local_t2p_l2430_32489bd4f0_48 = value_48
                        _roots.scopes[-1].append(local_t2p_l2430_32489bd4f0_48)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_50 = local_t2p_l2430_32489bd4f0_48
                        value_51 = _Cell(value_50)
                        _stmt_stack[-1].append(value_51)
                        value_52 = "forEach"
                        value_53 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_52,))
                        _stmt_stack[-1].append(value_53)
                        value_54 = _Cell(value_53)
                        _stmt_stack[-1].append(value_54)
                        value_55 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_51, value_54)
                        _stmt_stack[-1].append(value_55)
                        local_t2p_l2431_5391f508e6_55 = value_55
                        _roots.scopes[-1].append(local_t2p_l2431_5391f508e6_55)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_57 = local_t2p_l2430_32489bd4f0_48
                        value_58 = _Cell(value_57)
                        _stmt_stack[-1].append(value_58)
                        value_59 = local_t2p_l2431_5391f508e6_55
                        value_60 = _Cell(value_59)
                        _stmt_stack[-1].append(value_60)
                        value_61 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_58, value_60)
                        _stmt_stack[-1].append(value_61)
                        local_t2p_l2432_aefe558300_61 = value_61
                        _roots.scopes[-1].append(local_t2p_l2432_aefe558300_61)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_63 = local_t2p_l2432_aefe558300_61
                    value_64 = _Cell(value_63)
                    _stmt_stack[-1].append(value_64)
                    value_65 = local_t2p_l2430_32489bd4f0_48
                    value_66 = _Cell(value_65)
                    _stmt_stack[-1].append(value_66)
                    value_67 = local_t2p_l2431_5391f508e6_55
                    value_68 = _Cell(value_67)
                    _stmt_stack[-1].append(value_68)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_69 = _Cell("")
                            _stmt_stack[-1].append(value_69)
                            value_70 = _Cell(3.0)
                            _stmt_stack[-1].append(value_70)
                            value_71 = _Cell("")
                            _stmt_stack[-1].append(value_71)
                            value_72 = _Cell(False)
                            _stmt_stack[-1].append(value_72)
                            value_73 = _Cell(True)
                            _stmt_stack[-1].append(value_73)
                            value_74 = local_t2p_l2421_01107d367e_0.get()
                            _stmt_stack[-1].append(value_74)
                            value_75 = _Cell(value_74)
                            _stmt_stack[-1].append(value_75)
                            value_76 = local_t2p_l2424_712b84b5cb_3.get()
                            _stmt_stack[-1].append(value_76)
                            value_77 = _Cell(value_76)
                            _stmt_stack[-1].append(value_77)
                            value_78 = local_t2p_l2426_d559016a14_5.get()
                            _stmt_stack[-1].append(value_78)
                            value_79 = _Cell(value_78)
                            _stmt_stack[-1].append(value_79)
                            value_80 = local_t2p_l2427_473be28c5c_6.get()
                            _stmt_stack[-1].append(value_80)
                            value_81 = _Cell(value_80)
                            _stmt_stack[-1].append(value_81)
                            def value_82(capture0, capture1, capture2, capture3):
                                def invoke(argument4, argument5, argument6, argument7):
                                    return unit_96befe66df6e.fn____npm_cache_packages_77ff974cddf37ce0f2_59da753872(state, capture0, capture1, capture2, capture3, _Cell(argument4), _Cell(argument5), _Cell(argument6), _Cell(argument7))
                                def clone():
                                    value_83 = capture0.get()
                                    value_84 = _Cell(value_83)
                                    value_85 = capture1.get()
                                    value_86 = _storage._copy_e18b50ad06c684(value_85, True)
                                    value_87 = _Cell(value_86)
                                    value_88 = capture2.get()
                                    value_89 = _storage._copy_e18b50ad06c684(value_88, True)
                                    value_90 = _Cell(value_89)
                                    value_91 = capture3.get()
                                    value_92 = _storage._copy_e18b50ad06c684(value_91, True)
                                    value_93 = _Cell(value_92)
                                    return value_82(value_84, value_87, value_90, value_93)
                                return _Function(unit_96befe66df6e.fn____npm_cache_packages_77ff974cddf37ce0f2_59da753872, invoke, clone, state._function_code(unit_96befe66df6e.fn____npm_cache_packages_77ff974cddf37ce0f2_59da753872), (state, capture0, capture1, capture2, capture3,))
                            value_94 = _roots.keep(value_82(value_75, value_77, value_79, value_81))
                            value_95 = _Cell(value_94)
                            _stmt_stack[-1].append(value_95)
                            value_96 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_69, value_70, value_71, value_72, value_73, value_95)
                            _stmt_stack[-1].append(value_96)
                            value_97 = _Cell(value_96)
                            _stmt_stack[-1].append(value_97)
                            value_98 = _roots.keep(_Vector([value_97], 1))
                            local_t2p_l2433_d9b92b555e_98 = _roots.bind(_Cell(value_98))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_100 = _roots.keep(local_t2p_l2433_d9b92b555e_98)
                        value_101 = value_100
                    value_102 = _Cell(value_101)
                    _stmt_stack[-1].append(value_102)
                    value_103 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_64, value_66, value_68, value_102)
                    _stmt_stack[-1].append(value_103)
                    value_104 = value_103
            except (_Return, _Thrown) as _stmt_error:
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
                value_105 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_105)
                return value_105
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_1d6223a55c = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_1d6223a55c(state, local_t2p_l2528_f74761ad30_0, local_t2p_l2529_a37789ac0e_1, local_t2p_l2530_56ff12cf1a_2, local_t2p_l2531_6034daefbf_3, local_t2p_l2532_1399c4c736_4):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_1d6223a55c"
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_1d6223a55c, unit_232313f05355, unit_2bc0b27e3f94, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_9cf40e83cb9a, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_e2be5241c219, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_1d6223a55c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_f as unit_2bc0b27e3f94
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_e as unit_e2be5241c219
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_1d6223a55c = True
    with state._heap.frame(state, (local_t2p_l2528_f74761ad30_0, local_t2p_l2529_a37789ac0e_1, local_t2p_l2530_56ff12cf1a_2, local_t2p_l2531_6034daefbf_3, local_t2p_l2532_1399c4c736_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = _Cell("iterator")
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(False)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_6, value_7)
                _stmt_stack[-1].append(value_8)
                local_t2p_l2533_5b7605ef2d_8 = value_8
                _roots.scopes[-1].append(local_t2p_l2533_5b7605ef2d_8)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_10 = local_t2p_l2533_5b7605ef2d_8
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                with _roots.heap.scope_context:
                    try:
                        value_12 = local_t2p_l2531_6034daefbf_3.get()
                        local_t2p_l2534_59802df045_12 = value_12
                        _roots.scopes[-1].append(local_t2p_l2534_59802df045_12)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_14 = local_t2p_l2534_59802df045_12
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = "keys"
                        value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_16,))
                        _stmt_stack[-1].append(value_17)
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_15, value_18)
                        _stmt_stack[-1].append(value_19)
                        local_t2p_l2535_f6d4c1648e_19 = value_19
                        _roots.scopes[-1].append(local_t2p_l2535_f6d4c1648e_19)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_21 = local_t2p_l2534_59802df045_12
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = local_t2p_l2535_f6d4c1648e_19
                        value_24 = _Cell(value_23)
                        _stmt_stack[-1].append(value_24)
                        value_25 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_22, value_24)
                        _stmt_stack[-1].append(value_25)
                        local_t2p_l2536_8bc1e3e160_25 = value_25
                        _roots.scopes[-1].append(local_t2p_l2536_8bc1e3e160_25)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_27 = local_t2p_l2536_8bc1e3e160_25
                    value_28 = _Cell(value_27)
                    _stmt_stack[-1].append(value_28)
                    value_29 = local_t2p_l2534_59802df045_12
                    value_30 = _Cell(value_29)
                    _stmt_stack[-1].append(value_30)
                    value_31 = local_t2p_l2535_f6d4c1648e_19
                    value_32 = _Cell(value_31)
                    _stmt_stack[-1].append(value_32)
                    with _roots.heap.scope_context:
                        try:
                            value_33 = _Vector([], 0)
                            local_t2p_l2537_b88b4154ab_33 = _roots.bind(_Cell(value_33))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_35 = _roots.keep(local_t2p_l2537_b88b4154ab_33)
                        value_36 = value_35
                    value_37 = _Cell(value_36)
                    _stmt_stack[-1].append(value_37)
                    value_38 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_28, value_30, value_32, value_37)
                    _stmt_stack[-1].append(value_38)
                    value_39 = value_38
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_11, value_40)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_42 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                        _stmt_stack[-1].append(value_42)
                        local_t2p_l2538_280bc3d4f9_42 = value_42
                        _roots.scopes[-1].append(local_t2p_l2538_280bc3d4f9_42)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_44 = local_t2p_l2538_280bc3d4f9_42
                        value_45 = _Cell(value_44)
                        _stmt_stack[-1].append(value_45)
                        value_46 = _Cell("Symbol")
                        _stmt_stack[-1].append(value_46)
                        value_47 = _Cell(True)
                        _stmt_stack[-1].append(value_47)
                        value_48 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_46, value_47)
                        _stmt_stack[-1].append(value_48)
                        value_49 = _Cell(value_48)
                        _stmt_stack[-1].append(value_49)
                        value_50 = _Cell("iterator")
                        _stmt_stack[-1].append(value_50)
                        value_51 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_49, value_50)
                        _stmt_stack[-1].append(value_51)
                        value_52 = _Cell(value_51)
                        _stmt_stack[-1].append(value_52)
                        value_53 = unit_232313f05355.fn_t2p_rt_core_ts_jsToOwnKey_125877____571d12850b(state, value_52)
                        _stmt_stack[-1].append(value_53)
                        value_54 = _Cell(value_53)
                        _stmt_stack[-1].append(value_54)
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
                        value_60 = local_t2p_l2528_f74761ad30_0.get()
                        _stmt_stack[-1].append(value_60)
                        value_61 = _Cell(value_60)
                        _stmt_stack[-1].append(value_61)
                        value_62 = local_t2p_l2531_6034daefbf_3.get()
                        _stmt_stack[-1].append(value_62)
                        value_63 = _Cell(value_62)
                        _stmt_stack[-1].append(value_63)
                        def value_64(capture0, capture1):
                            def invoke(argument2, argument3, argument4, argument5):
                                return unit_e2be5241c219.fn____npm_cache_packages_77ff974cddf37ce0f2_03a1e5dd10(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                            def clone():
                                value_65 = capture0.get()
                                value_66 = _Cell(value_65)
                                value_67 = capture1.get()
                                value_68 = _storage._copy_e18b50ad06c684(value_67, True)
                                value_69 = _Cell(value_68)
                                return value_64(value_66, value_69)
                            return _Function(unit_e2be5241c219.fn____npm_cache_packages_77ff974cddf37ce0f2_03a1e5dd10, invoke, clone, state._function_code(unit_e2be5241c219.fn____npm_cache_packages_77ff974cddf37ce0f2_03a1e5dd10), (state, capture0, capture1,))
                        value_70 = _roots.keep(value_64(value_61, value_63))
                        value_71 = _Cell(value_70)
                        _stmt_stack[-1].append(value_71)
                        value_72 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_55, value_56, value_57, value_58, value_59, value_71)
                        _stmt_stack[-1].append(value_72)
                        value_73 = _Cell(value_72)
                        _stmt_stack[-1].append(value_73)
                        value_74 = _Cell("value")
                        _stmt_stack[-1].append(value_74)
                        value_75 = unit_232313f05355.fn_t2p_rt_core_ts_jsDefineComputedMethod_12_564808f3e0(state, value_45, value_54, value_73, value_74)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_76 = local_t2p_l2538_280bc3d4f9_42
                        value_77 = _Cell(value_76)
                        _stmt_stack[-1].append(value_77)
                        value_78 = _Cell("next")
                        _stmt_stack[-1].append(value_78)
                        value_79 = _Cell("next")
                        _stmt_stack[-1].append(value_79)
                        value_80 = _Cell(0.0)
                        _stmt_stack[-1].append(value_80)
                        value_81 = _Cell("")
                        _stmt_stack[-1].append(value_81)
                        value_82 = _Cell(False)
                        _stmt_stack[-1].append(value_82)
                        value_83 = _Cell(True)
                        _stmt_stack[-1].append(value_83)
                        value_84 = local_t2p_l2528_f74761ad30_0.get()
                        _stmt_stack[-1].append(value_84)
                        value_85 = _Cell(value_84)
                        _stmt_stack[-1].append(value_85)
                        value_86 = local_t2p_l2531_6034daefbf_3.get()
                        _stmt_stack[-1].append(value_86)
                        value_87 = _Cell(value_86)
                        _stmt_stack[-1].append(value_87)
                        value_88 = local_t2p_l2533_5b7605ef2d_8
                        value_89 = _Cell(value_88)
                        _stmt_stack[-1].append(value_89)
                        def value_90(capture0, capture1, capture2):
                            def invoke(argument3, argument4, argument5, argument6):
                                return unit_2bc0b27e3f94.fn____npm_cache_packages_77ff974cddf37ce0f2_a7e79b8fda(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4), _Cell(argument5), _Cell(argument6))
                            def clone():
                                value_91 = capture0.get()
                                value_92 = _Cell(value_91)
                                value_93 = capture1.get()
                                value_94 = _storage._copy_e18b50ad06c684(value_93, True)
                                value_95 = _Cell(value_94)
                                value_96 = capture2.get()
                                value_97 = _Cell(value_96)
                                return value_90(value_92, value_95, value_97)
                            return _Function(unit_2bc0b27e3f94.fn____npm_cache_packages_77ff974cddf37ce0f2_a7e79b8fda, invoke, clone, state._function_code(unit_2bc0b27e3f94.fn____npm_cache_packages_77ff974cddf37ce0f2_a7e79b8fda), (state, capture0, capture1, capture2,))
                        value_98 = _roots.keep(value_90(value_85, value_87, value_89))
                        value_99 = _Cell(value_98)
                        _stmt_stack[-1].append(value_99)
                        value_100 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_79, value_80, value_81, value_82, value_83, value_99)
                        _stmt_stack[-1].append(value_100)
                        value_101 = _Cell(value_100)
                        _stmt_stack[-1].append(value_101)
                        value_102 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_77, value_78, value_101)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_103 = local_t2p_l2538_280bc3d4f9_42
                    value_104 = value_103
                _roots.operands[0].append(value_104)
                return value_104
            except (_Return, _Thrown) as _stmt_error:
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
                value_105 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_105)
                return value_105
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_20e569e08b = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_20e569e08b(state, local_t2p_l2560_5c25be2b10_0, local_t2p_l2561_a57989ca00_1, local_t2p_l2562_38437dc815_2, local_t2p_l2563_945700f8cb_3, local_t2p_l2564_b16b5e73f4_4, local_t2p_l2565_90f0dea003_5):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_20e569e08b"
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_20e569e08b, unit_3d0c4d3b503e, unit_73e301235121, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_20e569e08b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_20e569e08b = True
    with state._heap.frame(state, (local_t2p_l2560_5c25be2b10_0, local_t2p_l2561_a57989ca00_1, local_t2p_l2562_38437dc815_2, local_t2p_l2563_945700f8cb_3, local_t2p_l2564_b16b5e73f4_4, local_t2p_l2565_90f0dea003_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = _Cell("r")
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(False)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_7, value_8)
                _stmt_stack[-1].append(value_9)
                local_t2p_l2566_a0bd36453a_9 = value_9
                _roots.scopes[-1].append(local_t2p_l2566_a0bd36453a_9)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_11 = _Cell("value")
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(False)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_11, value_12)
                _stmt_stack[-1].append(value_13)
                local_t2p_l2567_2b1d7feea3_13 = value_13
                _roots.scopes[-1].append(local_t2p_l2567_2b1d7feea3_13)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_15 = local_t2p_l2566_a0bd36453a_9
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_17 = local_t2p_l2562_38437dc815_2.get()
                        _stmt_stack[-1].append(value_17)
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_18)
                        _stmt_stack[-1].append(value_19)
                        local_t2p_l2568_45b3acf7d9_19 = value_19
                        _roots.scopes[-1].append(local_t2p_l2568_45b3acf7d9_19)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_21 = local_t2p_l2568_45b3acf7d9_19
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = "next"
                        value_24 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_23,))
                        _stmt_stack[-1].append(value_24)
                        value_25 = _Cell(value_24)
                        _stmt_stack[-1].append(value_25)
                        value_26 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_22, value_25)
                        _stmt_stack[-1].append(value_26)
                        local_t2p_l2569_1d1a1e4247_26 = value_26
                        _roots.scopes[-1].append(local_t2p_l2569_1d1a1e4247_26)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_28 = local_t2p_l2568_45b3acf7d9_19
                        value_29 = _Cell(value_28)
                        _stmt_stack[-1].append(value_29)
                        value_30 = local_t2p_l2569_1d1a1e4247_26
                        value_31 = _Cell(value_30)
                        _stmt_stack[-1].append(value_31)
                        value_32 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_29, value_31)
                        _stmt_stack[-1].append(value_32)
                        local_t2p_l2570_dcb02b1c23_32 = value_32
                        _roots.scopes[-1].append(local_t2p_l2570_dcb02b1c23_32)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_34 = local_t2p_l2570_dcb02b1c23_32
                    value_35 = _Cell(value_34)
                    _stmt_stack[-1].append(value_35)
                    value_36 = local_t2p_l2568_45b3acf7d9_19
                    value_37 = _Cell(value_36)
                    _stmt_stack[-1].append(value_37)
                    value_38 = local_t2p_l2569_1d1a1e4247_26
                    value_39 = _Cell(value_38)
                    _stmt_stack[-1].append(value_39)
                    with _roots.heap.scope_context:
                        try:
                            value_40 = _Vector([], 0)
                            local_t2p_l2571_ed79840e72_40 = _roots.bind(_Cell(value_40))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_42 = _roots.keep(local_t2p_l2571_ed79840e72_40)
                        value_43 = value_42
                    value_44 = _Cell(value_43)
                    _stmt_stack[-1].append(value_44)
                    value_45 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_35, value_37, value_39, value_44)
                    _stmt_stack[-1].append(value_45)
                    value_46 = value_45
                value_47 = _Cell(value_46)
                _stmt_stack[-1].append(value_47)
                value_48 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_16, value_47)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_49 = local_t2p_l2566_a0bd36453a_9
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_50)
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = _Cell("done")
                _stmt_stack[-1].append(value_53)
                value_54 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_52, value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = _Cell(value_54)
                _stmt_stack[-1].append(value_55)
                value_56 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_55)
                if value_56:
                    _stmt_stack.append([])
                    try:
                        value_57 = local_t2p_l2566_a0bd36453a_9
                        value_58 = _Cell(value_57)
                        _stmt_stack[-1].append(value_58)
                        value_59 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_58)
                        _stmt_stack[-1].append(value_59)
                        _roots.operands[0].append(value_59)
                        return value_59
                    except (_Return, _Thrown) as _stmt_error:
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
                value_60 = local_t2p_l2567_2b1d7feea3_13
                value_61 = _Cell(value_60)
                _stmt_stack[-1].append(value_61)
                with _roots.heap.scope_context:
                    try:
                        value_62 = local_t2p_l2561_a57989ca00_1.get()
                        local_t2p_l2572_c284b25096_62 = value_62
                        _roots.scopes[-1].append(local_t2p_l2572_c284b25096_62)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_64 = local_t2p_l2572_c284b25096_62
                        value_65 = _Cell(value_64)
                        _stmt_stack[-1].append(value_65)
                        value_66 = "get"
                        value_67 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_66,))
                        _stmt_stack[-1].append(value_67)
                        value_68 = _Cell(value_67)
                        _stmt_stack[-1].append(value_68)
                        value_69 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_65, value_68)
                        _stmt_stack[-1].append(value_69)
                        local_t2p_l2573_0f832ae1f2_69 = value_69
                        _roots.scopes[-1].append(local_t2p_l2573_0f832ae1f2_69)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_71 = local_t2p_l2572_c284b25096_62
                        value_72 = _Cell(value_71)
                        _stmt_stack[-1].append(value_72)
                        value_73 = local_t2p_l2573_0f832ae1f2_69
                        value_74 = _Cell(value_73)
                        _stmt_stack[-1].append(value_74)
                        value_75 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_72, value_74)
                        _stmt_stack[-1].append(value_75)
                        local_t2p_l2574_1685376ba2_75 = value_75
                        _roots.scopes[-1].append(local_t2p_l2574_1685376ba2_75)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_77 = local_t2p_l2574_1685376ba2_75
                    value_78 = _Cell(value_77)
                    _stmt_stack[-1].append(value_78)
                    value_79 = local_t2p_l2572_c284b25096_62
                    value_80 = _Cell(value_79)
                    _stmt_stack[-1].append(value_80)
                    value_81 = local_t2p_l2573_0f832ae1f2_69
                    value_82 = _Cell(value_81)
                    _stmt_stack[-1].append(value_82)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_83 = local_t2p_l2566_a0bd36453a_9
                            value_84 = _Cell(value_83)
                            _stmt_stack[-1].append(value_84)
                            value_85 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_84)
                            _stmt_stack[-1].append(value_85)
                            value_86 = _Cell(value_85)
                            _stmt_stack[-1].append(value_86)
                            value_87 = _Cell("value")
                            _stmt_stack[-1].append(value_87)
                            value_88 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_86, value_87)
                            _stmt_stack[-1].append(value_88)
                            value_89 = _Cell(value_88)
                            _stmt_stack[-1].append(value_89)
                            value_90 = _roots.keep(_Vector([value_89], 1))
                            local_t2p_l2575_ec1aeecb31_90 = _roots.bind(_Cell(value_90))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_92 = _roots.keep(local_t2p_l2575_ec1aeecb31_90)
                        value_93 = value_92
                    value_94 = _Cell(value_93)
                    _stmt_stack[-1].append(value_94)
                    value_95 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_78, value_80, value_82, value_94)
                    _stmt_stack[-1].append(value_95)
                    value_96 = value_95
                value_97 = _Cell(value_96)
                _stmt_stack[-1].append(value_97)
                value_98 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_61, value_97)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_99 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                        _stmt_stack[-1].append(value_99)
                        local_t2p_l2576_19fa634d29_99 = value_99
                        _roots.scopes[-1].append(local_t2p_l2576_19fa634d29_99)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_101 = local_t2p_l2576_19fa634d29_99
                        value_102 = _Cell(value_101)
                        _stmt_stack[-1].append(value_102)
                        value_103 = _Cell("done")
                        _stmt_stack[-1].append(value_103)
                        value_104 = False
                        value_105 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_104,))
                        _stmt_stack[-1].append(value_105)
                        value_106 = _Cell(value_105)
                        _stmt_stack[-1].append(value_106)
                        value_107 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_102, value_103, value_106)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_108 = local_t2p_l2576_19fa634d29_99
                        value_109 = _Cell(value_108)
                        _stmt_stack[-1].append(value_109)
                        value_110 = _Cell("value")
                        _stmt_stack[-1].append(value_110)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_111 = local_t2p_l2566_a0bd36453a_9
                                value_112 = _Cell(value_111)
                                _stmt_stack[-1].append(value_112)
                                value_113 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_112)
                                _stmt_stack[-1].append(value_113)
                                value_114 = _Cell(value_113)
                                _stmt_stack[-1].append(value_114)
                                value_115 = _Cell("value")
                                _stmt_stack[-1].append(value_115)
                                value_116 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_114, value_115)
                                _stmt_stack[-1].append(value_116)
                                value_117 = _Cell(value_116)
                                _stmt_stack[-1].append(value_117)
                                value_118 = local_t2p_l2567_2b1d7feea3_13
                                value_119 = _Cell(value_118)
                                _stmt_stack[-1].append(value_119)
                                value_120 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_119)
                                _stmt_stack[-1].append(value_120)
                                value_121 = _Cell(value_120)
                                _stmt_stack[-1].append(value_121)
                                value_122 = _roots.keep(_Vector([value_117, value_121], 2))
                                local_t2p_l2577_5dbd7d6354_122 = _roots.bind(_Cell(value_122))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_124 = _roots.keep(local_t2p_l2577_5dbd7d6354_122)
                            value_125 = value_124
                        value_126 = _Cell(value_125)
                        _stmt_stack[-1].append(value_126)
                        value_127 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_126)
                        _stmt_stack[-1].append(value_127)
                        value_128 = _Cell(value_127)
                        _stmt_stack[-1].append(value_128)
                        value_129 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_109, value_110, value_128)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_130 = local_t2p_l2576_19fa634d29_99
                    value_131 = value_130
                _roots.operands[0].append(value_131)
                return value_131
            except (_Return, _Thrown) as _stmt_error:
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
                value_132 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_132)
                return value_132
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_59119aee59 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_59119aee59(state, local_t2p_l2709_eb56a9f3e5_0, local_t2p_l2710_67b7d7cf94_1, local_t2p_l2711_8a6a3db1e7_2, local_t2p_l2712_173d379e21_3, local_t2p_l2713_4d73d1a0a8_4, local_t2p_l2714_5f09b40455_5):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_59119aee59"
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_59119aee59, unit_76991e6ba1af, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_59119aee59:
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_4 as unit_76991e6ba1af
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_59119aee59 = True
    with state._heap.frame(state, (local_t2p_l2709_eb56a9f3e5_0, local_t2p_l2710_67b7d7cf94_1, local_t2p_l2711_8a6a3db1e7_2, local_t2p_l2712_173d379e21_3, local_t2p_l2713_4d73d1a0a8_4, local_t2p_l2714_5f09b40455_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l2709_eb56a9f3e5_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l2710_67b7d7cf94_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l2711_8a6a3db1e7_2.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l2713_4d73d1a0a8_4.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l2712_173d379e21_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l2714_5f09b40455_5.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(0.0)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_18, value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_76991e6ba1af.fn____npm_cache_packages_77ff974cddf37ce0f2_d9326a4e58(state, value_8, value_10, value_12, value_14, value_16, value_21)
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

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_a453a23934 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_a453a23934(state, local_t2p_l2823_0fa3890b04_0, local_t2p_l2824_d54d396d1b_1, local_t2p_l2825_7f01bf7a72_2, local_t2p_l2826_4d5ee6d41e_3, local_t2p_l2827_437ffdb266_4):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_a453a23934"
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_a453a23934, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_a453a23934:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_a453a23934 = True
    with state._heap.frame(state, (local_t2p_l2823_0fa3890b04_0, local_t2p_l2824_d54d396d1b_1, local_t2p_l2825_7f01bf7a72_2, local_t2p_l2826_4d5ee6d41e_3, local_t2p_l2827_437ffdb266_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_6 = local_t2p_l2826_4d5ee6d41e_3.get()
                        local_t2p_l2828_43e9d7cc39_6 = value_6
                        _roots.scopes[-1].append(local_t2p_l2828_43e9d7cc39_6)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_8 = local_t2p_l2828_43e9d7cc39_6
                        value_9 = _Cell(value_8)
                        _stmt_stack[-1].append(value_9)
                        value_10 = "values"
                        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_10,))
                        _stmt_stack[-1].append(value_11)
                        value_12 = _Cell(value_11)
                        _stmt_stack[-1].append(value_12)
                        value_13 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_9, value_12)
                        _stmt_stack[-1].append(value_13)
                        local_t2p_l2829_46c3f3d9ea_13 = value_13
                        _roots.scopes[-1].append(local_t2p_l2829_46c3f3d9ea_13)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_15 = local_t2p_l2828_43e9d7cc39_6
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = local_t2p_l2829_46c3f3d9ea_13
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_16, value_18)
                        _stmt_stack[-1].append(value_19)
                        local_t2p_l2830_06e9b8a91d_19 = value_19
                        _roots.scopes[-1].append(local_t2p_l2830_06e9b8a91d_19)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_21 = local_t2p_l2830_06e9b8a91d_19
                    value_22 = _Cell(value_21)
                    _stmt_stack[-1].append(value_22)
                    value_23 = local_t2p_l2828_43e9d7cc39_6
                    value_24 = _Cell(value_23)
                    _stmt_stack[-1].append(value_24)
                    value_25 = local_t2p_l2829_46c3f3d9ea_13
                    value_26 = _Cell(value_25)
                    _stmt_stack[-1].append(value_26)
                    with _roots.heap.scope_context:
                        try:
                            value_27 = _Vector([], 0)
                            local_t2p_l2831_ff698e289d_27 = _roots.bind(_Cell(value_27))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_29 = _roots.keep(local_t2p_l2831_ff698e289d_27)
                        value_30 = value_29
                    value_31 = _Cell(value_30)
                    _stmt_stack[-1].append(value_31)
                    value_32 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_22, value_24, value_26, value_31)
                    _stmt_stack[-1].append(value_32)
                    value_33 = value_32
                _roots.operands[0].append(value_33)
                return value_33
            except (_Return, _Thrown) as _stmt_error:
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
                value_34 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_34)
                return value_34
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_5a432db50c = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_5a432db50c(state, local_t2p_l2892_29ce2b5977_0, local_t2p_l2893_68e7608564_1):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_5a432db50c"
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_5a432db50c, unit_014911dcc996, unit_232313f05355, unit_2bc0b27e3f94, unit_609a8d483fcd, unit_76991e6ba1af, unit_7b3fe7ddb961, unit_92e2750ee2ae, unit_96befe66df6e, unit_9cf40e83cb9a, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_c3722fe670d9, unit_d3902b21be09, unit_d79bc5f7d0bd, unit_e12c1b0cf352, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_5a432db50c:
        from pcc_npm_immer.units.dist import immer_de4d652390 as unit_014911dcc996
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_f as unit_2bc0b27e3f94
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_c as unit_609a8d483fcd
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_4 as unit_76991e6ba1af
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_b as unit_92e2750ee2ae
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_9 as unit_96befe66df6e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_7 as unit_c3722fe670d9
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_0 as unit_d3902b21be09
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_a as unit_e12c1b0cf352
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_5a432db50c = True
    with state._heap.frame(state, (local_t2p_l2892_29ce2b5977_0, local_t2p_l2893_68e7608564_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_3 = _Cell("DraftSet")
                        _stmt_stack[-1].append(value_3)
                        value_4 = _Cell(False)
                        _stmt_stack[-1].append(value_4)
                        value_5 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_3, value_4)
                        _stmt_stack[-1].append(value_5)
                        local_t2p_l2894_69d91519a4_5 = value_5
                        _roots.scopes[-1].append(local_t2p_l2894_69d91519a4_5)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_7 = _Cell("Set")
                        _stmt_stack[-1].append(value_7)
                        value_8 = _Cell(True)
                        _stmt_stack[-1].append(value_8)
                        value_9 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_7, value_8)
                        _stmt_stack[-1].append(value_9)
                        local_t2p_l2895_343d458a8a_9 = value_9
                        _roots.scopes[-1].append(local_t2p_l2895_343d458a8a_9)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_11 = _Cell("DraftSet")
                        _stmt_stack[-1].append(value_11)
                        value_12 = local_t2p_l2894_69d91519a4_5
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = local_t2p_l2892_29ce2b5977_0.get()
                        _stmt_stack[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = local_t2p_l2893_68e7608564_1.get()
                        _stmt_stack[-1].append(value_16)
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = local_t2p_l2895_343d458a8a_9
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        def value_20(capture0, capture1, capture2, capture3):
                            def invoke(argument4, argument5, argument6):
                                return unit_e12c1b0cf352.fn____npm_cache_packages_77ff974cddf37ce0f2_b5ef986e65(state, capture0, capture1, capture2, capture3, _Cell(argument4), _Cell(argument5), _Cell(argument6))
                            def clone():
                                value_21 = capture0.get()
                                value_22 = _Cell(value_21)
                                value_23 = capture1.get()
                                value_24 = _Cell(value_23)
                                value_25 = capture2.get()
                                value_26 = _Cell(value_25)
                                value_27 = capture3.get()
                                value_28 = _storage._copy_e18b50ad06c684(value_27, True)
                                value_29 = _Cell(value_28)
                                return value_20(value_22, value_24, value_26, value_29)
                            return _Function(unit_e12c1b0cf352.fn____npm_cache_packages_77ff974cddf37ce0f2_b5ef986e65, invoke, clone, state._function_code(unit_e12c1b0cf352.fn____npm_cache_packages_77ff974cddf37ce0f2_b5ef986e65), (state, capture0, capture1, capture2, capture3,))
                        value_30 = _roots.keep(value_20(value_13, value_15, value_17, value_19))
                        value_31 = _Cell(value_30)
                        _stmt_stack[-1].append(value_31)
                        value_32 = local_t2p_l2895_343d458a8a_9
                        value_33 = _Cell(value_32)
                        _stmt_stack[-1].append(value_33)
                        value_34 = unit_232313f05355.fn_t2p_rt_core_ts_jsSourceDerivedClassNew_8_8d0564f393(state, value_11, value_31, value_33)
                        _stmt_stack[-1].append(value_34)
                        local_t2p_l2896_f91db88369_34 = value_34
                        _roots.scopes[-1].append(local_t2p_l2896_f91db88369_34)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_36 = local_t2p_l2896_f91db88369_34
                        value_37 = _Cell(value_36)
                        _stmt_stack[-1].append(value_37)
                        value_38 = _Cell("prototype")
                        _stmt_stack[-1].append(value_38)
                        value_39 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_37, value_38)
                        _stmt_stack[-1].append(value_39)
                        local_t2p_l2897_7dd120dcba_39 = value_39
                        _roots.scopes[-1].append(local_t2p_l2897_7dd120dcba_39)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_41 = local_t2p_l2897_7dd120dcba_39
                        value_42 = _Cell(value_41)
                        _stmt_stack[-1].append(value_42)
                        value_43 = _Cell("size")
                        _stmt_stack[-1].append(value_43)
                        value_44 = _Cell("")
                        _stmt_stack[-1].append(value_44)
                        value_45 = local_t2p_l2894_69d91519a4_5
                        value_46 = _Cell(value_45)
                        _stmt_stack[-1].append(value_46)
                        value_47 = local_t2p_l2892_29ce2b5977_0.get()
                        _stmt_stack[-1].append(value_47)
                        value_48 = _Cell(value_47)
                        _stmt_stack[-1].append(value_48)
                        value_49 = local_t2p_l2893_68e7608564_1.get()
                        _stmt_stack[-1].append(value_49)
                        value_50 = _Cell(value_49)
                        _stmt_stack[-1].append(value_50)
                        value_51 = local_t2p_l2895_343d458a8a_9
                        value_52 = _Cell(value_51)
                        _stmt_stack[-1].append(value_52)
                        def value_53(capture0, capture1, capture2, capture3):
                            def invoke(argument4, argument5):
                                return unit_2bc0b27e3f94.fn____npm_cache_packages_77ff974cddf37ce0f2_1a16effff9(state, capture0, capture1, capture2, capture3, _Cell(argument4), _Cell(argument5))
                            def clone():
                                value_54 = capture0.get()
                                value_55 = _Cell(value_54)
                                value_56 = capture1.get()
                                value_57 = _Cell(value_56)
                                value_58 = capture2.get()
                                value_59 = _Cell(value_58)
                                value_60 = capture3.get()
                                value_61 = _storage._copy_e18b50ad06c684(value_60, True)
                                value_62 = _Cell(value_61)
                                return value_53(value_55, value_57, value_59, value_62)
                            return _Function(unit_2bc0b27e3f94.fn____npm_cache_packages_77ff974cddf37ce0f2_1a16effff9, invoke, clone, state._function_code(unit_2bc0b27e3f94.fn____npm_cache_packages_77ff974cddf37ce0f2_1a16effff9), (state, capture0, capture1, capture2, capture3,))
                        value_63 = _roots.keep(value_53(value_46, value_48, value_50, value_52))
                        value_64 = _Cell(value_63)
                        _stmt_stack[-1].append(value_64)
                        value_65 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFunctionNew_68380____cd0d5062a4(state, value_44, value_64)
                        _stmt_stack[-1].append(value_65)
                        value_66 = _Cell(value_65)
                        _stmt_stack[-1].append(value_66)
                        value_67 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_67)
                        value_68 = _Cell(value_67)
                        _stmt_stack[-1].append(value_68)
                        value_69 = _Cell(False)
                        _stmt_stack[-1].append(value_69)
                        value_70 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefineAccessor_37147____d595bd9f95(state, value_42, value_43, value_66, value_68, value_69)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_71 = local_t2p_l2897_7dd120dcba_39
                        value_72 = _Cell(value_71)
                        _stmt_stack[-1].append(value_72)
                        value_73 = _Cell("has")
                        _stmt_stack[-1].append(value_73)
                        value_74 = _Cell("has")
                        _stmt_stack[-1].append(value_74)
                        value_75 = _Cell(1.0)
                        _stmt_stack[-1].append(value_75)
                        value_76 = local_t2p_l2894_69d91519a4_5
                        value_77 = _Cell(value_76)
                        _stmt_stack[-1].append(value_77)
                        value_78 = local_t2p_l2892_29ce2b5977_0.get()
                        _stmt_stack[-1].append(value_78)
                        value_79 = _Cell(value_78)
                        _stmt_stack[-1].append(value_79)
                        value_80 = local_t2p_l2893_68e7608564_1.get()
                        _stmt_stack[-1].append(value_80)
                        value_81 = _Cell(value_80)
                        _stmt_stack[-1].append(value_81)
                        value_82 = local_t2p_l2895_343d458a8a_9
                        value_83 = _Cell(value_82)
                        _stmt_stack[-1].append(value_83)
                        def value_84(capture0, capture1, capture2, capture3):
                            def invoke(argument4, argument5):
                                return unit_92e2750ee2ae.fn____npm_cache_packages_77ff974cddf37ce0f2_899c592263(state, capture0, capture1, capture2, capture3, _Cell(argument4), _Cell(argument5))
                            def clone():
                                value_85 = capture0.get()
                                value_86 = _Cell(value_85)
                                value_87 = capture1.get()
                                value_88 = _Cell(value_87)
                                value_89 = capture2.get()
                                value_90 = _Cell(value_89)
                                value_91 = capture3.get()
                                value_92 = _storage._copy_e18b50ad06c684(value_91, True)
                                value_93 = _Cell(value_92)
                                return value_84(value_86, value_88, value_90, value_93)
                            return _Function(unit_92e2750ee2ae.fn____npm_cache_packages_77ff974cddf37ce0f2_899c592263, invoke, clone, state._function_code(unit_92e2750ee2ae.fn____npm_cache_packages_77ff974cddf37ce0f2_899c592263), (state, capture0, capture1, capture2, capture3,))
                        value_94 = _roots.keep(value_84(value_77, value_79, value_81, value_83))
                        value_95 = _Cell(value_94)
                        _stmt_stack[-1].append(value_95)
                        value_96 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSourceFunction_68759____8ca61ef335(state, value_74, value_75, value_95)
                        _stmt_stack[-1].append(value_96)
                        value_97 = _Cell(value_96)
                        _stmt_stack[-1].append(value_97)
                        value_98 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDefineMethod_36903____1b90d9c41b(state, value_72, value_73, value_97)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_99 = local_t2p_l2897_7dd120dcba_39
                        value_100 = _Cell(value_99)
                        _stmt_stack[-1].append(value_100)
                        value_101 = _Cell("add")
                        _stmt_stack[-1].append(value_101)
                        value_102 = _Cell("add")
                        _stmt_stack[-1].append(value_102)
                        value_103 = _Cell(1.0)
                        _stmt_stack[-1].append(value_103)
                        value_104 = local_t2p_l2894_69d91519a4_5
                        value_105 = _Cell(value_104)
                        _stmt_stack[-1].append(value_105)
                        value_106 = local_t2p_l2892_29ce2b5977_0.get()
                        _stmt_stack[-1].append(value_106)
                        value_107 = _Cell(value_106)
                        _stmt_stack[-1].append(value_107)
                        value_108 = local_t2p_l2893_68e7608564_1.get()
                        _stmt_stack[-1].append(value_108)
                        value_109 = _Cell(value_108)
                        _stmt_stack[-1].append(value_109)
                        value_110 = local_t2p_l2895_343d458a8a_9
                        value_111 = _Cell(value_110)
                        _stmt_stack[-1].append(value_111)
                        def value_112(capture0, capture1, capture2, capture3):
                            def invoke(argument4, argument5):
                                return fn____npm_cache_packages_77ff974cddf37ce0f2_59119aee59(state, capture0, capture1, capture2, capture3, _Cell(argument4), _Cell(argument5))
                            def clone():
                                value_113 = capture0.get()
                                value_114 = _Cell(value_113)
                                value_115 = capture1.get()
                                value_116 = _Cell(value_115)
                                value_117 = capture2.get()
                                value_118 = _Cell(value_117)
                                value_119 = capture3.get()
                                value_120 = _storage._copy_e18b50ad06c684(value_119, True)
                                value_121 = _Cell(value_120)
                                return value_112(value_114, value_116, value_118, value_121)
                            return _Function(fn____npm_cache_packages_77ff974cddf37ce0f2_59119aee59, invoke, clone, state._function_code(fn____npm_cache_packages_77ff974cddf37ce0f2_59119aee59), (state, capture0, capture1, capture2, capture3,))
                        value_122 = _roots.keep(value_112(value_105, value_107, value_109, value_111))
                        value_123 = _Cell(value_122)
                        _stmt_stack[-1].append(value_123)
                        value_124 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSourceFunction_68759____8ca61ef335(state, value_102, value_103, value_123)
                        _stmt_stack[-1].append(value_124)
                        value_125 = _Cell(value_124)
                        _stmt_stack[-1].append(value_125)
                        value_126 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDefineMethod_36903____1b90d9c41b(state, value_100, value_101, value_125)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_127 = local_t2p_l2897_7dd120dcba_39
                        value_128 = _Cell(value_127)
                        _stmt_stack[-1].append(value_128)
                        value_129 = _Cell("delete")
                        _stmt_stack[-1].append(value_129)
                        value_130 = _Cell("delete")
                        _stmt_stack[-1].append(value_130)
                        value_131 = _Cell(1.0)
                        _stmt_stack[-1].append(value_131)
                        value_132 = local_t2p_l2894_69d91519a4_5
                        value_133 = _Cell(value_132)
                        _stmt_stack[-1].append(value_133)
                        value_134 = local_t2p_l2892_29ce2b5977_0.get()
                        _stmt_stack[-1].append(value_134)
                        value_135 = _Cell(value_134)
                        _stmt_stack[-1].append(value_135)
                        value_136 = local_t2p_l2893_68e7608564_1.get()
                        _stmt_stack[-1].append(value_136)
                        value_137 = _Cell(value_136)
                        _stmt_stack[-1].append(value_137)
                        value_138 = local_t2p_l2895_343d458a8a_9
                        value_139 = _Cell(value_138)
                        _stmt_stack[-1].append(value_139)
                        def value_140(capture0, capture1, capture2, capture3):
                            def invoke(argument4, argument5):
                                return unit_d3902b21be09.fn____npm_cache_packages_77ff974cddf37ce0f2_a658960745(state, capture0, capture1, capture2, capture3, _Cell(argument4), _Cell(argument5))
                            def clone():
                                value_141 = capture0.get()
                                value_142 = _Cell(value_141)
                                value_143 = capture1.get()
                                value_144 = _Cell(value_143)
                                value_145 = capture2.get()
                                value_146 = _Cell(value_145)
                                value_147 = capture3.get()
                                value_148 = _storage._copy_e18b50ad06c684(value_147, True)
                                value_149 = _Cell(value_148)
                                return value_140(value_142, value_144, value_146, value_149)
                            return _Function(unit_d3902b21be09.fn____npm_cache_packages_77ff974cddf37ce0f2_a658960745, invoke, clone, state._function_code(unit_d3902b21be09.fn____npm_cache_packages_77ff974cddf37ce0f2_a658960745), (state, capture0, capture1, capture2, capture3,))
                        value_150 = _roots.keep(value_140(value_133, value_135, value_137, value_139))
                        value_151 = _Cell(value_150)
                        _stmt_stack[-1].append(value_151)
                        value_152 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSourceFunction_68759____8ca61ef335(state, value_130, value_131, value_151)
                        _stmt_stack[-1].append(value_152)
                        value_153 = _Cell(value_152)
                        _stmt_stack[-1].append(value_153)
                        value_154 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDefineMethod_36903____1b90d9c41b(state, value_128, value_129, value_153)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_155 = local_t2p_l2897_7dd120dcba_39
                        value_156 = _Cell(value_155)
                        _stmt_stack[-1].append(value_156)
                        value_157 = _Cell("clear")
                        _stmt_stack[-1].append(value_157)
                        value_158 = _Cell("clear")
                        _stmt_stack[-1].append(value_158)
                        value_159 = _Cell(0.0)
                        _stmt_stack[-1].append(value_159)
                        value_160 = local_t2p_l2894_69d91519a4_5
                        value_161 = _Cell(value_160)
                        _stmt_stack[-1].append(value_161)
                        value_162 = local_t2p_l2892_29ce2b5977_0.get()
                        _stmt_stack[-1].append(value_162)
                        value_163 = _Cell(value_162)
                        _stmt_stack[-1].append(value_163)
                        value_164 = local_t2p_l2893_68e7608564_1.get()
                        _stmt_stack[-1].append(value_164)
                        value_165 = _Cell(value_164)
                        _stmt_stack[-1].append(value_165)
                        value_166 = local_t2p_l2895_343d458a8a_9
                        value_167 = _Cell(value_166)
                        _stmt_stack[-1].append(value_167)
                        def value_168(capture0, capture1, capture2, capture3):
                            def invoke(argument4, argument5):
                                return unit_76991e6ba1af.fn____npm_cache_packages_77ff974cddf37ce0f2_b318bc6053(state, capture0, capture1, capture2, capture3, _Cell(argument4), _Cell(argument5))
                            def clone():
                                value_169 = capture0.get()
                                value_170 = _Cell(value_169)
                                value_171 = capture1.get()
                                value_172 = _Cell(value_171)
                                value_173 = capture2.get()
                                value_174 = _Cell(value_173)
                                value_175 = capture3.get()
                                value_176 = _storage._copy_e18b50ad06c684(value_175, True)
                                value_177 = _Cell(value_176)
                                return value_168(value_170, value_172, value_174, value_177)
                            return _Function(unit_76991e6ba1af.fn____npm_cache_packages_77ff974cddf37ce0f2_b318bc6053, invoke, clone, state._function_code(unit_76991e6ba1af.fn____npm_cache_packages_77ff974cddf37ce0f2_b318bc6053), (state, capture0, capture1, capture2, capture3,))
                        value_178 = _roots.keep(value_168(value_161, value_163, value_165, value_167))
                        value_179 = _Cell(value_178)
                        _stmt_stack[-1].append(value_179)
                        value_180 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSourceFunction_68759____8ca61ef335(state, value_158, value_159, value_179)
                        _stmt_stack[-1].append(value_180)
                        value_181 = _Cell(value_180)
                        _stmt_stack[-1].append(value_181)
                        value_182 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDefineMethod_36903____1b90d9c41b(state, value_156, value_157, value_181)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_183 = local_t2p_l2897_7dd120dcba_39
                        value_184 = _Cell(value_183)
                        _stmt_stack[-1].append(value_184)
                        value_185 = _Cell("values")
                        _stmt_stack[-1].append(value_185)
                        value_186 = _Cell("values")
                        _stmt_stack[-1].append(value_186)
                        value_187 = _Cell(0.0)
                        _stmt_stack[-1].append(value_187)
                        value_188 = local_t2p_l2894_69d91519a4_5
                        value_189 = _Cell(value_188)
                        _stmt_stack[-1].append(value_189)
                        value_190 = local_t2p_l2892_29ce2b5977_0.get()
                        _stmt_stack[-1].append(value_190)
                        value_191 = _Cell(value_190)
                        _stmt_stack[-1].append(value_191)
                        value_192 = local_t2p_l2893_68e7608564_1.get()
                        _stmt_stack[-1].append(value_192)
                        value_193 = _Cell(value_192)
                        _stmt_stack[-1].append(value_193)
                        value_194 = local_t2p_l2895_343d458a8a_9
                        value_195 = _Cell(value_194)
                        _stmt_stack[-1].append(value_195)
                        def value_196(capture0, capture1, capture2, capture3):
                            def invoke(argument4, argument5):
                                return unit_76991e6ba1af.fn____npm_cache_packages_77ff974cddf37ce0f2_6bf2c03649(state, capture0, capture1, capture2, capture3, _Cell(argument4), _Cell(argument5))
                            def clone():
                                value_197 = capture0.get()
                                value_198 = _Cell(value_197)
                                value_199 = capture1.get()
                                value_200 = _Cell(value_199)
                                value_201 = capture2.get()
                                value_202 = _Cell(value_201)
                                value_203 = capture3.get()
                                value_204 = _storage._copy_e18b50ad06c684(value_203, True)
                                value_205 = _Cell(value_204)
                                return value_196(value_198, value_200, value_202, value_205)
                            return _Function(unit_76991e6ba1af.fn____npm_cache_packages_77ff974cddf37ce0f2_6bf2c03649, invoke, clone, state._function_code(unit_76991e6ba1af.fn____npm_cache_packages_77ff974cddf37ce0f2_6bf2c03649), (state, capture0, capture1, capture2, capture3,))
                        value_206 = _roots.keep(value_196(value_189, value_191, value_193, value_195))
                        value_207 = _Cell(value_206)
                        _stmt_stack[-1].append(value_207)
                        value_208 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSourceFunction_68759____8ca61ef335(state, value_186, value_187, value_207)
                        _stmt_stack[-1].append(value_208)
                        value_209 = _Cell(value_208)
                        _stmt_stack[-1].append(value_209)
                        value_210 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDefineMethod_36903____1b90d9c41b(state, value_184, value_185, value_209)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_211 = local_t2p_l2897_7dd120dcba_39
                        value_212 = _Cell(value_211)
                        _stmt_stack[-1].append(value_212)
                        value_213 = _Cell("entries")
                        _stmt_stack[-1].append(value_213)
                        value_214 = _Cell("entries")
                        _stmt_stack[-1].append(value_214)
                        value_215 = _Cell(0.0)
                        _stmt_stack[-1].append(value_215)
                        value_216 = local_t2p_l2894_69d91519a4_5
                        value_217 = _Cell(value_216)
                        _stmt_stack[-1].append(value_217)
                        value_218 = local_t2p_l2892_29ce2b5977_0.get()
                        _stmt_stack[-1].append(value_218)
                        value_219 = _Cell(value_218)
                        _stmt_stack[-1].append(value_219)
                        value_220 = local_t2p_l2893_68e7608564_1.get()
                        _stmt_stack[-1].append(value_220)
                        value_221 = _Cell(value_220)
                        _stmt_stack[-1].append(value_221)
                        value_222 = local_t2p_l2895_343d458a8a_9
                        value_223 = _Cell(value_222)
                        _stmt_stack[-1].append(value_223)
                        def value_224(capture0, capture1, capture2, capture3):
                            def invoke(argument4, argument5):
                                return unit_96befe66df6e.fn____npm_cache_packages_77ff974cddf37ce0f2_2e84d5ddae(state, capture0, capture1, capture2, capture3, _Cell(argument4), _Cell(argument5))
                            def clone():
                                value_225 = capture0.get()
                                value_226 = _Cell(value_225)
                                value_227 = capture1.get()
                                value_228 = _Cell(value_227)
                                value_229 = capture2.get()
                                value_230 = _Cell(value_229)
                                value_231 = capture3.get()
                                value_232 = _storage._copy_e18b50ad06c684(value_231, True)
                                value_233 = _Cell(value_232)
                                return value_224(value_226, value_228, value_230, value_233)
                            return _Function(unit_96befe66df6e.fn____npm_cache_packages_77ff974cddf37ce0f2_2e84d5ddae, invoke, clone, state._function_code(unit_96befe66df6e.fn____npm_cache_packages_77ff974cddf37ce0f2_2e84d5ddae), (state, capture0, capture1, capture2, capture3,))
                        value_234 = _roots.keep(value_224(value_217, value_219, value_221, value_223))
                        value_235 = _Cell(value_234)
                        _stmt_stack[-1].append(value_235)
                        value_236 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSourceFunction_68759____8ca61ef335(state, value_214, value_215, value_235)
                        _stmt_stack[-1].append(value_236)
                        value_237 = _Cell(value_236)
                        _stmt_stack[-1].append(value_237)
                        value_238 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDefineMethod_36903____1b90d9c41b(state, value_212, value_213, value_237)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_239 = local_t2p_l2897_7dd120dcba_39
                        value_240 = _Cell(value_239)
                        _stmt_stack[-1].append(value_240)
                        value_241 = _Cell("keys")
                        _stmt_stack[-1].append(value_241)
                        value_242 = _Cell("keys")
                        _stmt_stack[-1].append(value_242)
                        value_243 = _Cell(0.0)
                        _stmt_stack[-1].append(value_243)
                        value_244 = local_t2p_l2894_69d91519a4_5
                        value_245 = _Cell(value_244)
                        _stmt_stack[-1].append(value_245)
                        value_246 = local_t2p_l2892_29ce2b5977_0.get()
                        _stmt_stack[-1].append(value_246)
                        value_247 = _Cell(value_246)
                        _stmt_stack[-1].append(value_247)
                        value_248 = local_t2p_l2893_68e7608564_1.get()
                        _stmt_stack[-1].append(value_248)
                        value_249 = _Cell(value_248)
                        _stmt_stack[-1].append(value_249)
                        value_250 = local_t2p_l2895_343d458a8a_9
                        value_251 = _Cell(value_250)
                        _stmt_stack[-1].append(value_251)
                        def value_252(capture0, capture1, capture2, capture3):
                            def invoke(argument4, argument5):
                                return unit_c3722fe670d9.fn____npm_cache_packages_77ff974cddf37ce0f2_12ae4e4259(state, capture0, capture1, capture2, capture3, _Cell(argument4), _Cell(argument5))
                            def clone():
                                value_253 = capture0.get()
                                value_254 = _Cell(value_253)
                                value_255 = capture1.get()
                                value_256 = _Cell(value_255)
                                value_257 = capture2.get()
                                value_258 = _Cell(value_257)
                                value_259 = capture3.get()
                                value_260 = _storage._copy_e18b50ad06c684(value_259, True)
                                value_261 = _Cell(value_260)
                                return value_252(value_254, value_256, value_258, value_261)
                            return _Function(unit_c3722fe670d9.fn____npm_cache_packages_77ff974cddf37ce0f2_12ae4e4259, invoke, clone, state._function_code(unit_c3722fe670d9.fn____npm_cache_packages_77ff974cddf37ce0f2_12ae4e4259), (state, capture0, capture1, capture2, capture3,))
                        value_262 = _roots.keep(value_252(value_245, value_247, value_249, value_251))
                        value_263 = _Cell(value_262)
                        _stmt_stack[-1].append(value_263)
                        value_264 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSourceFunction_68759____8ca61ef335(state, value_242, value_243, value_263)
                        _stmt_stack[-1].append(value_264)
                        value_265 = _Cell(value_264)
                        _stmt_stack[-1].append(value_265)
                        value_266 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDefineMethod_36903____1b90d9c41b(state, value_240, value_241, value_265)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_267 = local_t2p_l2897_7dd120dcba_39
                        value_268 = _Cell(value_267)
                        _stmt_stack[-1].append(value_268)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_269 = state.global____npm_cache_packages_77ff974cddf37ce0f2_978b8cd868.get()
                                _stmt_stack[-1].append(value_269)
                                value_270 = _Cell(value_269)
                                _stmt_stack[-1].append(value_270)
                                value_271 = _Cell("DRAFT_STATE")
                                _stmt_stack[-1].append(value_271)
                                value_272 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_270, value_271)
                                _stmt_stack[-1].append(value_272)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_273 = _Cell("Symbol")
                            _stmt_stack[-1].append(value_273)
                            value_274 = _Cell(True)
                            _stmt_stack[-1].append(value_274)
                            value_275 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_273, value_274)
                            _stmt_stack[-1].append(value_275)
                            value_276 = _Cell(value_275)
                            _stmt_stack[-1].append(value_276)
                            value_277 = _Cell("iterator")
                            _stmt_stack[-1].append(value_277)
                            value_278 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_276, value_277)
                            _stmt_stack[-1].append(value_278)
                            value_279 = value_278
                        value_280 = _Cell(value_279)
                        _stmt_stack[-1].append(value_280)
                        value_281 = unit_232313f05355.fn_t2p_rt_core_ts_jsToOwnKey_125877____571d12850b(state, value_280)
                        _stmt_stack[-1].append(value_281)
                        value_282 = _Cell(value_281)
                        _stmt_stack[-1].append(value_282)
                        value_283 = _Cell("")
                        _stmt_stack[-1].append(value_283)
                        value_284 = _Cell(0.0)
                        _stmt_stack[-1].append(value_284)
                        value_285 = local_t2p_l2894_69d91519a4_5
                        value_286 = _Cell(value_285)
                        _stmt_stack[-1].append(value_286)
                        value_287 = local_t2p_l2892_29ce2b5977_0.get()
                        _stmt_stack[-1].append(value_287)
                        value_288 = _Cell(value_287)
                        _stmt_stack[-1].append(value_288)
                        value_289 = local_t2p_l2893_68e7608564_1.get()
                        _stmt_stack[-1].append(value_289)
                        value_290 = _Cell(value_289)
                        _stmt_stack[-1].append(value_290)
                        value_291 = local_t2p_l2895_343d458a8a_9
                        value_292 = _Cell(value_291)
                        _stmt_stack[-1].append(value_292)
                        def value_293(capture0, capture1, capture2, capture3):
                            def invoke(argument4, argument5):
                                return unit_c3722fe670d9.fn____npm_cache_packages_77ff974cddf37ce0f2_fd28155abf(state, capture0, capture1, capture2, capture3, _Cell(argument4), _Cell(argument5))
                            def clone():
                                value_294 = capture0.get()
                                value_295 = _Cell(value_294)
                                value_296 = capture1.get()
                                value_297 = _Cell(value_296)
                                value_298 = capture2.get()
                                value_299 = _Cell(value_298)
                                value_300 = capture3.get()
                                value_301 = _storage._copy_e18b50ad06c684(value_300, True)
                                value_302 = _Cell(value_301)
                                return value_293(value_295, value_297, value_299, value_302)
                            return _Function(unit_c3722fe670d9.fn____npm_cache_packages_77ff974cddf37ce0f2_fd28155abf, invoke, clone, state._function_code(unit_c3722fe670d9.fn____npm_cache_packages_77ff974cddf37ce0f2_fd28155abf), (state, capture0, capture1, capture2, capture3,))
                        value_303 = _roots.keep(value_293(value_286, value_288, value_290, value_292))
                        value_304 = _Cell(value_303)
                        _stmt_stack[-1].append(value_304)
                        value_305 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSourceFunction_68759____8ca61ef335(state, value_283, value_284, value_304)
                        _stmt_stack[-1].append(value_305)
                        value_306 = _Cell(value_305)
                        _stmt_stack[-1].append(value_306)
                        value_307 = _Cell("method")
                        _stmt_stack[-1].append(value_307)
                        value_308 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDefineComputedClassMeth_14109cd3e9(state, value_268, value_282, value_306, value_307)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_309 = local_t2p_l2897_7dd120dcba_39
                        value_310 = _Cell(value_309)
                        _stmt_stack[-1].append(value_310)
                        value_311 = _Cell("forEach")
                        _stmt_stack[-1].append(value_311)
                        value_312 = _Cell("forEach")
                        _stmt_stack[-1].append(value_312)
                        value_313 = _Cell(2.0)
                        _stmt_stack[-1].append(value_313)
                        value_314 = local_t2p_l2894_69d91519a4_5
                        value_315 = _Cell(value_314)
                        _stmt_stack[-1].append(value_315)
                        value_316 = local_t2p_l2892_29ce2b5977_0.get()
                        _stmt_stack[-1].append(value_316)
                        value_317 = _Cell(value_316)
                        _stmt_stack[-1].append(value_317)
                        value_318 = local_t2p_l2893_68e7608564_1.get()
                        _stmt_stack[-1].append(value_318)
                        value_319 = _Cell(value_318)
                        _stmt_stack[-1].append(value_319)
                        value_320 = local_t2p_l2895_343d458a8a_9
                        value_321 = _Cell(value_320)
                        _stmt_stack[-1].append(value_321)
                        def value_322(capture0, capture1, capture2, capture3):
                            def invoke(argument4, argument5):
                                return unit_609a8d483fcd.fn____npm_cache_packages_77ff974cddf37ce0f2_8b67a56e62(state, capture0, capture1, capture2, capture3, _Cell(argument4), _Cell(argument5))
                            def clone():
                                value_323 = capture0.get()
                                value_324 = _Cell(value_323)
                                value_325 = capture1.get()
                                value_326 = _Cell(value_325)
                                value_327 = capture2.get()
                                value_328 = _Cell(value_327)
                                value_329 = capture3.get()
                                value_330 = _storage._copy_e18b50ad06c684(value_329, True)
                                value_331 = _Cell(value_330)
                                return value_322(value_324, value_326, value_328, value_331)
                            return _Function(unit_609a8d483fcd.fn____npm_cache_packages_77ff974cddf37ce0f2_8b67a56e62, invoke, clone, state._function_code(unit_609a8d483fcd.fn____npm_cache_packages_77ff974cddf37ce0f2_8b67a56e62), (state, capture0, capture1, capture2, capture3,))
                        value_332 = _roots.keep(value_322(value_315, value_317, value_319, value_321))
                        value_333 = _Cell(value_332)
                        _stmt_stack[-1].append(value_333)
                        value_334 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSourceFunction_68759____8ca61ef335(state, value_312, value_313, value_333)
                        _stmt_stack[-1].append(value_334)
                        value_335 = _Cell(value_334)
                        _stmt_stack[-1].append(value_335)
                        value_336 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDefineMethod_36903____1b90d9c41b(state, value_310, value_311, value_335)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_337 = local_t2p_l2894_69d91519a4_5
                        value_338 = _Cell(value_337)
                        _stmt_stack[-1].append(value_338)
                        value_339 = local_t2p_l2896_f91db88369_34
                        value_340 = _Cell(value_339)
                        _stmt_stack[-1].append(value_340)
                        value_341 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_338, value_340)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_342 = local_t2p_l2896_f91db88369_34
                    value_343 = value_342
                _roots.operands[0].append(value_343)
                return value_343
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_b7457a9f2f = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_b7457a9f2f(state):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_b7457a9f2f"
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_b7457a9f2f, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_b7457a9f2f:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_b7457a9f2f = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("dontMutateMethodOverride")
                _stmt_stack[-1].append(value_1)
                value_2 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleVarCell_5723____00f4678e59(state, value_1)
                _stmt_stack[-1].append(value_2)
                _roots.operands[0].append(value_2)
                return value_2
            except (_Return, _Thrown) as _stmt_error:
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
