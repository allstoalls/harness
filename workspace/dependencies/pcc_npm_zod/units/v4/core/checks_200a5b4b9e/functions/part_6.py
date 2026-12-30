# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zod._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zod import _values as _storage
_linked_fn____npm_cache_packages_e149b34141797f1bdf_d73df11a43 = False
def fn____npm_cache_packages_e149b34141797f1bdf_d73df11a43(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_d73df11a43"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_d73df11a43, unit_0fd696333616
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_d73df11a43:
        from pcc_npm_zod.units.v4.core import regexes_101d5256ec as unit_0fd696333616
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_d73df11a43 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_9c2d3e7814.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn____npm_cache_packages_e149b34141797f1bdf_7463801738 = False
def fn____npm_cache_packages_e149b34141797f1bdf_7463801738(state, local_t2p_l241_ea025e53d8_0, local_t2p_l242_b6edf2537f_1, local_t2p_l243_ca8ea9adc4_2, local_t2p_l244_a1c0e986e2_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_7463801738"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_7463801738, unit_c145ccf070f2, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_7463801738:
        from pcc_npm_zod.units.v4.core.checks_200a5b4b9e.functions import part_b as unit_c145ccf070f2
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_7463801738 = True
    with state._heap.frame(state, (local_t2p_l241_ea025e53d8_0, local_t2p_l242_b6edf2537f_1, local_t2p_l243_ca8ea9adc4_2, local_t2p_l244_a1c0e986e2_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l244_a1c0e986e2_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l241_ea025e53d8_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l242_b6edf2537f_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l244_a1c0e986e2_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l244_a1c0e986e2_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_c145ccf070f2.fn____npm_cache_packages_e149b34141797f1bdf_c7fd82d7db(state, value_6, value_8, value_10, value_15, value_20)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_e35963945e = False
def fn____npm_cache_packages_e149b34141797f1bdf_e35963945e(state, local_t2p_l501_1fb8749e80_0, local_t2p_l502_99e128b1e4_1, local_t2p_l503_ed16e6bea3_2, local_t2p_l504_6040cb87d3_3, local_t2p_l505_c54c4e8bce_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_e35963945e"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_e35963945e, unit_4d89f1d7a209, unit_7b3fe7ddb961, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_bb69ec3ff107, unit_cf0af30de88f, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_e35963945e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_npm_zod.units.v4.core.checks_200a5b4b9e.functions import part_e as unit_bb69ec3ff107
        from pcc_npm_zod.units.v4.core import checks_200a5b4b9e as unit_cf0af30de88f
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_e35963945e = True
    with state._heap.frame(state, (local_t2p_l501_1fb8749e80_0, local_t2p_l502_99e128b1e4_1, local_t2p_l503_ed16e6bea3_2, local_t2p_l504_6040cb87d3_3, local_t2p_l505_c54c4e8bce_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = _Cell("_a")
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(True)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_6, value_7)
                _stmt_stack[-1].append(value_8)
                local_t2p_l506_edb8dfdf9f_8 = value_8
                _roots.scopes[-1].append(local_t2p_l506_edb8dfdf9f_8)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_10 = local_t2p_l506_edb8dfdf9f_8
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
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_15 = state.global____npm_cache_packages_e149b34141797f1bdf_60155db9a6.get()
                        _stmt_stack[-1].append(value_15)
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = _Cell("$ZodCheck")
                        _stmt_stack[-1].append(value_17)
                        value_18 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_16, value_17)
                        _stmt_stack[-1].append(value_18)
                        local_t2p_l507_974132fc1e_18 = value_18
                        _roots.scopes[-1].append(local_t2p_l507_974132fc1e_18)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_20 = local_t2p_l507_974132fc1e_18
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = "init"
                        value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_22,))
                        _stmt_stack[-1].append(value_23)
                        value_24 = _Cell(value_23)
                        _stmt_stack[-1].append(value_24)
                        value_25 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_21, value_24)
                        _stmt_stack[-1].append(value_25)
                        local_t2p_l508_c00033ee7a_25 = value_25
                        _roots.scopes[-1].append(local_t2p_l508_c00033ee7a_25)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_27 = local_t2p_l507_974132fc1e_18
                        value_28 = _Cell(value_27)
                        _stmt_stack[-1].append(value_28)
                        value_29 = local_t2p_l508_c00033ee7a_25
                        value_30 = _Cell(value_29)
                        _stmt_stack[-1].append(value_30)
                        value_31 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_28, value_30)
                        _stmt_stack[-1].append(value_31)
                        local_t2p_l509_30ff9f5cf5_31 = value_31
                        _roots.scopes[-1].append(local_t2p_l509_30ff9f5cf5_31)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_33 = local_t2p_l509_30ff9f5cf5_31
                    value_34 = _Cell(value_33)
                    _stmt_stack[-1].append(value_34)
                    value_35 = local_t2p_l507_974132fc1e_18
                    value_36 = _Cell(value_35)
                    _stmt_stack[-1].append(value_36)
                    value_37 = local_t2p_l508_c00033ee7a_25
                    value_38 = _Cell(value_37)
                    _stmt_stack[-1].append(value_38)
                    with _roots.heap.scope_context:
                        try:
                            value_39 = local_t2p_l504_6040cb87d3_3.get()
                            value_40 = _Cell(value_39)
                            value_41 = local_t2p_l505_c54c4e8bce_4.get()
                            value_42 = _Cell(value_41)
                            value_43 = _Vector([value_40, value_42], 2)
                            local_t2p_l510_f728cb540b_43 = _roots.bind(_Cell(value_43))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_45 = _roots.keep(local_t2p_l510_f728cb540b_43)
                        value_46 = value_45
                    value_47 = _Cell(value_46)
                    _stmt_stack[-1].append(value_47)
                    value_48 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_34, value_36, value_38, value_47)
                    _stmt_stack[-1].append(value_48)
                    value_49 = value_48
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        with _roots.heap.scope_context:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_50 = local_t2p_l504_6040cb87d3_3.get()
                                    _stmt_stack[-1].append(value_50)
                                    value_51 = _Cell(value_50)
                                    _stmt_stack[-1].append(value_51)
                                    value_52 = _Cell("_zod")
                                    _stmt_stack[-1].append(value_52)
                                    value_53 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_51, value_52)
                                    _stmt_stack[-1].append(value_53)
                                    value_54 = _Cell(value_53)
                                    _stmt_stack[-1].append(value_54)
                                    value_55 = _Cell("def")
                                    _stmt_stack[-1].append(value_55)
                                    value_56 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_54, value_55)
                                    _stmt_stack[-1].append(value_56)
                                    local_t2p_l511_fda375da5f_56 = value_56
                                    _roots.scopes[-1].append(local_t2p_l511_fda375da5f_56)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_58 = local_t2p_l506_edb8dfdf9f_8
                                    value_59 = _Cell(value_58)
                                    _stmt_stack[-1].append(value_59)
                                    value_60 = local_t2p_l511_fda375da5f_56
                                    value_61 = _Cell(value_60)
                                    _stmt_stack[-1].append(value_61)
                                    value_62 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_59, value_61)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_63 = local_t2p_l511_fda375da5f_56
                                value_64 = value_63
                            value_65 = _roots.keep(value_64)
                        value_66 = _Cell(value_65)
                        _stmt_stack[-1].append(value_66)
                        value_67 = _Cell("when")
                        _stmt_stack[-1].append(value_67)
                        value_68 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_66, value_67)
                        _stmt_stack[-1].append(value_68)
                        local_t2p_l512_06d1e42187_68 = value_68
                        _roots.scopes[-1].append(local_t2p_l512_06d1e42187_68)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_70 = local_t2p_l512_06d1e42187_68
                    value_71 = value_70.tag
                    value_72 = value_71 == 0
                    value_73 = value_72
                    if not value_72:
                        value_74 = local_t2p_l512_06d1e42187_68
                        value_75 = value_74.tag
                        value_76 = value_75 == 1
                        value_73 = value_76
                    if value_73:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_78 = local_t2p_l506_edb8dfdf9f_8
                                value_79 = _Cell(value_78)
                                _stmt_stack[-1].append(value_79)
                                value_80 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_79)
                                _stmt_stack[-1].append(value_80)
                                local_t2p_l513_e75f8ec5d5_80 = value_80
                                _roots.scopes[-1].append(local_t2p_l513_e75f8ec5d5_80)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_82 = "when"
                                value_83 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_82,))
                                local_t2p_l514_a1b60fd3d9_83 = value_83
                                _roots.scopes[-1].append(local_t2p_l514_a1b60fd3d9_83)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_85 = state.global____npm_cache_packages_e149b34141797f1bdf_9cfa64eddc.get()
                                    _stmt_stack[-1].append(value_85)
                                    value_86 = _Cell(value_85)
                                    _stmt_stack[-1].append(value_86)
                                    value_87 = _Cell("_whenHasSize")
                                    _stmt_stack[-1].append(value_87)
                                    value_88 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_86, value_87)
                                    _stmt_stack[-1].append(value_88)
                                    local_t2p_l515_5a7553e71f_88 = value_88
                                    _roots.scopes[-1].append(local_t2p_l515_5a7553e71f_88)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_90 = local_t2p_l513_e75f8ec5d5_80
                                    value_91 = _Cell(value_90)
                                    _stmt_stack[-1].append(value_91)
                                    value_92 = local_t2p_l514_a1b60fd3d9_83
                                    value_93 = _Cell(value_92)
                                    _stmt_stack[-1].append(value_93)
                                    value_94 = local_t2p_l515_5a7553e71f_88
                                    value_95 = _Cell(value_94)
                                    _stmt_stack[-1].append(value_95)
                                    value_96 = _Cell(True)
                                    _stmt_stack[-1].append(value_96)
                                    value_97 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_91, value_93, value_95, value_96)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_98 = local_t2p_l515_5a7553e71f_88
                                value_99 = value_98
                            value_100 = _roots.keep(value_99)
                        value_77 = value_100
                    else:
                        value_101 = local_t2p_l512_06d1e42187_68
                        value_77 = value_101
                    value_102 = _roots.keep(value_77)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_103 = local_t2p_l504_6040cb87d3_3.get()
                        _stmt_stack[-1].append(value_103)
                        value_104 = _Cell(value_103)
                        _stmt_stack[-1].append(value_104)
                        value_105 = _Cell("_zod")
                        _stmt_stack[-1].append(value_105)
                        value_106 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_104, value_105)
                        _stmt_stack[-1].append(value_106)
                        local_t2p_l516_ae30b01bc5_106 = value_106
                        _roots.scopes[-1].append(local_t2p_l516_ae30b01bc5_106)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_108 = "check"
                        value_109 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_108,))
                        local_t2p_l517_0d317d136f_109 = value_109
                        _roots.scopes[-1].append(local_t2p_l517_0d317d136f_109)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_111 = _Cell("")
                            _stmt_stack[-1].append(value_111)
                            value_112 = _Cell(1.0)
                            _stmt_stack[-1].append(value_112)
                            value_113 = _Cell("(payload) => {\n        const input = payload.value;\n        const size = input.size;\n        if (size >= def.minimum)\n            return;\n        payload.issues.push({\n            origin: util.getSizableOrigin(input),\n            code: \"too_small\",\n            minimum: def.minimum,\n            inclusive: true,\n            input,\n            inst,\n            continue: !def.abort,\n        });\n    }")
                            _stmt_stack[-1].append(value_113)
                            value_114 = _Cell(False)
                            _stmt_stack[-1].append(value_114)
                            value_115 = _Cell(True)
                            _stmt_stack[-1].append(value_115)
                            value_116 = local_t2p_l504_6040cb87d3_3.get()
                            _stmt_stack[-1].append(value_116)
                            value_117 = _Cell(value_116)
                            _stmt_stack[-1].append(value_117)
                            value_118 = local_t2p_l505_c54c4e8bce_4.get()
                            _stmt_stack[-1].append(value_118)
                            value_119 = _Cell(value_118)
                            _stmt_stack[-1].append(value_119)
                            def value_120(capture0, capture1):
                                def invoke(argument2, argument3, argument4, argument5):
                                    return unit_bb69ec3ff107.fn____npm_cache_packages_e149b34141797f1bdf_dfca931766(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                                def clone():
                                    value_121 = capture0.get()
                                    value_122 = _storage._copy_e18b50ad06c684(value_121, True)
                                    value_123 = _Cell(value_122)
                                    value_124 = capture1.get()
                                    value_125 = _storage._copy_e18b50ad06c684(value_124, True)
                                    value_126 = _Cell(value_125)
                                    return value_120(value_123, value_126)
                                return _Function(unit_bb69ec3ff107.fn____npm_cache_packages_e149b34141797f1bdf_dfca931766, invoke, clone, state._function_code(unit_bb69ec3ff107.fn____npm_cache_packages_e149b34141797f1bdf_dfca931766), (state, capture0, capture1,))
                            value_127 = _roots.keep(value_120(value_117, value_119))
                            value_128 = _Cell(value_127)
                            _stmt_stack[-1].append(value_128)
                            value_129 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_111, value_112, value_113, value_114, value_115, value_128)
                            _stmt_stack[-1].append(value_129)
                            local_t2p_l518_0660c091ee_129 = value_129
                            _roots.scopes[-1].append(local_t2p_l518_0660c091ee_129)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_131 = local_t2p_l516_ae30b01bc5_106
                            value_132 = _Cell(value_131)
                            _stmt_stack[-1].append(value_132)
                            value_133 = local_t2p_l517_0d317d136f_109
                            value_134 = _Cell(value_133)
                            _stmt_stack[-1].append(value_134)
                            value_135 = local_t2p_l518_0660c091ee_129
                            value_136 = _Cell(value_135)
                            _stmt_stack[-1].append(value_136)
                            value_137 = _Cell(True)
                            _stmt_stack[-1].append(value_137)
                            value_138 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_132, value_134, value_136, value_137)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_139 = local_t2p_l518_0660c091ee_129
                        value_140 = value_139
                    value_141 = _roots.keep(value_140)
            except (_Return, _Thrown) as _stmt_error:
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
                value_142 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_142)
                return value_142
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_e2e2e5f721 = False
def fn____npm_cache_packages_e149b34141797f1bdf_e2e2e5f721(state, local_t2p_l730_a369769739_0, local_t2p_l731_e461b371ea_1, local_t2p_l732_e28acc78b3_2, local_t2p_l733_6213e045f8_3, local_t2p_l734_5594816b35_4, local_t2p_l735_f2e3b34d93_5):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_e2e2e5f721"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_e2e2e5f721, unit_3d0c4d3b503e, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_e2e2e5f721:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_e2e2e5f721 = True
    with state._heap.frame(state, (local_t2p_l730_a369769739_0, local_t2p_l731_e461b371ea_1, local_t2p_l732_e28acc78b3_2, local_t2p_l733_6213e045f8_3, local_t2p_l734_5594816b35_4, local_t2p_l735_f2e3b34d93_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_7 = local_t2p_l731_e461b371ea_1.get()
                        _stmt_stack[-1].append(value_7)
                        value_8 = _Cell(value_7)
                        _stmt_stack[-1].append(value_8)
                        value_9 = _Cell("pattern")
                        _stmt_stack[-1].append(value_9)
                        value_10 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_8, value_9)
                        _stmt_stack[-1].append(value_10)
                        local_t2p_l736_ceda6febf0_10 = value_10
                        _roots.scopes[-1].append(local_t2p_l736_ceda6febf0_10)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_12 = "lastIndex"
                        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_12,))
                        local_t2p_l737_ae3796d40f_13 = value_13
                        _roots.scopes[-1].append(local_t2p_l737_ae3796d40f_13)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        try:
                            value_15 = 0.0
                            value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_15,))
                            local_t2p_l738_fd51c84d26_16 = value_16
                            _roots.scopes[-1].append(local_t2p_l738_fd51c84d26_16)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_18 = local_t2p_l736_ceda6febf0_10
                            value_19 = _Cell(value_18)
                            _stmt_stack[-1].append(value_19)
                            value_20 = local_t2p_l737_ae3796d40f_13
                            value_21 = _Cell(value_20)
                            _stmt_stack[-1].append(value_21)
                            value_22 = local_t2p_l738_fd51c84d26_16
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
                        value_26 = local_t2p_l738_fd51c84d26_16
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
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_29 = local_t2p_l731_e461b371ea_1.get()
                        _stmt_stack[-1].append(value_29)
                        value_30 = _Cell(value_29)
                        _stmt_stack[-1].append(value_30)
                        value_31 = _Cell("pattern")
                        _stmt_stack[-1].append(value_31)
                        value_32 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_30, value_31)
                        _stmt_stack[-1].append(value_32)
                        local_t2p_l739_4aee615c49_32 = value_32
                        _roots.scopes[-1].append(local_t2p_l739_4aee615c49_32)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_34 = local_t2p_l739_4aee615c49_32
                        value_35 = _Cell(value_34)
                        _stmt_stack[-1].append(value_35)
                        value_36 = "test"
                        value_37 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_36,))
                        _stmt_stack[-1].append(value_37)
                        value_38 = _Cell(value_37)
                        _stmt_stack[-1].append(value_38)
                        value_39 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_35, value_38)
                        _stmt_stack[-1].append(value_39)
                        local_t2p_l740_230f100a43_39 = value_39
                        _roots.scopes[-1].append(local_t2p_l740_230f100a43_39)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_41 = local_t2p_l739_4aee615c49_32
                        value_42 = _Cell(value_41)
                        _stmt_stack[-1].append(value_42)
                        value_43 = local_t2p_l740_230f100a43_39
                        value_44 = _Cell(value_43)
                        _stmt_stack[-1].append(value_44)
                        value_45 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_42, value_44)
                        _stmt_stack[-1].append(value_45)
                        local_t2p_l741_e8080ec6eb_45 = value_45
                        _roots.scopes[-1].append(local_t2p_l741_e8080ec6eb_45)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_47 = local_t2p_l741_e8080ec6eb_45
                    value_48 = _Cell(value_47)
                    _stmt_stack[-1].append(value_48)
                    value_49 = local_t2p_l739_4aee615c49_32
                    value_50 = _Cell(value_49)
                    _stmt_stack[-1].append(value_50)
                    value_51 = local_t2p_l740_230f100a43_39
                    value_52 = _Cell(value_51)
                    _stmt_stack[-1].append(value_52)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_53 = local_t2p_l735_f2e3b34d93_5.get()
                            _stmt_stack[-1].append(value_53)
                            value_54 = _Cell(value_53)
                            _stmt_stack[-1].append(value_54)
                            value_55 = _Cell("value")
                            _stmt_stack[-1].append(value_55)
                            value_56 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_54, value_55)
                            _stmt_stack[-1].append(value_56)
                            value_57 = _Cell(value_56)
                            _stmt_stack[-1].append(value_57)
                            value_58 = _roots.keep(_Vector([value_57], 1))
                            local_t2p_l742_10aee942ea_58 = _roots.bind(_Cell(value_58))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_60 = _roots.keep(local_t2p_l742_10aee942ea_58)
                        value_61 = value_60
                    value_62 = _Cell(value_61)
                    _stmt_stack[-1].append(value_62)
                    value_63 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_48, value_50, value_52, value_62)
                    _stmt_stack[-1].append(value_63)
                    value_64 = value_63
                value_65 = _Cell(value_64)
                _stmt_stack[-1].append(value_65)
                value_66 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_65)
                if value_66:
                    try:
                        value_67 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _roots.operands[0].append(value_67)
                        return value_67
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
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_68 = local_t2p_l735_f2e3b34d93_5.get()
                        _stmt_stack[-1].append(value_68)
                        value_69 = _Cell(value_68)
                        _stmt_stack[-1].append(value_69)
                        value_70 = _Cell("issues")
                        _stmt_stack[-1].append(value_70)
                        value_71 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_69, value_70)
                        _stmt_stack[-1].append(value_71)
                        local_t2p_l743_aba8945b7f_71 = value_71
                        _roots.scopes[-1].append(local_t2p_l743_aba8945b7f_71)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_73 = local_t2p_l743_aba8945b7f_71
                        value_74 = _Cell(value_73)
                        _stmt_stack[-1].append(value_74)
                        value_75 = "push"
                        value_76 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_75,))
                        _stmt_stack[-1].append(value_76)
                        value_77 = _Cell(value_76)
                        _stmt_stack[-1].append(value_77)
                        value_78 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_74, value_77)
                        _stmt_stack[-1].append(value_78)
                        local_t2p_l744_2ee26dfba0_78 = value_78
                        _roots.scopes[-1].append(local_t2p_l744_2ee26dfba0_78)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_80 = local_t2p_l743_aba8945b7f_71
                        value_81 = _Cell(value_80)
                        _stmt_stack[-1].append(value_81)
                        value_82 = local_t2p_l744_2ee26dfba0_78
                        value_83 = _Cell(value_82)
                        _stmt_stack[-1].append(value_83)
                        value_84 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_81, value_83)
                        _stmt_stack[-1].append(value_84)
                        local_t2p_l745_f8b0d923a9_84 = value_84
                        _roots.scopes[-1].append(local_t2p_l745_f8b0d923a9_84)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_86 = local_t2p_l745_f8b0d923a9_84
                    value_87 = _Cell(value_86)
                    _stmt_stack[-1].append(value_87)
                    value_88 = local_t2p_l743_aba8945b7f_71
                    value_89 = _Cell(value_88)
                    _stmt_stack[-1].append(value_89)
                    value_90 = local_t2p_l744_2ee26dfba0_78
                    value_91 = _Cell(value_90)
                    _stmt_stack[-1].append(value_91)
                    with _roots.heap.scope_context:
                        with _roots.heap.statement_context:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_92 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                    _stmt_stack[-1].append(value_92)
                                    local_t2p_l746_59fb67cb5d_92 = value_92
                                    _roots.scopes[-1].append(local_t2p_l746_59fb67cb5d_92)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_94 = local_t2p_l746_59fb67cb5d_92
                                    value_95 = _Cell(value_94)
                                    _stmt_stack[-1].append(value_95)
                                    value_96 = _Cell("origin")
                                    _stmt_stack[-1].append(value_96)
                                    value_97 = "string"
                                    value_98 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_97,))
                                    _stmt_stack[-1].append(value_98)
                                    value_99 = _Cell(value_98)
                                    _stmt_stack[-1].append(value_99)
                                    value_100 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_95, value_96, value_99)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_101 = local_t2p_l746_59fb67cb5d_92
                                    value_102 = _Cell(value_101)
                                    _stmt_stack[-1].append(value_102)
                                    value_103 = _Cell("code")
                                    _stmt_stack[-1].append(value_103)
                                    value_104 = "invalid_format"
                                    value_105 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_104,))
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
                                    value_108 = local_t2p_l746_59fb67cb5d_92
                                    value_109 = _Cell(value_108)
                                    _stmt_stack[-1].append(value_109)
                                    value_110 = _Cell("format")
                                    _stmt_stack[-1].append(value_110)
                                    value_111 = local_t2p_l731_e461b371ea_1.get()
                                    _stmt_stack[-1].append(value_111)
                                    value_112 = _Cell(value_111)
                                    _stmt_stack[-1].append(value_112)
                                    value_113 = _Cell("format")
                                    _stmt_stack[-1].append(value_113)
                                    value_114 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_112, value_113)
                                    _stmt_stack[-1].append(value_114)
                                    value_115 = _Cell(value_114)
                                    _stmt_stack[-1].append(value_115)
                                    value_116 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_109, value_110, value_115)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_117 = local_t2p_l746_59fb67cb5d_92
                                    value_118 = _Cell(value_117)
                                    _stmt_stack[-1].append(value_118)
                                    value_119 = _Cell("input")
                                    _stmt_stack[-1].append(value_119)
                                    value_120 = local_t2p_l735_f2e3b34d93_5.get()
                                    _stmt_stack[-1].append(value_120)
                                    value_121 = _Cell(value_120)
                                    _stmt_stack[-1].append(value_121)
                                    value_122 = _Cell("value")
                                    _stmt_stack[-1].append(value_122)
                                    value_123 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_121, value_122)
                                    _stmt_stack[-1].append(value_123)
                                    value_124 = _Cell(value_123)
                                    _stmt_stack[-1].append(value_124)
                                    value_125 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_118, value_119, value_124)
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_126 = local_t2p_l746_59fb67cb5d_92
                                    value_127 = _Cell(value_126)
                                    _stmt_stack[-1].append(value_127)
                                    value_128 = local_t2p_l731_e461b371ea_1.get()
                                    _stmt_stack[-1].append(value_128)
                                    value_129 = _Cell(value_128)
                                    _stmt_stack[-1].append(value_129)
                                    value_130 = _Cell("pattern")
                                    _stmt_stack[-1].append(value_130)
                                    value_131 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_129, value_130)
                                    _stmt_stack[-1].append(value_131)
                                    value_132 = _Cell(value_131)
                                    _stmt_stack[-1].append(value_132)
                                    value_133 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_132)
                                    if value_133:
                                        def value_135():
                                            with _roots.heap.scope_context:
                                                _stmt_stack.append([])
                                                try:
                                                    value_136 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                                    _stmt_stack[-1].append(value_136)
                                                    local_t2p_l747_6887dac200_136 = value_136
                                                    _roots.scopes[-1].append(local_t2p_l747_6887dac200_136)
                                                except (_Return, _Thrown) as _stmt_error:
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
                                                    value_138 = local_t2p_l747_6887dac200_136
                                                    value_139 = _Cell(value_138)
                                                    _stmt_stack[-1].append(value_139)
                                                    value_140 = _Cell("pattern")
                                                    _stmt_stack[-1].append(value_140)
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            value_141 = local_t2p_l731_e461b371ea_1.get()
                                                            _stmt_stack[-1].append(value_141)
                                                            value_142 = _Cell(value_141)
                                                            _stmt_stack[-1].append(value_142)
                                                            value_143 = _Cell("pattern")
                                                            _stmt_stack[-1].append(value_143)
                                                            value_144 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_142, value_143)
                                                            _stmt_stack[-1].append(value_144)
                                                            local_t2p_l748_c69dc87999_144 = value_144
                                                            _roots.scopes[-1].append(local_t2p_l748_c69dc87999_144)
                                                        with _roots.heap.statement_context:
                                                            value_146 = local_t2p_l748_c69dc87999_144
                                                            value_147 = _Cell(value_146)
                                                            _stmt_stack[-1].append(value_147)
                                                            value_148 = "toString"
                                                            value_149 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_148,))
                                                            _stmt_stack[-1].append(value_149)
                                                            value_150 = _Cell(value_149)
                                                            _stmt_stack[-1].append(value_150)
                                                            value_151 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_147, value_150)
                                                            _stmt_stack[-1].append(value_151)
                                                            local_t2p_l749_43b5bcfde9_151 = value_151
                                                            _roots.scopes[-1].append(local_t2p_l749_43b5bcfde9_151)
                                                        with _roots.heap.statement_context:
                                                            value_153 = local_t2p_l748_c69dc87999_144
                                                            value_154 = _Cell(value_153)
                                                            _stmt_stack[-1].append(value_154)
                                                            value_155 = local_t2p_l749_43b5bcfde9_151
                                                            value_156 = _Cell(value_155)
                                                            _stmt_stack[-1].append(value_156)
                                                            value_157 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_154, value_156)
                                                            _stmt_stack[-1].append(value_157)
                                                            local_t2p_l750_a99328a5cb_157 = value_157
                                                            _roots.scopes[-1].append(local_t2p_l750_a99328a5cb_157)
                                                        value_159 = local_t2p_l750_a99328a5cb_157
                                                        value_160 = _Cell(value_159)
                                                        _stmt_stack[-1].append(value_160)
                                                        value_161 = local_t2p_l748_c69dc87999_144
                                                        value_162 = _Cell(value_161)
                                                        _stmt_stack[-1].append(value_162)
                                                        value_163 = local_t2p_l749_43b5bcfde9_151
                                                        value_164 = _Cell(value_163)
                                                        _stmt_stack[-1].append(value_164)
                                                        with _roots.heap.scope_context:
                                                            try:
                                                                value_165 = _Vector([], 0)
                                                                local_t2p_l751_0ff01b33b6_165 = _roots.bind(_Cell(value_165))
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            value_167 = _roots.keep(local_t2p_l751_0ff01b33b6_165)
                                                            value_168 = value_167
                                                        value_169 = _Cell(value_168)
                                                        _stmt_stack[-1].append(value_169)
                                                        value_170 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_160, value_162, value_164, value_169)
                                                        _stmt_stack[-1].append(value_170)
                                                        value_171 = value_170
                                                    value_172 = _Cell(value_171)
                                                    _stmt_stack[-1].append(value_172)
                                                    value_173 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_139, value_140, value_172)
                                                value_174 = local_t2p_l747_6887dac200_136
                                                value_175 = value_174
                                            return value_175
                                        value_176 = _roots.keep(value_135())
                                        value_134 = value_176
                                    else:
                                        def value_177():
                                            with _roots.heap.scope_context:
                                                _stmt_stack.append([])
                                                try:
                                                    value_178 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                                    _stmt_stack[-1].append(value_178)
                                                    local_t2p_l752_f592c34038_178 = value_178
                                                    _roots.scopes[-1].append(local_t2p_l752_f592c34038_178)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_180 = local_t2p_l752_f592c34038_178
                                                value_181 = value_180
                                            return value_181
                                        value_182 = _roots.keep(value_177())
                                        value_134 = value_182
                                    value_183 = _Cell(value_134)
                                    _stmt_stack[-1].append(value_183)
                                    value_184 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCopyDataProperties_3927_6916c1250d(state, value_127, value_183)
                                _stmt_stack.append([])
                                try:
                                    value_185 = local_t2p_l746_59fb67cb5d_92
                                    value_186 = _Cell(value_185)
                                    _stmt_stack[-1].append(value_186)
                                    value_187 = _Cell("inst")
                                    _stmt_stack[-1].append(value_187)
                                    value_188 = local_t2p_l730_a369769739_0.get()
                                    _stmt_stack[-1].append(value_188)
                                    value_189 = _Cell(value_188)
                                    _stmt_stack[-1].append(value_189)
                                    value_190 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_186, value_187, value_189)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_191 = local_t2p_l746_59fb67cb5d_92
                                    value_192 = _Cell(value_191)
                                    _stmt_stack[-1].append(value_192)
                                    value_193 = _Cell("continue")
                                    _stmt_stack[-1].append(value_193)
                                    value_194 = local_t2p_l731_e461b371ea_1.get()
                                    _stmt_stack[-1].append(value_194)
                                    value_195 = _Cell(value_194)
                                    _stmt_stack[-1].append(value_195)
                                    value_196 = _Cell("abort")
                                    _stmt_stack[-1].append(value_196)
                                    value_197 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_195, value_196)
                                    _stmt_stack[-1].append(value_197)
                                    value_198 = _Cell(value_197)
                                    _stmt_stack[-1].append(value_198)
                                    value_199 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_198)
                                    value_200 = not (value_199)
                                    value_201 = value_200
                                    value_202 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_201,))
                                    _stmt_stack[-1].append(value_202)
                                    value_203 = _Cell(value_202)
                                    _stmt_stack[-1].append(value_203)
                                    value_204 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_192, value_193, value_203)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_205 = local_t2p_l746_59fb67cb5d_92
                                value_206 = value_205
                            value_207 = _Cell(value_206)
                            _stmt_stack[-1].append(value_207)
                            value_208 = _roots.keep(_Vector([value_207], 1))
                            local_t2p_l753_373fe7cb50_208 = _roots.bind(_Cell(value_208))
                        value_210 = _roots.keep(local_t2p_l753_373fe7cb50_208)
                        value_211 = value_210
                    value_212 = _Cell(value_211)
                    _stmt_stack[-1].append(value_212)
                    value_213 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_87, value_89, value_91, value_212)
                    _stmt_stack[-1].append(value_213)
                    value_214 = value_213
            try:
                value_215 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_215)
                return value_215
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_0a172f1b10 = False
def fn____npm_cache_packages_e149b34141797f1bdf_0a172f1b10(state, local_t2p_l849_f06c4e3c00_0, local_t2p_l850_0b696ecda2_1, local_t2p_l851_e0ba5d4a20_2, local_t2p_l852_424eb2d74c_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_0a172f1b10"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_0a172f1b10, unit_001fbc40a058, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_0a172f1b10:
        from pcc_npm_zod.units.v4.core.checks_200a5b4b9e.functions import part_1 as unit_001fbc40a058
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_0a172f1b10 = True
    with state._heap.frame(state, (local_t2p_l849_f06c4e3c00_0, local_t2p_l850_0b696ecda2_1, local_t2p_l851_e0ba5d4a20_2, local_t2p_l852_424eb2d74c_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l852_424eb2d74c_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l849_f06c4e3c00_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l850_0b696ecda2_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l852_424eb2d74c_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l852_424eb2d74c_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_001fbc40a058.fn____npm_cache_packages_e149b34141797f1bdf_3bf5484c6d(state, value_6, value_8, value_10, value_15, value_20)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_a714c7fa0d = False
def fn____npm_cache_packages_e149b34141797f1bdf_a714c7fa0d(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_a714c7fa0d"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_a714c7fa0d, unit_cf0af30de88f
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_a714c7fa0d:
        from pcc_npm_zod.units.v4.core import checks_200a5b4b9e as unit_cf0af30de88f
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_a714c7fa0d = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_2b50fbc14c.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn____npm_cache_packages_e149b34141797f1bdf_d4838a55a9 = False
def fn____npm_cache_packages_e149b34141797f1bdf_d4838a55a9(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_d4838a55a9"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_d4838a55a9, unit_cf0af30de88f
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_d4838a55a9:
        from pcc_npm_zod.units.v4.core import checks_200a5b4b9e as unit_cf0af30de88f
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_d4838a55a9 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_7762d41aaa.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn____npm_cache_packages_e149b34141797f1bdf_f1c5dbd41e = False
def fn____npm_cache_packages_e149b34141797f1bdf_f1c5dbd41e(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_f1c5dbd41e"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_f1c5dbd41e, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_f1c5dbd41e:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_f1c5dbd41e = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("$ZodCheckMinSize")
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_02dc6de657 = False
def fn____npm_cache_packages_e149b34141797f1bdf_02dc6de657(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_02dc6de657"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_02dc6de657, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_02dc6de657:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_02dc6de657 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("$ZodCheckStringFormat")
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
