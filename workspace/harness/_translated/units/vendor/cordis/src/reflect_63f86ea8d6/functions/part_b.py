# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_cordis_src_reflect_ts_t2p_module__24185388a6 = False
def fn_vendor_cordis_src_reflect_ts_t2p_module__24185388a6(state):
    "Generated function: fn_vendor_cordis_src_reflect_ts_t2p_module__24185388a6"
    global _linked_fn_vendor_cordis_src_reflect_ts_t2p_module__24185388a6, unit_5b13a77dc822
    if not _linked_fn_vendor_cordis_src_reflect_ts_t2p_module__24185388a6:
        from harness._translated.units.vendor.cordis.src import utils_462e68b147 as unit_5b13a77dc822
        _linked_fn_vendor_cordis_src_reflect_ts_t2p_module__24185388a6 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_vendor_cordis_src_reflect_ts_t2p_call_ve_777c6e9d6b = False
def fn_vendor_cordis_src_reflect_ts_t2p_call_ve_777c6e9d6b(state, local_t2p_l129_56603719a4_0, local_t2p_l130_57da4bd172_1, local_t2p_l131_8161343142_2, local_t2p_l132_5f21fb8a24_3):
    "Generated function: fn_vendor_cordis_src_reflect_ts_t2p_call_ve_777c6e9d6b"
    global _linked_fn_vendor_cordis_src_reflect_ts_t2p_call_ve_777c6e9d6b, unit_621a3ceec29a, unit_f27a6b9cd6f7
    if not _linked_fn_vendor_cordis_src_reflect_ts_t2p_call_ve_777c6e9d6b:
        from harness._translated.units.vendor.cordis.src.reflect_63f86ea8d6.functions import part_0 as unit_621a3ceec29a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_vendor_cordis_src_reflect_ts_t2p_call_ve_777c6e9d6b = True
    with state._heap.frame(state, (local_t2p_l129_56603719a4_0, local_t2p_l130_57da4bd172_1, local_t2p_l131_8161343142_2, local_t2p_l132_5f21fb8a24_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l130_57da4bd172_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l132_5f21fb8a24_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l129_56603719a4_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l132_5f21fb8a24_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsArg_101704____8d13839372(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_621a3ceec29a.fn_vendor_cordis_src_reflect_ts_enhanceAcce_41366f7563(state, value_6, value_8, value_10, value_15)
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

_linked_fn_vendor_cordis_src_reflect_ts_t2p_method__9482793841 = False
def fn_vendor_cordis_src_reflect_ts_t2p_method__9482793841(state, local_t2p_l487_b0a398fc1c_0, local_t2p_l488_78b76163f2_1, local_t2p_l489_42336b02b8_2, local_t2p_l490_58e23165ad_3):
    "Generated function: fn_vendor_cordis_src_reflect_ts_t2p_method__9482793841"
    global _linked_fn_vendor_cordis_src_reflect_ts_t2p_method__9482793841, unit_0318d9b8e7b9, unit_232313f05355, unit_4d89f1d7a209, unit_5b13a77dc822, unit_5f1acd6a945c, unit_7b3fe7ddb961, unit_7e146a847f0c, unit_8bbb157562b1, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_reflect_ts_t2p_method__9482793841:
        from harness._translated.units.vendor.cordis.src.reflect_63f86ea8d6.functions import part_1 as unit_0318d9b8e7b9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from harness._translated.units.vendor.cordis.src import utils_462e68b147 as unit_5b13a77dc822
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from harness._translated.units.vendor.cordis.src.reflect_63f86ea8d6.functions import part_7 as unit_7e146a847f0c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_reflect_ts_t2p_method__9482793841 = True
    with state._heap.frame(state, (local_t2p_l487_b0a398fc1c_0, local_t2p_l488_78b76163f2_1, local_t2p_l489_42336b02b8_2, local_t2p_l490_58e23165ad_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_5 = local_t2p_l490_58e23165ad_3.get()
                        local_t2p_l491_126243e8fb_5 = value_5
                        _roots.scopes[-1].append(local_t2p_l491_126243e8fb_5)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_7 = local_t2p_l491_126243e8fb_5
                    value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                    _stmt_stack[-1].append(value_8)
                    value_9 = _storage._equal_1aae260824799b(value_7, value_8)
                    if value_9:
                        value_11 = _Cell("")
                        _stmt_stack[-1].append(value_11)
                        value_12 = _Cell(2.0)
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell("")
                        _stmt_stack[-1].append(value_13)
                        value_14 = _Cell(False)
                        _stmt_stack[-1].append(value_14)
                        value_15 = _Cell(True)
                        _stmt_stack[-1].append(value_15)
                        value_16 = local_t2p_l487_b0a398fc1c_0.get()
                        _stmt_stack[-1].append(value_16)
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = local_t2p_l488_78b76163f2_1.get()
                        _stmt_stack[-1].append(value_18)
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        def value_20(capture0, capture1):
                            def invoke(argument2, argument3, argument4, argument5):
                                return unit_7e146a847f0c.fn_vendor_cordis_src_reflect_ts_t2p_call_14_e6c70a58c3(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                            def clone():
                                value_21 = capture0.get()
                                value_22 = _Cell(value_21)
                                value_23 = capture1.get()
                                value_24 = _storage._copy_1aae260824799b(value_23, True)
                                value_25 = _Cell(value_24)
                                return value_20(value_22, value_25)
                            return _Function(unit_7e146a847f0c.fn_vendor_cordis_src_reflect_ts_t2p_call_14_e6c70a58c3, invoke, clone, state._function_code(unit_7e146a847f0c.fn_vendor_cordis_src_reflect_ts_t2p_call_14_e6c70a58c3), (state, capture0, capture1,))
                        value_26 = _roots.keep(value_20(value_17, value_19))
                        value_27 = _Cell(value_26)
                        _stmt_stack[-1].append(value_27)
                        value_28 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsSourceCallable_69130____6efd203900(state, value_11, value_12, value_13, value_14, value_15, value_27)
                        _stmt_stack[-1].append(value_28)
                        value_10 = value_28
                    else:
                        value_29 = local_t2p_l491_126243e8fb_5
                        value_10 = value_29
                    value_30 = _roots.keep(value_10)
                local_t2p_l492_e3178678e3_30 = _roots.bind(_Cell(value_30))
            except (_Return, _Thrown) as _stmt_error:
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
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_32 = local_t2p_l488_78b76163f2_1.get()
                                _stmt_stack[-1].append(value_32)
                                value_33 = _Cell(value_32)
                                _stmt_stack[-1].append(value_33)
                                value_34 = _Cell("ctx")
                                _stmt_stack[-1].append(value_34)
                                value_35 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGet_38895____f78c9a5243(state, value_33, value_34)
                                _stmt_stack[-1].append(value_35)
                                value_36 = _Cell(value_35)
                                _stmt_stack[-1].append(value_36)
                                value_37 = _Cell("registry")
                                _stmt_stack[-1].append(value_37)
                                value_38 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGet_38895____f78c9a5243(state, value_36, value_37)
                                _stmt_stack[-1].append(value_38)
                                local_t2p_l493_fa8f39ed4f_38 = value_38
                                _roots.scopes[-1].append(local_t2p_l493_fa8f39ed4f_38)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_40 = local_t2p_l493_fa8f39ed4f_38
                                value_41 = _Cell(value_40)
                                _stmt_stack[-1].append(value_41)
                                value_42 = "values"
                                value_43 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_42,))
                                _stmt_stack[-1].append(value_43)
                                value_44 = _Cell(value_43)
                                _stmt_stack[-1].append(value_44)
                                value_45 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1255_251b4da8fa(state, value_41, value_44)
                                _stmt_stack[-1].append(value_45)
                                local_t2p_l494_ab787e6efb_45 = value_45
                                _roots.scopes[-1].append(local_t2p_l494_ab787e6efb_45)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_47 = local_t2p_l493_fa8f39ed4f_38
                                value_48 = _Cell(value_47)
                                _stmt_stack[-1].append(value_48)
                                value_49 = local_t2p_l494_ab787e6efb_45
                                value_50 = _Cell(value_49)
                                _stmt_stack[-1].append(value_50)
                                value_51 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGetProperty_39112____96a7e7e75f(state, value_48, value_50)
                                _stmt_stack[-1].append(value_51)
                                local_t2p_l495_67f356c5ec_51 = value_51
                                _roots.scopes[-1].append(local_t2p_l495_67f356c5ec_51)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_53 = local_t2p_l495_67f356c5ec_51
                            value_54 = _Cell(value_53)
                            _stmt_stack[-1].append(value_54)
                            value_55 = local_t2p_l493_fa8f39ed4f_38
                            value_56 = _Cell(value_55)
                            _stmt_stack[-1].append(value_56)
                            value_57 = local_t2p_l494_ab787e6efb_45
                            value_58 = _Cell(value_57)
                            _stmt_stack[-1].append(value_58)
                            with _roots.heap.scope_context:
                                try:
                                    value_59 = _Vector([], 0)
                                    local_t2p_l496_5b2a6fdfe1_59 = _roots.bind(_Cell(value_59))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_61 = _roots.keep(local_t2p_l496_5b2a6fdfe1_59)
                                value_62 = value_61
                            value_63 = _Cell(value_62)
                            _stmt_stack[-1].append(value_63)
                            value_64 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsCallPropertyMember_1295_1cec54a4ab(state, value_54, value_56, value_58, value_63)
                            _stmt_stack[-1].append(value_64)
                            value_65 = value_64
                        value_66 = _Cell(value_65)
                        _stmt_stack[-1].append(value_66)
                        value_67 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsForOfStart_280231____32caae7672(state, value_66)
                        _stmt_stack[-1].append(value_67)
                        local_t2p_l497_ae6655a79d_67 = _roots.bind(_Cell(value_67))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_69 = local_t2p_l497_ae6655a79d_67.get()
                        _stmt_stack[-1].append(value_69)
                        value_70 = _Cell(value_69)
                        _stmt_stack[-1].append(value_70)
                        value_71 = _Cell(0.0)
                        _stmt_stack[-1].append(value_71)
                        value_72 = unit_232313f05355.fn_t2p_rt_core_ts_jsForOfNext_283545____01d2c89fb4(state, value_70, value_71)
                        local_t2p_l498_469f77a78e_72 = value_72
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_74 = None
                        try:
                            try:
                                with _roots.heap.statement_context:
                                    while True:
                                        try:
                                            value_76 = local_t2p_l498_469f77a78e_72
                                            value_77 = value_76 >= 0.0
                                            value_78 = value_77
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        if not value_78:
                                            break
                                        try:
                                            def value_79():
                                                nonlocal local_t2p_l498_469f77a78e_72
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_80 = local_t2p_l497_ae6655a79d_67.get()
                                                        _stmt_stack[-1].append(value_80)
                                                        value_81 = _Cell(value_80)
                                                        _stmt_stack[-1].append(value_81)
                                                        value_82 = local_t2p_l498_469f77a78e_72
                                                        value_83 = _Cell(value_82)
                                                        _stmt_stack[-1].append(value_83)
                                                        value_84 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfAt_285072____8b648fea1d(state, value_81, value_83)
                                                        _stmt_stack[-1].append(value_84)
                                                        local_t2p_l499_e1383f4d52_84 = value_84
                                                        _roots.scopes[-1].append(local_t2p_l499_e1383f4d52_84)
                                                    with _roots.heap.statement_context:
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_86 = local_t2p_l499_e1383f4d52_84
                                                                value_87 = _Cell(value_86)
                                                                _stmt_stack[-1].append(value_87)
                                                                value_88 = _Cell("fibers")
                                                                _stmt_stack[-1].append(value_88)
                                                                value_89 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGet_38895____f78c9a5243(state, value_87, value_88)
                                                                _stmt_stack[-1].append(value_89)
                                                                value_90 = _Cell(value_89)
                                                                _stmt_stack[-1].append(value_90)
                                                                value_91 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsForOfStart_280231____32caae7672(state, value_90)
                                                                _stmt_stack[-1].append(value_91)
                                                                local_t2p_l500_93817ce5d7_91 = _roots.bind(_Cell(value_91))
                                                            with _roots.heap.statement_context:
                                                                value_93 = local_t2p_l500_93817ce5d7_91.get()
                                                                _stmt_stack[-1].append(value_93)
                                                                value_94 = _Cell(value_93)
                                                                _stmt_stack[-1].append(value_94)
                                                                value_95 = _Cell(0.0)
                                                                _stmt_stack[-1].append(value_95)
                                                                value_96 = unit_232313f05355.fn_t2p_rt_core_ts_jsForOfNext_283545____01d2c89fb4(state, value_94, value_95)
                                                                local_t2p_l501_1fb8749e80_96 = value_96
                                                            with _roots.heap.statement_context:
                                                                value_98 = None
                                                                try:
                                                                    try:
                                                                        with _roots.heap.statement_context:
                                                                            while True:
                                                                                try:
                                                                                    value_100 = local_t2p_l501_1fb8749e80_96
                                                                                    value_101 = value_100 >= 0.0
                                                                                    value_102 = value_101
                                                                                finally:
                                                                                    if _stmt_heap.tables:
                                                                                        _stmt_heap.work += 1
                                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                            _stmt_heap.collect()
                                                                                if not value_102:
                                                                                    break
                                                                                try:
                                                                                    with _roots.heap.scope_context:
                                                                                        with _roots.heap.statement_context:
                                                                                            value_103 = local_t2p_l500_93817ce5d7_91.get()
                                                                                            _stmt_stack[-1].append(value_103)
                                                                                            value_104 = _Cell(value_103)
                                                                                            _stmt_stack[-1].append(value_104)
                                                                                            value_105 = local_t2p_l501_1fb8749e80_96
                                                                                            value_106 = _Cell(value_105)
                                                                                            _stmt_stack[-1].append(value_106)
                                                                                            value_107 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfAt_285072____8b648fea1d(state, value_104, value_106)
                                                                                            _stmt_stack[-1].append(value_107)
                                                                                            local_t2p_l502_99e128b1e4_107 = _roots.bind(_Cell(value_107))
                                                                                        with _roots.heap.statement_context:
                                                                                            value_109 = _Cell("hasUpdate")
                                                                                            _stmt_stack[-1].append(value_109)
                                                                                            value_110 = _Cell(True)
                                                                                            _stmt_stack[-1].append(value_110)
                                                                                            value_111 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_109, value_110)
                                                                                            _stmt_stack[-1].append(value_111)
                                                                                            local_t2p_l503_ed16e6bea3_111 = _roots.bind(_Cell(value_111))
                                                                                        with _roots.heap.statement_context:
                                                                                            value_113 = local_t2p_l503_ed16e6bea3_111.get()
                                                                                            _stmt_stack[-1].append(value_113)
                                                                                            value_114 = _Cell(value_113)
                                                                                            _stmt_stack[-1].append(value_114)
                                                                                            value_115 = False
                                                                                            value_116 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_115,))
                                                                                            _stmt_stack[-1].append(value_116)
                                                                                            value_117 = _Cell(value_116)
                                                                                            _stmt_stack[-1].append(value_117)
                                                                                            value_118 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_114, value_117)
                                                                                        with _roots.heap.statement_context:
                                                                                            def value_119():
                                                                                                nonlocal local_t2p_l498_469f77a78e_72, local_t2p_l501_1fb8749e80_96
                                                                                                with _roots.heap.scope_context:
                                                                                                    with _roots.heap.statement_context:
                                                                                                        value_120 = local_t2p_l489_42336b02b8_2.get()
                                                                                                        _stmt_stack[-1].append(value_120)
                                                                                                        value_121 = _Cell(value_120)
                                                                                                        _stmt_stack[-1].append(value_121)
                                                                                                        value_122 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsForOfStart_280231____32caae7672(state, value_121)
                                                                                                        _stmt_stack[-1].append(value_122)
                                                                                                        local_t2p_l504_6040cb87d3_122 = value_122
                                                                                                        _roots.scopes[-1].append(local_t2p_l504_6040cb87d3_122)
                                                                                                    with _roots.heap.statement_context:
                                                                                                        value_124 = local_t2p_l504_6040cb87d3_122
                                                                                                        value_125 = _Cell(value_124)
                                                                                                        _stmt_stack[-1].append(value_125)
                                                                                                        value_126 = _Cell(0.0)
                                                                                                        _stmt_stack[-1].append(value_126)
                                                                                                        value_127 = unit_232313f05355.fn_t2p_rt_core_ts_jsForOfNext_283545____01d2c89fb4(state, value_125, value_126)
                                                                                                        local_t2p_l505_c54c4e8bce_127 = value_127
                                                                                                    with _roots.heap.statement_context:
                                                                                                        value_129 = None
                                                                                                        try:
                                                                                                            try:
                                                                                                                with _roots.heap.statement_context:
                                                                                                                    while True:
                                                                                                                        try:
                                                                                                                            value_131 = local_t2p_l505_c54c4e8bce_127
                                                                                                                            value_132 = value_131 >= 0.0
                                                                                                                            value_133 = value_132
                                                                                                                        finally:
                                                                                                                            if _stmt_heap.tables:
                                                                                                                                _stmt_heap.work += 1
                                                                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                                                    _stmt_heap.collect()
                                                                                                                        if not value_133:
                                                                                                                            break
                                                                                                                        try:
                                                                                                                            with _roots.heap.statement_context:
                                                                                                                                value_134 = local_t2p_l504_6040cb87d3_122
                                                                                                                                value_135 = _Cell(value_134)
                                                                                                                                _stmt_stack[-1].append(value_135)
                                                                                                                                value_136 = local_t2p_l505_c54c4e8bce_127
                                                                                                                                value_137 = _Cell(value_136)
                                                                                                                                _stmt_stack[-1].append(value_137)
                                                                                                                                value_138 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfAt_285072____8b648fea1d(state, value_135, value_137)
                                                                                                                                _stmt_stack[-1].append(value_138)
                                                                                                                                value_139 = _Cell(value_138)
                                                                                                                                _stmt_stack[-1].append(value_139)
                                                                                                                                value_140 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsToStringChecked_132817__af5e2a46aa(state, value_139)
                                                                                                                                local_t2p_l506_edb8dfdf9f_140 = value_140
                                                                                                                            with _roots.heap.statement_context:
                                                                                                                                value_142 = local_t2p_l502_99e128b1e4_107.get()
                                                                                                                                _stmt_stack[-1].append(value_142)
                                                                                                                                value_143 = _Cell(value_142)
                                                                                                                                _stmt_stack[-1].append(value_143)
                                                                                                                                value_144 = _Cell("inject")
                                                                                                                                _stmt_stack[-1].append(value_144)
                                                                                                                                value_145 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGet_38895____f78c9a5243(state, value_143, value_144)
                                                                                                                                _stmt_stack[-1].append(value_145)
                                                                                                                                value_146 = _Cell(value_145)
                                                                                                                                _stmt_stack[-1].append(value_146)
                                                                                                                                value_147 = local_t2p_l506_edb8dfdf9f_140
                                                                                                                                value_148 = value_147
                                                                                                                                value_149 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_148,))
                                                                                                                                _stmt_stack[-1].append(value_149)
                                                                                                                                value_150 = _Cell(value_149)
                                                                                                                                _stmt_stack[-1].append(value_150)
                                                                                                                                value_151 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsIn_387398____073eab37f3(state, value_146, value_150)
                                                                                                                                value_152 = value_151
                                                                                                                                value_153 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_152,))
                                                                                                                                _stmt_stack[-1].append(value_153)
                                                                                                                                value_154 = _Cell(value_153)
                                                                                                                                _stmt_stack[-1].append(value_154)
                                                                                                                                value_155 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsTruthy_133211____8c97211726(state, value_154)
                                                                                                                                value_156 = not (value_155)
                                                                                                                                value_157 = value_156
                                                                                                                                value_158 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_157,))
                                                                                                                                _stmt_stack[-1].append(value_158)
                                                                                                                                value_159 = _Cell(value_158)
                                                                                                                                _stmt_stack[-1].append(value_159)
                                                                                                                                value_160 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsTruthy_133211____8c97211726(state, value_159)
                                                                                                                                if value_160:
                                                                                                                                    with _roots.heap.statement_context:
                                                                                                                                        raise _Continue()
                                                                                                                                else:
                                                                                                                                    pass
                                                                                                                            with _roots.heap.statement_context:
                                                                                                                                value_161 = local_t2p_l492_e3178678e3_30.get()
                                                                                                                                _stmt_stack[-1].append(value_161)
                                                                                                                                value_162 = _Cell(value_161)
                                                                                                                                _stmt_stack[-1].append(value_162)
                                                                                                                                value_163 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                                                                                                                                _stmt_stack[-1].append(value_163)
                                                                                                                                value_164 = _Cell(value_163)
                                                                                                                                _stmt_stack[-1].append(value_164)
                                                                                                                                with _roots.heap.scope_context:
                                                                                                                                    with _roots.heap.statement_context:
                                                                                                                                        value_165 = local_t2p_l502_99e128b1e4_107.get()
                                                                                                                                        _stmt_stack[-1].append(value_165)
                                                                                                                                        value_166 = _Cell(value_165)
                                                                                                                                        _stmt_stack[-1].append(value_166)
                                                                                                                                        value_167 = _Cell("ctx")
                                                                                                                                        _stmt_stack[-1].append(value_167)
                                                                                                                                        value_168 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGet_38895____f78c9a5243(state, value_166, value_167)
                                                                                                                                        _stmt_stack[-1].append(value_168)
                                                                                                                                        value_169 = _Cell(value_168)
                                                                                                                                        _stmt_stack[-1].append(value_169)
                                                                                                                                        value_170 = local_t2p_l506_edb8dfdf9f_140
                                                                                                                                        value_171 = value_170
                                                                                                                                        value_172 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_171,))
                                                                                                                                        _stmt_stack[-1].append(value_172)
                                                                                                                                        value_173 = _Cell(value_172)
                                                                                                                                        _stmt_stack[-1].append(value_173)
                                                                                                                                        value_174 = _roots.keep(_Vector([value_169, value_173], 2))
                                                                                                                                        local_t2p_l507_974132fc1e_174 = _roots.bind(_Cell(value_174))
                                                                                                                                    value_176 = _roots.keep(local_t2p_l507_974132fc1e_174)
                                                                                                                                    value_177 = value_176
                                                                                                                                value_178 = _Cell(value_177)
                                                                                                                                _stmt_stack[-1].append(value_178)
                                                                                                                                value_179 = _Cell("filter")
                                                                                                                                _stmt_stack[-1].append(value_179)
                                                                                                                                value_180 = _Cell(True)
                                                                                                                                _stmt_stack[-1].append(value_180)
                                                                                                                                value_181 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsCallSource_90095____9e7a3d4205(state, value_162, value_164, value_178, value_179, value_180)
                                                                                                                                _stmt_stack[-1].append(value_181)
                                                                                                                                value_182 = _Cell(value_181)
                                                                                                                                _stmt_stack[-1].append(value_182)
                                                                                                                                value_183 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsTruthy_133211____8c97211726(state, value_182)
                                                                                                                                value_184 = not (value_183)
                                                                                                                                value_185 = value_184
                                                                                                                                value_186 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_185,))
                                                                                                                                _stmt_stack[-1].append(value_186)
                                                                                                                                value_187 = _Cell(value_186)
                                                                                                                                _stmt_stack[-1].append(value_187)
                                                                                                                                value_188 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsTruthy_133211____8c97211726(state, value_187)
                                                                                                                                if value_188:
                                                                                                                                    with _roots.heap.statement_context:
                                                                                                                                        raise _Continue()
                                                                                                                                else:
                                                                                                                                    pass
                                                                                                                            with _roots.heap.statement_context:
                                                                                                                                with _roots.heap.scope_context:
                                                                                                                                    with _roots.heap.scope_context:
                                                                                                                                        try:
                                                                                                                                            value_189 = True
                                                                                                                                            value_190 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_189,))
                                                                                                                                            local_t2p_l508_c00033ee7a_190 = value_190
                                                                                                                                            _roots.scopes[-1].append(local_t2p_l508_c00033ee7a_190)
                                                                                                                                        finally:
                                                                                                                                            if _stmt_heap.tables:
                                                                                                                                                _stmt_heap.work += 1
                                                                                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                                                                    _stmt_heap.collect()
                                                                                                                                        with _roots.heap.statement_context:
                                                                                                                                            value_192 = local_t2p_l503_ed16e6bea3_111.get()
                                                                                                                                            _stmt_stack[-1].append(value_192)
                                                                                                                                            value_193 = _Cell(value_192)
                                                                                                                                            _stmt_stack[-1].append(value_193)
                                                                                                                                            value_194 = local_t2p_l508_c00033ee7a_190
                                                                                                                                            value_195 = _Cell(value_194)
                                                                                                                                            _stmt_stack[-1].append(value_195)
                                                                                                                                            value_196 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_193, value_195)
                                                                                                                                        value_197 = local_t2p_l508_c00033ee7a_190
                                                                                                                                        value_198 = value_197
                                                                                                                                    value_199 = _roots.keep(value_198)
                                                                                                                            with _roots.heap.statement_context:
                                                                                                                                with _roots.heap.scope_context:
                                                                                                                                    try:
                                                                                                                                        value_200 = local_t2p_l502_99e128b1e4_107.get()
                                                                                                                                        local_t2p_l509_30ff9f5cf5_200 = value_200
                                                                                                                                        _roots.scopes[-1].append(local_t2p_l509_30ff9f5cf5_200)
                                                                                                                                    finally:
                                                                                                                                        if _stmt_heap.tables:
                                                                                                                                            _stmt_heap.work += 1
                                                                                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                                                                _stmt_heap.collect()
                                                                                                                                    with _roots.heap.statement_context:
                                                                                                                                        value_202 = local_t2p_l509_30ff9f5cf5_200
                                                                                                                                        value_203 = _Cell(value_202)
                                                                                                                                        _stmt_stack[-1].append(value_203)
                                                                                                                                        value_204 = "_checkImpl"
                                                                                                                                        value_205 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_204,))
                                                                                                                                        _stmt_stack[-1].append(value_205)
                                                                                                                                        value_206 = _Cell(value_205)
                                                                                                                                        _stmt_stack[-1].append(value_206)
                                                                                                                                        value_207 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1255_251b4da8fa(state, value_203, value_206)
                                                                                                                                        _stmt_stack[-1].append(value_207)
                                                                                                                                        local_t2p_l510_f728cb540b_207 = value_207
                                                                                                                                        _roots.scopes[-1].append(local_t2p_l510_f728cb540b_207)
                                                                                                                                    with _roots.heap.statement_context:
                                                                                                                                        value_209 = local_t2p_l509_30ff9f5cf5_200
                                                                                                                                        value_210 = _Cell(value_209)
                                                                                                                                        _stmt_stack[-1].append(value_210)
                                                                                                                                        value_211 = local_t2p_l510_f728cb540b_207
                                                                                                                                        value_212 = _Cell(value_211)
                                                                                                                                        _stmt_stack[-1].append(value_212)
                                                                                                                                        value_213 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGetProperty_39112____96a7e7e75f(state, value_210, value_212)
                                                                                                                                        _stmt_stack[-1].append(value_213)
                                                                                                                                        local_t2p_l511_fda375da5f_213 = value_213
                                                                                                                                        _roots.scopes[-1].append(local_t2p_l511_fda375da5f_213)
                                                                                                                                    value_215 = local_t2p_l511_fda375da5f_213
                                                                                                                                    value_216 = _Cell(value_215)
                                                                                                                                    _stmt_stack[-1].append(value_216)
                                                                                                                                    value_217 = local_t2p_l509_30ff9f5cf5_200
                                                                                                                                    value_218 = _Cell(value_217)
                                                                                                                                    _stmt_stack[-1].append(value_218)
                                                                                                                                    value_219 = local_t2p_l510_f728cb540b_207
                                                                                                                                    value_220 = _Cell(value_219)
                                                                                                                                    _stmt_stack[-1].append(value_220)
                                                                                                                                    with _roots.heap.scope_context:
                                                                                                                                        try:
                                                                                                                                            value_221 = local_t2p_l506_edb8dfdf9f_140
                                                                                                                                            value_222 = value_221
                                                                                                                                            value_223 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_222,))
                                                                                                                                            value_224 = _Cell(value_223)
                                                                                                                                            value_225 = _Vector([value_224], 1)
                                                                                                                                            local_t2p_l512_06d1e42187_225 = _roots.bind(_Cell(value_225))
                                                                                                                                        finally:
                                                                                                                                            if _stmt_heap.tables:
                                                                                                                                                _stmt_heap.work += 1
                                                                                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                                                                    _stmt_heap.collect()
                                                                                                                                        value_227 = _roots.keep(local_t2p_l512_06d1e42187_225)
                                                                                                                                        value_228 = value_227
                                                                                                                                    value_229 = _Cell(value_228)
                                                                                                                                    _stmt_stack[-1].append(value_229)
                                                                                                                                    value_230 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsCallPropertyMember_1295_1cec54a4ab(state, value_216, value_218, value_220, value_229)
                                                                                                                                    _stmt_stack[-1].append(value_230)
                                                                                                                                    value_231 = value_230
                                                                                                                        except _Continue:
                                                                                                                            pass
                                                                                                                        except _Break:
                                                                                                                            break
                                                                                                                        try:
                                                                                                                            with _roots.heap.statement_context:
                                                                                                                                value_232 = local_t2p_l504_6040cb87d3_122
                                                                                                                                value_233 = _Cell(value_232)
                                                                                                                                _stmt_stack[-1].append(value_233)
                                                                                                                                value_234 = local_t2p_l505_c54c4e8bce_127
                                                                                                                                value_235 = value_234 + 1.0
                                                                                                                                value_236 = _Cell(value_235)
                                                                                                                                _stmt_stack[-1].append(value_236)
                                                                                                                                value_237 = unit_232313f05355.fn_t2p_rt_core_ts_jsForOfNext_283545____01d2c89fb4(state, value_233, value_236)
                                                                                                                                local_t2p_l505_c54c4e8bce_127 = value_237
                                                                                                                        except _Continue:
                                                                                                                            continue
                                                                                                                        except _Break:
                                                                                                                            break
                                                                                                            except _Thrown as value_130:
                                                                                                                if value_130.type_key == "_exception_1aae260824799b":
                                                                                                                    with _roots.heap.scope_context:
                                                                                                                        local_t2p_l513_e75f8ec5d5_237 = _roots.bind(_Cell(value_130.value))
                                                                                                                        with _roots.heap.statement_context:
                                                                                                                            value_239 = None
                                                                                                                            try:
                                                                                                                                try:
                                                                                                                                    with _roots.heap.statement_context:
                                                                                                                                        value_241 = local_t2p_l504_6040cb87d3_122
                                                                                                                                        value_242 = _Cell(value_241)
                                                                                                                                        _stmt_stack[-1].append(value_242)
                                                                                                                                        value_243 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfClose_282693____dff4cba5e0(state, value_242)
                                                                                                                                except _Thrown as value_240:
                                                                                                                                    if value_240.type_key == "_exception_1aae260824799b":
                                                                                                                                        with _roots.heap.scope_context:
                                                                                                                                            local_t2p_l514_a1b60fd3d9_243 = _roots.bind(_Cell(value_240.value))
                                                                                                                                    else:
                                                                                                                                        raise
                                                                                                                            except BaseException as value_240:
                                                                                                                                value_239 = value_240
                                                                                                                            if not isinstance(value_239, (_Exit, _Abort)):
                                                                                                                                try:
                                                                                                                                    with _Unwinding(state, value_239):
                                                                                                                                        pass
                                                                                                                                except BaseException as value_240:
                                                                                                                                    value_239 = value_240
                                                                                                                            if value_239 is not None:
                                                                                                                                raise value_239
                                                                                                                        with _roots.heap.statement_context:
                                                                                                                            value_245 = local_t2p_l513_e75f8ec5d5_237.get()
                                                                                                                            _stmt_stack[-1].append(value_245)
                                                                                                                            raise _Thrown("_exception_1aae260824799b", value_245, True)
                                                                                                                else:
                                                                                                                    raise
                                                                                                        except BaseException as value_130:
                                                                                                            value_129 = value_130
                                                                                                        if not isinstance(value_129, (_Exit, _Abort)):
                                                                                                            try:
                                                                                                                with _Unwinding(state, value_129):
                                                                                                                    with _roots.heap.statement_context:
                                                                                                                        value_246 = local_t2p_l504_6040cb87d3_122
                                                                                                                        value_247 = _Cell(value_246)
                                                                                                                        _stmt_stack[-1].append(value_247)
                                                                                                                        value_248 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfClose_282693____dff4cba5e0(state, value_247)
                                                                                                            except BaseException as value_130:
                                                                                                                value_129 = value_130
                                                                                                        if value_129 is not None:
                                                                                                            raise value_129
                                                                                            value_119()
                                                                                        with _roots.heap.statement_context:
                                                                                            value_249 = local_t2p_l503_ed16e6bea3_111.get()
                                                                                            _stmt_stack[-1].append(value_249)
                                                                                            value_250 = _Cell(value_249)
                                                                                            _stmt_stack[-1].append(value_250)
                                                                                            value_251 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_250)
                                                                                            _stmt_stack[-1].append(value_251)
                                                                                            value_252 = _Cell(value_251)
                                                                                            _stmt_stack[-1].append(value_252)
                                                                                            value_253 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsTruthy_133211____8c97211726(state, value_252)
                                                                                            value_254 = not (value_253)
                                                                                            value_255 = value_254
                                                                                            value_256 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_255,))
                                                                                            _stmt_stack[-1].append(value_256)
                                                                                            value_257 = _Cell(value_256)
                                                                                            _stmt_stack[-1].append(value_257)
                                                                                            value_258 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsTruthy_133211____8c97211726(state, value_257)
                                                                                            if value_258:
                                                                                                def value_259():
                                                                                                    nonlocal local_t2p_l498_469f77a78e_72, local_t2p_l501_1fb8749e80_96
                                                                                                    with _roots.heap.statement_context:
                                                                                                        raise _Continue()
                                                                                                value_259()
                                                                                            else:
                                                                                                pass
                                                                                        with _roots.heap.statement_context:
                                                                                            def value_260():
                                                                                                nonlocal local_t2p_l498_469f77a78e_72, local_t2p_l501_1fb8749e80_96
                                                                                                with _roots.heap.scope_context:
                                                                                                    try:
                                                                                                        value_261 = local_t2p_l502_99e128b1e4_107.get()
                                                                                                        local_t2p_l515_5a7553e71f_261 = value_261
                                                                                                        _roots.scopes[-1].append(local_t2p_l515_5a7553e71f_261)
                                                                                                    finally:
                                                                                                        if _stmt_heap.tables:
                                                                                                            _stmt_heap.work += 1
                                                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                                _stmt_heap.collect()
                                                                                                    with _roots.heap.statement_context:
                                                                                                        value_263 = local_t2p_l515_5a7553e71f_261
                                                                                                        value_264 = _Cell(value_263)
                                                                                                        _stmt_stack[-1].append(value_264)
                                                                                                        value_265 = "_refresh"
                                                                                                        value_266 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_265,))
                                                                                                        _stmt_stack[-1].append(value_266)
                                                                                                        value_267 = _Cell(value_266)
                                                                                                        _stmt_stack[-1].append(value_267)
                                                                                                        value_268 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1255_251b4da8fa(state, value_264, value_267)
                                                                                                        _stmt_stack[-1].append(value_268)
                                                                                                        local_t2p_l516_ae30b01bc5_268 = value_268
                                                                                                        _roots.scopes[-1].append(local_t2p_l516_ae30b01bc5_268)
                                                                                                    with _roots.heap.statement_context:
                                                                                                        value_270 = local_t2p_l515_5a7553e71f_261
                                                                                                        value_271 = _Cell(value_270)
                                                                                                        _stmt_stack[-1].append(value_271)
                                                                                                        value_272 = local_t2p_l516_ae30b01bc5_268
                                                                                                        value_273 = _Cell(value_272)
                                                                                                        _stmt_stack[-1].append(value_273)
                                                                                                        value_274 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGetProperty_39112____96a7e7e75f(state, value_271, value_273)
                                                                                                        _stmt_stack[-1].append(value_274)
                                                                                                        local_t2p_l517_0d317d136f_274 = value_274
                                                                                                        _roots.scopes[-1].append(local_t2p_l517_0d317d136f_274)
                                                                                                    value_276 = local_t2p_l517_0d317d136f_274
                                                                                                    value_277 = _Cell(value_276)
                                                                                                    _stmt_stack[-1].append(value_277)
                                                                                                    value_278 = local_t2p_l515_5a7553e71f_261
                                                                                                    value_279 = _Cell(value_278)
                                                                                                    _stmt_stack[-1].append(value_279)
                                                                                                    value_280 = local_t2p_l516_ae30b01bc5_268
                                                                                                    value_281 = _Cell(value_280)
                                                                                                    _stmt_stack[-1].append(value_281)
                                                                                                    with _roots.heap.scope_context:
                                                                                                        try:
                                                                                                            value_282 = _Vector([], 0)
                                                                                                            local_t2p_l518_0660c091ee_282 = _roots.bind(_Cell(value_282))
                                                                                                        finally:
                                                                                                            if _stmt_heap.tables:
                                                                                                                _stmt_heap.work += 1
                                                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                                    _stmt_heap.collect()
                                                                                                        value_284 = _roots.keep(local_t2p_l518_0660c091ee_282)
                                                                                                        value_285 = value_284
                                                                                                    value_286 = _Cell(value_285)
                                                                                                    _stmt_stack[-1].append(value_286)
                                                                                                    value_287 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsCallPropertyMember_1295_1cec54a4ab(state, value_277, value_279, value_281, value_286)
                                                                                                    _stmt_stack[-1].append(value_287)
                                                                                                    value_288 = value_287
                                                                                                return value_288
                                                                                            value_289 = _roots.keep(value_260())
                                                                                except _Continue:
                                                                                    pass
                                                                                except _Break:
                                                                                    break
                                                                                try:
                                                                                    with _roots.heap.statement_context:
                                                                                        value_290 = local_t2p_l500_93817ce5d7_91.get()
                                                                                        _stmt_stack[-1].append(value_290)
                                                                                        value_291 = _Cell(value_290)
                                                                                        _stmt_stack[-1].append(value_291)
                                                                                        value_292 = local_t2p_l501_1fb8749e80_96
                                                                                        value_293 = value_292 + 1.0
                                                                                        value_294 = _Cell(value_293)
                                                                                        _stmt_stack[-1].append(value_294)
                                                                                        value_295 = unit_232313f05355.fn_t2p_rt_core_ts_jsForOfNext_283545____01d2c89fb4(state, value_291, value_294)
                                                                                        local_t2p_l501_1fb8749e80_96 = value_295
                                                                                except _Continue:
                                                                                    continue
                                                                                except _Break:
                                                                                    break
                                                                    except _Thrown as value_99:
                                                                        if value_99.type_key == "_exception_1aae260824799b":
                                                                            with _roots.heap.scope_context:
                                                                                local_t2p_l519_8cffd8b1b1_295 = _roots.bind(_Cell(value_99.value))
                                                                                with _roots.heap.statement_context:
                                                                                    value_297 = None
                                                                                    try:
                                                                                        try:
                                                                                            def value_299():
                                                                                                nonlocal local_t2p_l498_469f77a78e_72, local_t2p_l501_1fb8749e80_96
                                                                                                with _roots.heap.statement_context:
                                                                                                    value_300 = local_t2p_l500_93817ce5d7_91.get()
                                                                                                    _stmt_stack[-1].append(value_300)
                                                                                                    value_301 = _Cell(value_300)
                                                                                                    _stmt_stack[-1].append(value_301)
                                                                                                    value_302 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfClose_282693____dff4cba5e0(state, value_301)
                                                                                            value_299()
                                                                                        except _Thrown as value_298:
                                                                                            if value_298.type_key == "_exception_1aae260824799b":
                                                                                                with _roots.heap.scope_context:
                                                                                                    local_t2p_l520_24a0ed1c81_302 = _roots.bind(_Cell(value_298.value))
                                                                                            else:
                                                                                                raise
                                                                                    except BaseException as value_298:
                                                                                        value_297 = value_298
                                                                                    if not isinstance(value_297, (_Exit, _Abort)):
                                                                                        try:
                                                                                            with _Unwinding(state, value_297):
                                                                                                pass
                                                                                        except BaseException as value_298:
                                                                                            value_297 = value_298
                                                                                    if value_297 is not None:
                                                                                        raise value_297
                                                                                with _roots.heap.statement_context:
                                                                                    value_304 = local_t2p_l519_8cffd8b1b1_295.get()
                                                                                    _stmt_stack[-1].append(value_304)
                                                                                    raise _Thrown("_exception_1aae260824799b", value_304, True)
                                                                        else:
                                                                            raise
                                                                except BaseException as value_99:
                                                                    value_98 = value_99
                                                                if not isinstance(value_98, (_Exit, _Abort)):
                                                                    try:
                                                                        with _Unwinding(state, value_98):
                                                                            with _roots.heap.statement_context:
                                                                                value_305 = local_t2p_l500_93817ce5d7_91.get()
                                                                                _stmt_stack[-1].append(value_305)
                                                                                value_306 = _Cell(value_305)
                                                                                _stmt_stack[-1].append(value_306)
                                                                                value_307 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfClose_282693____dff4cba5e0(state, value_306)
                                                                    except BaseException as value_99:
                                                                        value_98 = value_99
                                                                if value_98 is not None:
                                                                    raise value_98
                                            value_79()
                                        except _Continue:
                                            pass
                                        except _Break:
                                            break
                                        try:
                                            def value_308():
                                                nonlocal local_t2p_l498_469f77a78e_72
                                                _stmt_stack.append([])
                                                try:
                                                    value_309 = local_t2p_l497_ae6655a79d_67.get()
                                                    _stmt_stack[-1].append(value_309)
                                                    value_310 = _Cell(value_309)
                                                    _stmt_stack[-1].append(value_310)
                                                    value_311 = local_t2p_l498_469f77a78e_72
                                                    value_312 = value_311 + 1.0
                                                    value_313 = _Cell(value_312)
                                                    _stmt_stack[-1].append(value_313)
                                                    value_314 = unit_232313f05355.fn_t2p_rt_core_ts_jsForOfNext_283545____01d2c89fb4(state, value_310, value_313)
                                                    local_t2p_l498_469f77a78e_72 = value_314
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_308()
                                        except _Continue:
                                            continue
                                        except _Break:
                                            break
                            except _Thrown as value_75:
                                if value_75.type_key == "_exception_1aae260824799b":
                                    with _roots.heap.scope_context:
                                        local_t2p_l521_fb7dbd9e24_314 = _roots.bind(_Cell(value_75.value))
                                        with _roots.heap.statement_context:
                                            value_316 = None
                                            try:
                                                try:
                                                    def value_318():
                                                        nonlocal local_t2p_l498_469f77a78e_72
                                                        with _roots.heap.statement_context:
                                                            value_319 = local_t2p_l497_ae6655a79d_67.get()
                                                            _stmt_stack[-1].append(value_319)
                                                            value_320 = _Cell(value_319)
                                                            _stmt_stack[-1].append(value_320)
                                                            value_321 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfClose_282693____dff4cba5e0(state, value_320)
                                                    value_318()
                                                except _Thrown as value_317:
                                                    if value_317.type_key == "_exception_1aae260824799b":
                                                        with _roots.heap.scope_context:
                                                            local_t2p_l522_60f1e343f3_321 = _roots.bind(_Cell(value_317.value))
                                                    else:
                                                        raise
                                            except BaseException as value_317:
                                                value_316 = value_317
                                            if not isinstance(value_316, (_Exit, _Abort)):
                                                try:
                                                    with _Unwinding(state, value_316):
                                                        pass
                                                except BaseException as value_317:
                                                    value_316 = value_317
                                            if value_316 is not None:
                                                raise value_316
                                        _stmt_stack.append([])
                                        try:
                                            value_323 = local_t2p_l521_fb7dbd9e24_314.get()
                                            _stmt_stack[-1].append(value_323)
                                            raise _Thrown("_exception_1aae260824799b", value_323, True)
                                        except (_Return, _Thrown) as _stmt_error:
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
                        except BaseException as value_75:
                            value_74 = value_75
                        if not isinstance(value_74, (_Exit, _Abort)):
                            try:
                                with _Unwinding(state, value_74):
                                    _stmt_stack.append([])
                                    try:
                                        value_324 = local_t2p_l497_ae6655a79d_67.get()
                                        _stmt_stack[-1].append(value_324)
                                        value_325 = _Cell(value_324)
                                        _stmt_stack[-1].append(value_325)
                                        value_326 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfClose_282693____dff4cba5e0(state, value_325)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                            except BaseException as value_75:
                                value_74 = value_75
                        if value_74 is not None:
                            raise value_74
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_327 = local_t2p_l489_42336b02b8_2.get()
                        _stmt_stack[-1].append(value_327)
                        value_328 = _Cell(value_327)
                        _stmt_stack[-1].append(value_328)
                        value_329 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsForOfStart_280231____32caae7672(state, value_328)
                        _stmt_stack[-1].append(value_329)
                        local_t2p_l523_dc52ff6926_329 = _roots.bind(_Cell(value_329))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_331 = local_t2p_l523_dc52ff6926_329.get()
                        _stmt_stack[-1].append(value_331)
                        value_332 = _Cell(value_331)
                        _stmt_stack[-1].append(value_332)
                        value_333 = _Cell(0.0)
                        _stmt_stack[-1].append(value_333)
                        value_334 = unit_232313f05355.fn_t2p_rt_core_ts_jsForOfNext_283545____01d2c89fb4(state, value_332, value_333)
                        local_t2p_l524_fe15ee999e_334 = value_334
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_336 = None
                        try:
                            try:
                                with _roots.heap.statement_context:
                                    while True:
                                        try:
                                            value_338 = local_t2p_l524_fe15ee999e_334
                                            value_339 = value_338 >= 0.0
                                            value_340 = value_339
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        if not value_340:
                                            break
                                        try:
                                            def value_341():
                                                nonlocal local_t2p_l524_fe15ee999e_334
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_342 = local_t2p_l523_dc52ff6926_329.get()
                                                        _stmt_stack[-1].append(value_342)
                                                        value_343 = _Cell(value_342)
                                                        _stmt_stack[-1].append(value_343)
                                                        value_344 = local_t2p_l524_fe15ee999e_334
                                                        value_345 = _Cell(value_344)
                                                        _stmt_stack[-1].append(value_345)
                                                        value_346 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfAt_285072____8b648fea1d(state, value_343, value_345)
                                                        _stmt_stack[-1].append(value_346)
                                                        value_347 = _Cell(value_346)
                                                        _stmt_stack[-1].append(value_347)
                                                        value_348 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsToStringChecked_132817__af5e2a46aa(state, value_347)
                                                        local_t2p_l525_a3d70e171d_348 = value_348
                                                    with _roots.heap.statement_context:
                                                        value_350 = _Cell("self")
                                                        _stmt_stack[-1].append(value_350)
                                                        value_351 = _Cell(False)
                                                        _stmt_stack[-1].append(value_351)
                                                        value_352 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_350, value_351)
                                                        _stmt_stack[-1].append(value_352)
                                                        local_t2p_l526_573d1a5220_352 = value_352
                                                        _roots.scopes[-1].append(local_t2p_l526_573d1a5220_352)
                                                    with _roots.heap.statement_context:
                                                        value_354 = local_t2p_l526_573d1a5220_352
                                                        value_355 = _Cell(value_354)
                                                        _stmt_stack[-1].append(value_355)
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_356 = _Cell("Object")
                                                                _stmt_stack[-1].append(value_356)
                                                                value_357 = _Cell(True)
                                                                _stmt_stack[-1].append(value_357)
                                                                value_358 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_356, value_357)
                                                                _stmt_stack[-1].append(value_358)
                                                                local_t2p_l527_e0c5459c24_358 = value_358
                                                                _roots.scopes[-1].append(local_t2p_l527_e0c5459c24_358)
                                                            with _roots.heap.statement_context:
                                                                value_360 = local_t2p_l527_e0c5459c24_358
                                                                value_361 = _Cell(value_360)
                                                                _stmt_stack[-1].append(value_361)
                                                                value_362 = "create"
                                                                value_363 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_362,))
                                                                _stmt_stack[-1].append(value_363)
                                                                value_364 = _Cell(value_363)
                                                                _stmt_stack[-1].append(value_364)
                                                                value_365 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1255_251b4da8fa(state, value_361, value_364)
                                                                _stmt_stack[-1].append(value_365)
                                                                local_t2p_l528_c499f3437c_365 = value_365
                                                                _roots.scopes[-1].append(local_t2p_l528_c499f3437c_365)
                                                            with _roots.heap.statement_context:
                                                                value_367 = local_t2p_l527_e0c5459c24_358
                                                                value_368 = _Cell(value_367)
                                                                _stmt_stack[-1].append(value_368)
                                                                value_369 = local_t2p_l528_c499f3437c_365
                                                                value_370 = _Cell(value_369)
                                                                _stmt_stack[-1].append(value_370)
                                                                value_371 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGetProperty_39112____96a7e7e75f(state, value_368, value_370)
                                                                _stmt_stack[-1].append(value_371)
                                                                local_t2p_l529_e1ecbfe862_371 = value_371
                                                                _roots.scopes[-1].append(local_t2p_l529_e1ecbfe862_371)
                                                            value_373 = local_t2p_l529_e1ecbfe862_371
                                                            value_374 = _Cell(value_373)
                                                            _stmt_stack[-1].append(value_374)
                                                            value_375 = local_t2p_l527_e0c5459c24_358
                                                            value_376 = _Cell(value_375)
                                                            _stmt_stack[-1].append(value_376)
                                                            value_377 = local_t2p_l528_c499f3437c_365
                                                            value_378 = _Cell(value_377)
                                                            _stmt_stack[-1].append(value_378)
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.statement_context:
                                                                    value_379 = local_t2p_l488_78b76163f2_1.get()
                                                                    _stmt_stack[-1].append(value_379)
                                                                    value_380 = _Cell(value_379)
                                                                    _stmt_stack[-1].append(value_380)
                                                                    value_381 = _Cell("ctx")
                                                                    _stmt_stack[-1].append(value_381)
                                                                    value_382 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGet_38895____f78c9a5243(state, value_380, value_381)
                                                                    _stmt_stack[-1].append(value_382)
                                                                    value_383 = _Cell(value_382)
                                                                    _stmt_stack[-1].append(value_383)
                                                                    value_384 = _roots.keep(_Vector([value_383], 1))
                                                                    local_t2p_l530_ba9203539e_384 = _roots.bind(_Cell(value_384))
                                                                value_386 = _roots.keep(local_t2p_l530_ba9203539e_384)
                                                                value_387 = value_386
                                                            value_388 = _Cell(value_387)
                                                            _stmt_stack[-1].append(value_388)
                                                            value_389 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsCallPropertyMember_1295_1cec54a4ab(state, value_374, value_376, value_378, value_388)
                                                            _stmt_stack[-1].append(value_389)
                                                            value_390 = value_389
                                                        value_391 = _Cell(value_390)
                                                        _stmt_stack[-1].append(value_391)
                                                        value_392 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_355, value_391)
                                                    with _roots.heap.statement_context:
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_393 = local_t2p_l526_573d1a5220_352
                                                                value_394 = _Cell(value_393)
                                                                _stmt_stack[-1].append(value_394)
                                                                value_395 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_394)
                                                                _stmt_stack[-1].append(value_395)
                                                                local_t2p_l531_fc838e851f_395 = value_395
                                                                _roots.scopes[-1].append(local_t2p_l531_fc838e851f_395)
                                                            with _roots.heap.statement_context:
                                                                value_397 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f.get()
                                                                _stmt_stack[-1].append(value_397)
                                                                value_398 = _Cell(value_397)
                                                                _stmt_stack[-1].append(value_398)
                                                                value_399 = _Cell("symbols")
                                                                _stmt_stack[-1].append(value_399)
                                                                value_400 = _Cell("symbols")
                                                                _stmt_stack[-1].append(value_400)
                                                                value_401 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_398, value_399, value_400)
                                                                _stmt_stack[-1].append(value_401)
                                                                value_402 = _Cell(value_401)
                                                                _stmt_stack[-1].append(value_402)
                                                                value_403 = _Cell("filter")
                                                                _stmt_stack[-1].append(value_403)
                                                                value_404 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGet_38895____f78c9a5243(state, value_402, value_403)
                                                                _stmt_stack[-1].append(value_404)
                                                                local_t2p_l532_691e756ac2_404 = value_404
                                                                _roots.scopes[-1].append(local_t2p_l532_691e756ac2_404)
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.statement_context:
                                                                    value_406 = _Cell("")
                                                                    _stmt_stack[-1].append(value_406)
                                                                    value_407 = _Cell(1.0)
                                                                    _stmt_stack[-1].append(value_407)
                                                                    value_408 = _Cell("")
                                                                    _stmt_stack[-1].append(value_408)
                                                                    value_409 = _Cell(False)
                                                                    _stmt_stack[-1].append(value_409)
                                                                    value_410 = _Cell(True)
                                                                    _stmt_stack[-1].append(value_410)
                                                                    value_411 = local_t2p_l487_b0a398fc1c_0.get()
                                                                    _stmt_stack[-1].append(value_411)
                                                                    value_412 = _Cell(value_411)
                                                                    _stmt_stack[-1].append(value_412)
                                                                    value_413 = local_t2p_l492_e3178678e3_30.get()
                                                                    _stmt_stack[-1].append(value_413)
                                                                    value_414 = _Cell(value_413)
                                                                    _stmt_stack[-1].append(value_414)
                                                                    value_415 = local_t2p_l525_a3d70e171d_348
                                                                    value_416 = _Cell(value_415)
                                                                    _stmt_stack[-1].append(value_416)
                                                                    def value_417(capture0, capture1, capture2):
                                                                        def invoke(argument3, argument4, argument5, argument6):
                                                                            return unit_0318d9b8e7b9.fn_vendor_cordis_src_reflect_ts_t2p_call_15_03bc914741(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4), _Cell(argument5), _Cell(argument6))
                                                                        def clone():
                                                                            value_418 = capture0.get()
                                                                            value_419 = _Cell(value_418)
                                                                            value_420 = capture1.get()
                                                                            value_421 = _storage._copy_1aae260824799b(value_420, True)
                                                                            value_422 = _Cell(value_421)
                                                                            value_423 = capture2.get()
                                                                            value_424 = _Cell(value_423)
                                                                            return value_417(value_419, value_422, value_424)
                                                                        return _Function(unit_0318d9b8e7b9.fn_vendor_cordis_src_reflect_ts_t2p_call_15_03bc914741, invoke, clone, state._function_code(unit_0318d9b8e7b9.fn_vendor_cordis_src_reflect_ts_t2p_call_15_03bc914741), (state, capture0, capture1, capture2,))
                                                                    value_425 = _roots.keep(value_417(value_412, value_414, value_416))
                                                                    value_426 = _Cell(value_425)
                                                                    _stmt_stack[-1].append(value_426)
                                                                    value_427 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsSourceCallable_69130____6efd203900(state, value_406, value_407, value_408, value_409, value_410, value_426)
                                                                    _stmt_stack[-1].append(value_427)
                                                                    local_t2p_l533_ecda6dd5e5_427 = value_427
                                                                    _roots.scopes[-1].append(local_t2p_l533_ecda6dd5e5_427)
                                                                with _roots.heap.statement_context:
                                                                    value_429 = local_t2p_l531_fc838e851f_395
                                                                    value_430 = _Cell(value_429)
                                                                    _stmt_stack[-1].append(value_430)
                                                                    value_431 = local_t2p_l532_691e756ac2_404
                                                                    value_432 = _Cell(value_431)
                                                                    _stmt_stack[-1].append(value_432)
                                                                    value_433 = local_t2p_l533_ecda6dd5e5_427
                                                                    value_434 = _Cell(value_433)
                                                                    _stmt_stack[-1].append(value_434)
                                                                    value_435 = _Cell(True)
                                                                    _stmt_stack[-1].append(value_435)
                                                                    value_436 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_347195____79528ce6e8(state, value_430, value_432, value_434, value_435)
                                                                value_437 = local_t2p_l533_ecda6dd5e5_427
                                                                value_438 = value_437
                                                            value_439 = _roots.keep(value_438)
                                                    with _roots.heap.statement_context:
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_440 = local_t2p_l488_78b76163f2_1.get()
                                                                _stmt_stack[-1].append(value_440)
                                                                value_441 = _Cell(value_440)
                                                                _stmt_stack[-1].append(value_441)
                                                                value_442 = _Cell("ctx")
                                                                _stmt_stack[-1].append(value_442)
                                                                value_443 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGet_38895____f78c9a5243(state, value_441, value_442)
                                                                _stmt_stack[-1].append(value_443)
                                                                value_444 = _Cell(value_443)
                                                                _stmt_stack[-1].append(value_444)
                                                                value_445 = _Cell("events")
                                                                _stmt_stack[-1].append(value_445)
                                                                value_446 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGet_38895____f78c9a5243(state, value_444, value_445)
                                                                _stmt_stack[-1].append(value_446)
                                                                local_t2p_l534_4bfc2a95c8_446 = value_446
                                                                _roots.scopes[-1].append(local_t2p_l534_4bfc2a95c8_446)
                                                            with _roots.heap.statement_context:
                                                                value_448 = local_t2p_l534_4bfc2a95c8_446
                                                                value_449 = _Cell(value_448)
                                                                _stmt_stack[-1].append(value_449)
                                                                value_450 = "emit"
                                                                value_451 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_450,))
                                                                _stmt_stack[-1].append(value_451)
                                                                value_452 = _Cell(value_451)
                                                                _stmt_stack[-1].append(value_452)
                                                                value_453 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1255_251b4da8fa(state, value_449, value_452)
                                                                _stmt_stack[-1].append(value_453)
                                                                local_t2p_l535_ce7ac7303c_453 = value_453
                                                                _roots.scopes[-1].append(local_t2p_l535_ce7ac7303c_453)
                                                            with _roots.heap.statement_context:
                                                                value_455 = local_t2p_l534_4bfc2a95c8_446
                                                                value_456 = _Cell(value_455)
                                                                _stmt_stack[-1].append(value_456)
                                                                value_457 = local_t2p_l535_ce7ac7303c_453
                                                                value_458 = _Cell(value_457)
                                                                _stmt_stack[-1].append(value_458)
                                                                value_459 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGetProperty_39112____96a7e7e75f(state, value_456, value_458)
                                                                _stmt_stack[-1].append(value_459)
                                                                local_t2p_l536_9efe786c56_459 = value_459
                                                                _roots.scopes[-1].append(local_t2p_l536_9efe786c56_459)
                                                            value_461 = local_t2p_l536_9efe786c56_459
                                                            value_462 = _Cell(value_461)
                                                            _stmt_stack[-1].append(value_462)
                                                            value_463 = local_t2p_l534_4bfc2a95c8_446
                                                            value_464 = _Cell(value_463)
                                                            _stmt_stack[-1].append(value_464)
                                                            value_465 = local_t2p_l535_ce7ac7303c_453
                                                            value_466 = _Cell(value_465)
                                                            _stmt_stack[-1].append(value_466)
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.statement_context:
                                                                    value_467 = local_t2p_l526_573d1a5220_352
                                                                    value_468 = _Cell(value_467)
                                                                    _stmt_stack[-1].append(value_468)
                                                                    value_469 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_468)
                                                                    _stmt_stack[-1].append(value_469)
                                                                    value_470 = _Cell(value_469)
                                                                    _stmt_stack[-1].append(value_470)
                                                                    value_471 = "internal/service"
                                                                    value_472 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_471,))
                                                                    _stmt_stack[-1].append(value_472)
                                                                    value_473 = _Cell(value_472)
                                                                    _stmt_stack[-1].append(value_473)
                                                                    value_474 = local_t2p_l525_a3d70e171d_348
                                                                    value_475 = value_474
                                                                    value_476 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_475,))
                                                                    _stmt_stack[-1].append(value_476)
                                                                    value_477 = _Cell(value_476)
                                                                    _stmt_stack[-1].append(value_477)
                                                                    with _roots.heap.scope_context:
                                                                        with _roots.heap.statement_context:
                                                                            with _roots.heap.scope_context:
                                                                                try:
                                                                                    value_478 = local_t2p_l488_78b76163f2_1.get()
                                                                                    local_t2p_l537_b6bbef3564_478 = value_478
                                                                                    _roots.scopes[-1].append(local_t2p_l537_b6bbef3564_478)
                                                                                finally:
                                                                                    if _stmt_heap.tables:
                                                                                        _stmt_heap.work += 1
                                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                            _stmt_heap.collect()
                                                                                with _roots.heap.statement_context:
                                                                                    value_480 = local_t2p_l537_b6bbef3564_478
                                                                                    value_481 = _Cell(value_480)
                                                                                    _stmt_stack[-1].append(value_481)
                                                                                    value_482 = "_getImpl"
                                                                                    value_483 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_482,))
                                                                                    _stmt_stack[-1].append(value_483)
                                                                                    value_484 = _Cell(value_483)
                                                                                    _stmt_stack[-1].append(value_484)
                                                                                    value_485 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1255_251b4da8fa(state, value_481, value_484)
                                                                                    _stmt_stack[-1].append(value_485)
                                                                                    local_t2p_l538_5b7157ca52_485 = value_485
                                                                                    _roots.scopes[-1].append(local_t2p_l538_5b7157ca52_485)
                                                                                with _roots.heap.statement_context:
                                                                                    value_487 = local_t2p_l537_b6bbef3564_478
                                                                                    value_488 = _Cell(value_487)
                                                                                    _stmt_stack[-1].append(value_488)
                                                                                    value_489 = local_t2p_l538_5b7157ca52_485
                                                                                    value_490 = _Cell(value_489)
                                                                                    _stmt_stack[-1].append(value_490)
                                                                                    value_491 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGetProperty_39112____96a7e7e75f(state, value_488, value_490)
                                                                                    _stmt_stack[-1].append(value_491)
                                                                                    local_t2p_l539_8d81df9e6d_491 = value_491
                                                                                    _roots.scopes[-1].append(local_t2p_l539_8d81df9e6d_491)
                                                                                value_493 = local_t2p_l539_8d81df9e6d_491
                                                                                value_494 = _Cell(value_493)
                                                                                _stmt_stack[-1].append(value_494)
                                                                                value_495 = local_t2p_l537_b6bbef3564_478
                                                                                value_496 = _Cell(value_495)
                                                                                _stmt_stack[-1].append(value_496)
                                                                                value_497 = local_t2p_l538_5b7157ca52_485
                                                                                value_498 = _Cell(value_497)
                                                                                _stmt_stack[-1].append(value_498)
                                                                                with _roots.heap.scope_context:
                                                                                    try:
                                                                                        value_499 = local_t2p_l525_a3d70e171d_348
                                                                                        value_500 = value_499
                                                                                        value_501 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_500,))
                                                                                        value_502 = _Cell(value_501)
                                                                                        value_503 = False
                                                                                        value_504 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_503,))
                                                                                        value_505 = _Cell(value_504)
                                                                                        value_506 = _Vector([value_502, value_505], 2)
                                                                                        local_t2p_l540_bee0969299_506 = _roots.bind(_Cell(value_506))
                                                                                    finally:
                                                                                        if _stmt_heap.tables:
                                                                                            _stmt_heap.work += 1
                                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                _stmt_heap.collect()
                                                                                    value_508 = _roots.keep(local_t2p_l540_bee0969299_506)
                                                                                    value_509 = value_508
                                                                                value_510 = _Cell(value_509)
                                                                                _stmt_stack[-1].append(value_510)
                                                                                value_511 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsCallPropertyMember_1295_1cec54a4ab(state, value_494, value_496, value_498, value_510)
                                                                                _stmt_stack[-1].append(value_511)
                                                                                value_512 = value_511
                                                                            local_t2p_l541_21c83f85b0_512 = value_512
                                                                            _roots.scopes[-1].append(local_t2p_l541_21c83f85b0_512)
                                                                        value_514 = local_t2p_l541_21c83f85b0_512
                                                                        value_515 = value_514.tag
                                                                        value_516 = value_515 == 0
                                                                        value_517 = value_516
                                                                        if not value_516:
                                                                            value_518 = local_t2p_l541_21c83f85b0_512
                                                                            value_519 = value_518.tag
                                                                            value_520 = value_519 == 1
                                                                            value_517 = value_520
                                                                        if value_517:
                                                                            value_522 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                                                                            _stmt_stack[-1].append(value_522)
                                                                            value_521 = value_522
                                                                        else:
                                                                            value_523 = local_t2p_l541_21c83f85b0_512
                                                                            value_524 = _Cell(value_523)
                                                                            _stmt_stack[-1].append(value_524)
                                                                            value_525 = _Cell("value")
                                                                            _stmt_stack[-1].append(value_525)
                                                                            value_526 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGet_38895____f78c9a5243(state, value_524, value_525)
                                                                            _stmt_stack[-1].append(value_526)
                                                                            value_521 = value_526
                                                                        value_527 = _roots.keep(value_521)
                                                                    value_528 = _Cell(value_527)
                                                                    _stmt_stack[-1].append(value_528)
                                                                    value_529 = _roots.keep(_Vector([value_470, value_473, value_477, value_528], 4))
                                                                    local_t2p_l542_38d677de85_529 = _roots.bind(_Cell(value_529))
                                                                value_531 = _roots.keep(local_t2p_l542_38d677de85_529)
                                                                value_532 = value_531
                                                            value_533 = _Cell(value_532)
                                                            _stmt_stack[-1].append(value_533)
                                                            value_534 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsCallPropertyMember_1295_1cec54a4ab(state, value_462, value_464, value_466, value_533)
                                                            _stmt_stack[-1].append(value_534)
                                                            value_535 = value_534
                                            value_341()
                                        except _Continue:
                                            pass
                                        except _Break:
                                            break
                                        try:
                                            def value_536():
                                                nonlocal local_t2p_l524_fe15ee999e_334
                                                _stmt_stack.append([])
                                                try:
                                                    value_537 = local_t2p_l523_dc52ff6926_329.get()
                                                    _stmt_stack[-1].append(value_537)
                                                    value_538 = _Cell(value_537)
                                                    _stmt_stack[-1].append(value_538)
                                                    value_539 = local_t2p_l524_fe15ee999e_334
                                                    value_540 = value_539 + 1.0
                                                    value_541 = _Cell(value_540)
                                                    _stmt_stack[-1].append(value_541)
                                                    value_542 = unit_232313f05355.fn_t2p_rt_core_ts_jsForOfNext_283545____01d2c89fb4(state, value_538, value_541)
                                                    local_t2p_l524_fe15ee999e_334 = value_542
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_536()
                                        except _Continue:
                                            continue
                                        except _Break:
                                            break
                            except _Thrown as value_337:
                                if value_337.type_key == "_exception_1aae260824799b":
                                    with _roots.heap.scope_context:
                                        local_t2p_l543_2f6cc98940_542 = _roots.bind(_Cell(value_337.value))
                                        with _roots.heap.statement_context:
                                            value_544 = None
                                            try:
                                                try:
                                                    def value_546():
                                                        nonlocal local_t2p_l524_fe15ee999e_334
                                                        with _roots.heap.statement_context:
                                                            value_547 = local_t2p_l523_dc52ff6926_329.get()
                                                            _stmt_stack[-1].append(value_547)
                                                            value_548 = _Cell(value_547)
                                                            _stmt_stack[-1].append(value_548)
                                                            value_549 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfClose_282693____dff4cba5e0(state, value_548)
                                                    value_546()
                                                except _Thrown as value_545:
                                                    if value_545.type_key == "_exception_1aae260824799b":
                                                        with _roots.heap.scope_context:
                                                            local_t2p_l544_4bfd037262_549 = _roots.bind(_Cell(value_545.value))
                                                    else:
                                                        raise
                                            except BaseException as value_545:
                                                value_544 = value_545
                                            if not isinstance(value_544, (_Exit, _Abort)):
                                                try:
                                                    with _Unwinding(state, value_544):
                                                        pass
                                                except BaseException as value_545:
                                                    value_544 = value_545
                                            if value_544 is not None:
                                                raise value_544
                                        _stmt_stack.append([])
                                        try:
                                            value_551 = local_t2p_l543_2f6cc98940_542.get()
                                            _stmt_stack[-1].append(value_551)
                                            raise _Thrown("_exception_1aae260824799b", value_551, True)
                                        except (_Return, _Thrown) as _stmt_error:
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
                        except BaseException as value_337:
                            value_336 = value_337
                        if not isinstance(value_336, (_Exit, _Abort)):
                            try:
                                with _Unwinding(state, value_336):
                                    _stmt_stack.append([])
                                    try:
                                        value_552 = local_t2p_l523_dc52ff6926_329.get()
                                        _stmt_stack[-1].append(value_552)
                                        value_553 = _Cell(value_552)
                                        _stmt_stack[-1].append(value_553)
                                        value_554 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfClose_282693____dff4cba5e0(state, value_553)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                            except BaseException as value_337:
                                value_336 = value_337
                        if value_336 is not None:
                            raise value_336
            _stmt_stack.append([])
            try:
                value_555 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _stmt_stack[-1].append(value_555)
                raise _Return(value_555)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cordis_src_reflect_ts_t2p_generat_1baf4739f9 = False
def fn_vendor_cordis_src_reflect_ts_t2p_generat_1baf4739f9(state, local_t2p_l727_e2574c6b2b_0, local_t2p_l728_caa1846780_1, local_t2p_l729_b24802e782_2, local_t2p_l730_a369769739_3, local_t2p_l731_e461b371ea_4) -> None:
    "Generated function: fn_vendor_cordis_src_reflect_ts_t2p_generat_1baf4739f9"
    global _linked_fn_vendor_cordis_src_reflect_ts_t2p_generat_1baf4739f9, unit_17c2fe8cd71e, unit_a28d0c353178
    if not _linked_fn_vendor_cordis_src_reflect_ts_t2p_generat_1baf4739f9:
        from harness._translated.units.vendor.cordis.src.reflect_63f86ea8d6.functions import part_2 as unit_17c2fe8cd71e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_cordis_src_reflect_ts_t2p_generat_1baf4739f9 = True
    with state._heap.frame(state, (local_t2p_l727_e2574c6b2b_0, local_t2p_l728_caa1846780_1, local_t2p_l729_b24802e782_2, local_t2p_l730_a369769739_3, local_t2p_l731_e461b371ea_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l731_e461b371ea_4.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l731_e461b371ea_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell("entries_16389")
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
                value_14 = local_t2p_l731_e461b371ea_4.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l727_e2574c6b2b_0.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l728_caa1846780_1.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l729_b24802e782_2.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l730_a369769739_3.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                def value_24(capture0, capture1, capture2, capture3):
                    def invoke(argument4):
                        return unit_17c2fe8cd71e.fn_vendor_cordis_src_reflect_ts_t2p_generat_85c652c87c(state, capture0, capture1, capture2, capture3, _Cell(argument4))
                    def clone():
                        value_25 = capture0.get()
                        value_26 = _storage._copy_1aae260824799b(value_25, True)
                        value_27 = _Cell(value_26)
                        value_28 = capture1.get()
                        value_29 = _storage._copy_1aae260824799b(value_28, True)
                        value_30 = _Cell(value_29)
                        value_31 = capture2.get()
                        value_32 = _Cell(value_31)
                        value_33 = capture3.get()
                        value_34 = _Cell(value_33)
                        return value_24(value_27, value_30, value_32, value_34)
                    return _Function(unit_17c2fe8cd71e.fn_vendor_cordis_src_reflect_ts_t2p_generat_85c652c87c, invoke, clone, state._function_code(unit_17c2fe8cd71e.fn_vendor_cordis_src_reflect_ts_t2p_generat_85c652c87c), (state, capture0, capture1, capture2, capture3,))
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

_linked_fn_vendor_cordis_src_reflect_ts_t2p_call_18_a83ddecaff = False
def fn_vendor_cordis_src_reflect_ts_t2p_call_18_a83ddecaff(state, local_t2p_l902_a41dcfb6d4_0, local_t2p_l903_d57d2019b6_1, local_t2p_l904_e7b9d7ae21_2, local_t2p_l905_9650a0a178_3, local_t2p_l906_90092b2cc7_4, local_t2p_l907_a3437a993c_5):
    "Generated function: fn_vendor_cordis_src_reflect_ts_t2p_call_18_a83ddecaff"
    global _linked_fn_vendor_cordis_src_reflect_ts_t2p_call_18_a83ddecaff, unit_c99dae8318a7, unit_f27a6b9cd6f7
    if not _linked_fn_vendor_cordis_src_reflect_ts_t2p_call_18_a83ddecaff:
        from harness._translated.units.vendor.cordis.src.reflect_63f86ea8d6.functions import part_f as unit_c99dae8318a7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_vendor_cordis_src_reflect_ts_t2p_call_18_a83ddecaff = True
    with state._heap.frame(state, (local_t2p_l902_a41dcfb6d4_0, local_t2p_l903_d57d2019b6_1, local_t2p_l904_e7b9d7ae21_2, local_t2p_l905_9650a0a178_3, local_t2p_l906_90092b2cc7_4, local_t2p_l907_a3437a993c_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l902_a41dcfb6d4_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l903_d57d2019b6_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l907_a3437a993c_5.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l904_e7b9d7ae21_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l905_9650a0a178_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l907_a3437a993c_5.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(0.0)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsArg_101704____8d13839372(state, value_18, value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l907_a3437a993c_5.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(1.0)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsArg_101704____8d13839372(state, value_23, value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = local_t2p_l907_a3437a993c_5.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(2.0)
                _stmt_stack[-1].append(value_29)
                value_30 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsArg_101704____8d13839372(state, value_28, value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = unit_c99dae8318a7.fn_vendor_cordis_src_reflect_ts_t2p_fn_1809_a0eac809ec(state, value_8, value_10, value_12, value_14, value_16, value_21, value_26, value_31)
                _stmt_stack[-1].append(value_32)
                _roots.operands[0].append(value_32)
                return value_32
            except (_Return, _Thrown) as _stmt_error:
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
