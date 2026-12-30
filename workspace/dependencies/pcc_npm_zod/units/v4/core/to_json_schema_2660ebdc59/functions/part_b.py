# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zod._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zod import _values as _storage
_linked_fn____npm_cache_packages_e149b34141797f1bdf_6c5ef3267f = False
def fn____npm_cache_packages_e149b34141797f1bdf_6c5ef3267f(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_6c5ef3267f"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_6c5ef3267f, unit_c6a971e3d376
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_6c5ef3267f:
        from pcc_npm_zod.units.v4.core import registries_6ce8e88ea1 as unit_c6a971e3d376
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_6c5ef3267f = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_43669fa668.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn____npm_cache_packages_e149b34141797f1bdf_932184fd39 = False
def fn____npm_cache_packages_e149b34141797f1bdf_932184fd39(state, local_t2p_l971_7d5ffef7e2_0, local_t2p_l972_aad8dd7193_1, local_t2p_l973_88efa1536a_2, local_t2p_l974_6c445a6902_3, local_t2p_l975_343ca477a0_4, local_t2p_l976_f1addb610b_5):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_932184fd39"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_932184fd39, unit_232313f05355, unit_32323df03657, unit_3d0c4d3b503e, unit_51fda80c043a, unit_73e301235121, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f27a6b9cd6f7, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_932184fd39:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_npm_zod.units.v4.core.to_json_schema_2660ebdc59.functions import part_8 as unit_32323df03657
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_932184fd39 = True
    with state._heap.frame(state, (local_t2p_l971_7d5ffef7e2_0, local_t2p_l972_aad8dd7193_1, local_t2p_l973_88efa1536a_2, local_t2p_l974_6c445a6902_3, local_t2p_l975_343ca477a0_4, local_t2p_l976_f1addb610b_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = _Cell("seen")
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(False)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_7, value_8)
                _stmt_stack[-1].append(value_9)
                local_t2p_l977_5ddcbbd744_9 = value_9
                _roots.scopes[-1].append(local_t2p_l977_5ddcbbd744_9)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_11 = _Cell("schema")
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(False)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_11, value_12)
                _stmt_stack[-1].append(value_13)
                local_t2p_l978_83591d0c96_13 = _roots.bind(_Cell(value_13))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_15 = _Cell("_cached")
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(False)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                local_t2p_l979_34bd622c05_17 = _roots.bind(_Cell(value_17))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_19 = _Cell("ref")
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(False)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_19, value_20)
                _stmt_stack[-1].append(value_21)
                local_t2p_l980_a8ab78fe8b_21 = value_21
                _roots.scopes[-1].append(local_t2p_l980_a8ab78fe8b_21)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_23 = _Cell("parent")
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(False)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_23, value_24)
                _stmt_stack[-1].append(value_25)
                local_t2p_l981_fdcc19d9fb_25 = value_25
                _roots.scopes[-1].append(local_t2p_l981_fdcc19d9fb_25)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_27 = local_t2p_l977_5ddcbbd744_9
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_29 = local_t2p_l971_7d5ffef7e2_0.get()
                        _stmt_stack[-1].append(value_29)
                        value_30 = _Cell(value_29)
                        _stmt_stack[-1].append(value_30)
                        value_31 = _Cell("seen")
                        _stmt_stack[-1].append(value_31)
                        value_32 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_30, value_31)
                        _stmt_stack[-1].append(value_32)
                        local_t2p_l982_9f3ce3e41f_32 = value_32
                        _roots.scopes[-1].append(local_t2p_l982_9f3ce3e41f_32)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_34 = local_t2p_l982_9f3ce3e41f_32
                        value_35 = _Cell(value_34)
                        _stmt_stack[-1].append(value_35)
                        value_36 = "get"
                        value_37 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_36,))
                        _stmt_stack[-1].append(value_37)
                        value_38 = _Cell(value_37)
                        _stmt_stack[-1].append(value_38)
                        value_39 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_35, value_38)
                        _stmt_stack[-1].append(value_39)
                        local_t2p_l983_a39571ced0_39 = value_39
                        _roots.scopes[-1].append(local_t2p_l983_a39571ced0_39)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_41 = local_t2p_l982_9f3ce3e41f_32
                        value_42 = _Cell(value_41)
                        _stmt_stack[-1].append(value_42)
                        value_43 = local_t2p_l983_a39571ced0_39
                        value_44 = _Cell(value_43)
                        _stmt_stack[-1].append(value_44)
                        value_45 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_42, value_44)
                        _stmt_stack[-1].append(value_45)
                        local_t2p_l984_4cbc439eff_45 = value_45
                        _roots.scopes[-1].append(local_t2p_l984_4cbc439eff_45)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_47 = local_t2p_l984_4cbc439eff_45
                    value_48 = _Cell(value_47)
                    _stmt_stack[-1].append(value_48)
                    value_49 = local_t2p_l982_9f3ce3e41f_32
                    value_50 = _Cell(value_49)
                    _stmt_stack[-1].append(value_50)
                    value_51 = local_t2p_l983_a39571ced0_39
                    value_52 = _Cell(value_51)
                    _stmt_stack[-1].append(value_52)
                    with _roots.heap.scope_context:
                        try:
                            value_53 = local_t2p_l976_f1addb610b_5.get()
                            value_54 = _Cell(value_53)
                            value_55 = _Vector([value_54], 1)
                            local_t2p_l985_b7ab385b8e_55 = _roots.bind(_Cell(value_55))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_57 = _roots.keep(local_t2p_l985_b7ab385b8e_55)
                        value_58 = value_57
                    value_59 = _Cell(value_58)
                    _stmt_stack[-1].append(value_59)
                    value_60 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_48, value_50, value_52, value_59)
                    _stmt_stack[-1].append(value_60)
                    value_61 = value_60
                value_62 = _Cell(value_61)
                _stmt_stack[-1].append(value_62)
                value_63 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_28, value_62)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_64 = local_t2p_l977_5ddcbbd744_9
                value_65 = _Cell(value_64)
                _stmt_stack[-1].append(value_65)
                value_66 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_65)
                _stmt_stack[-1].append(value_66)
                value_67 = _Cell(value_66)
                _stmt_stack[-1].append(value_67)
                value_68 = _Cell("ref")
                _stmt_stack[-1].append(value_68)
                value_69 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_67, value_68)
                _stmt_stack[-1].append(value_69)
                value_70 = _Cell(value_69)
                _stmt_stack[-1].append(value_70)
                value_71 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                _stmt_stack[-1].append(value_71)
                value_72 = _Cell(value_71)
                _stmt_stack[-1].append(value_72)
                value_73 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_70, value_72)
                value_74 = value_73
                value_75 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_74,))
                _stmt_stack[-1].append(value_75)
                value_76 = _Cell(value_75)
                _stmt_stack[-1].append(value_76)
                value_77 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_76)
                if value_77:
                    try:
                        value_78 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _roots.operands[0].append(value_78)
                        return value_78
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
                value_79 = local_t2p_l978_83591d0c96_13.get()
                _stmt_stack[-1].append(value_79)
                value_80 = _Cell(value_79)
                _stmt_stack[-1].append(value_80)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_81 = local_t2p_l977_5ddcbbd744_9
                        value_82 = _Cell(value_81)
                        _stmt_stack[-1].append(value_82)
                        value_83 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_82)
                        _stmt_stack[-1].append(value_83)
                        value_84 = _Cell(value_83)
                        _stmt_stack[-1].append(value_84)
                        value_85 = _Cell("def")
                        _stmt_stack[-1].append(value_85)
                        value_86 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_84, value_85)
                        _stmt_stack[-1].append(value_86)
                        local_t2p_l986_7abf4359b2_86 = value_86
                        _roots.scopes[-1].append(local_t2p_l986_7abf4359b2_86)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_88 = local_t2p_l986_7abf4359b2_86
                    value_89 = value_88.tag
                    value_90 = value_89 == 0
                    value_91 = value_90
                    if not value_90:
                        value_92 = local_t2p_l986_7abf4359b2_86
                        value_93 = value_92.tag
                        value_94 = value_93 == 1
                        value_91 = value_94
                    if value_91:
                        value_96 = local_t2p_l977_5ddcbbd744_9
                        value_97 = _Cell(value_96)
                        _stmt_stack[-1].append(value_97)
                        value_98 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_97)
                        _stmt_stack[-1].append(value_98)
                        value_99 = _Cell(value_98)
                        _stmt_stack[-1].append(value_99)
                        value_100 = _Cell("schema")
                        _stmt_stack[-1].append(value_100)
                        value_101 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_99, value_100)
                        _stmt_stack[-1].append(value_101)
                        value_95 = value_101
                    else:
                        value_102 = local_t2p_l986_7abf4359b2_86
                        value_95 = value_102
                    value_103 = _roots.keep(value_95)
                value_104 = _Cell(value_103)
                _stmt_stack[-1].append(value_104)
                value_105 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_80, value_104)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_106 = local_t2p_l979_34bd622c05_17.get()
                _stmt_stack[-1].append(value_106)
                value_107 = _Cell(value_106)
                _stmt_stack[-1].append(value_107)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_108 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                        _stmt_stack[-1].append(value_108)
                        local_t2p_l987_128bf4d0e4_108 = value_108
                        _roots.scopes[-1].append(local_t2p_l987_128bf4d0e4_108)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_110 = local_t2p_l987_128bf4d0e4_108
                        value_111 = _Cell(value_110)
                        _stmt_stack[-1].append(value_111)
                        value_112 = local_t2p_l978_83591d0c96_13.get()
                        _stmt_stack[-1].append(value_112)
                        value_113 = _Cell(value_112)
                        _stmt_stack[-1].append(value_113)
                        value_114 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_113)
                        _stmt_stack[-1].append(value_114)
                        value_115 = _Cell(value_114)
                        _stmt_stack[-1].append(value_115)
                        value_116 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCopyDataProperties_3927_6916c1250d(state, value_111, value_115)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_117 = local_t2p_l987_128bf4d0e4_108
                    value_118 = value_117
                value_119 = _Cell(value_118)
                _stmt_stack[-1].append(value_119)
                value_120 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_107, value_119)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_121 = local_t2p_l980_a8ab78fe8b_21
                value_122 = _Cell(value_121)
                _stmt_stack[-1].append(value_122)
                value_123 = local_t2p_l977_5ddcbbd744_9
                value_124 = _Cell(value_123)
                _stmt_stack[-1].append(value_124)
                value_125 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_124)
                _stmt_stack[-1].append(value_125)
                value_126 = _Cell(value_125)
                _stmt_stack[-1].append(value_126)
                value_127 = _Cell("ref")
                _stmt_stack[-1].append(value_127)
                value_128 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_126, value_127)
                _stmt_stack[-1].append(value_128)
                value_129 = _Cell(value_128)
                _stmt_stack[-1].append(value_129)
                value_130 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_122, value_129)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_131 = local_t2p_l977_5ddcbbd744_9
                        value_132 = _Cell(value_131)
                        _stmt_stack[-1].append(value_132)
                        value_133 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_132)
                        _stmt_stack[-1].append(value_133)
                        local_t2p_l988_22dce53925_133 = value_133
                        _roots.scopes[-1].append(local_t2p_l988_22dce53925_133)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_135 = "ref"
                        value_136 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_135,))
                        local_t2p_l989_7163d6439f_136 = value_136
                        _roots.scopes[-1].append(local_t2p_l989_7163d6439f_136)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        try:
                            value_138 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                            local_t2p_l990_71e5d6f3a1_138 = value_138
                            _roots.scopes[-1].append(local_t2p_l990_71e5d6f3a1_138)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_140 = local_t2p_l988_22dce53925_133
                            value_141 = _Cell(value_140)
                            _stmt_stack[-1].append(value_141)
                            value_142 = local_t2p_l989_7163d6439f_136
                            value_143 = _Cell(value_142)
                            _stmt_stack[-1].append(value_143)
                            value_144 = local_t2p_l990_71e5d6f3a1_138
                            value_145 = _Cell(value_144)
                            _stmt_stack[-1].append(value_145)
                            value_146 = _Cell(True)
                            _stmt_stack[-1].append(value_146)
                            value_147 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_141, value_143, value_145, value_146)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_148 = local_t2p_l990_71e5d6f3a1_138
                        value_149 = value_148
                    value_150 = _roots.keep(value_149)
            except (_Return, _Thrown) as _stmt_error:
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
                value_151 = local_t2p_l980_a8ab78fe8b_21
                value_152 = _Cell(value_151)
                _stmt_stack[-1].append(value_152)
                value_153 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_152)
                _stmt_stack[-1].append(value_153)
                value_154 = _Cell(value_153)
                _stmt_stack[-1].append(value_154)
                value_155 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_154)
                if value_155:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_156 = _Cell("refSeen")
                            _stmt_stack[-1].append(value_156)
                            value_157 = _Cell(False)
                            _stmt_stack[-1].append(value_157)
                            value_158 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_156, value_157)
                            _stmt_stack[-1].append(value_158)
                            local_t2p_l991_c63456b38a_158 = _roots.bind(_Cell(value_158))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_160 = _Cell("refSchema")
                            _stmt_stack[-1].append(value_160)
                            value_161 = _Cell(False)
                            _stmt_stack[-1].append(value_161)
                            value_162 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_160, value_161)
                            _stmt_stack[-1].append(value_162)
                            local_t2p_l992_84ffb169fd_162 = _roots.bind(_Cell(value_162))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_164 = _Cell("isParentRef")
                            _stmt_stack[-1].append(value_164)
                            value_165 = _Cell(False)
                            _stmt_stack[-1].append(value_165)
                            value_166 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_164, value_165)
                            _stmt_stack[-1].append(value_166)
                            local_t2p_l993_41c02d6681_166 = value_166
                            _roots.scopes[-1].append(local_t2p_l993_41c02d6681_166)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_168 = local_t2p_l972_aad8dd7193_1.get()
                            _stmt_stack[-1].append(value_168)
                            value_169 = _Cell(value_168)
                            _stmt_stack[-1].append(value_169)
                            value_170 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_169)
                            _stmt_stack[-1].append(value_170)
                            value_171 = _Cell(value_170)
                            _stmt_stack[-1].append(value_171)
                            value_172 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                            _stmt_stack[-1].append(value_172)
                            value_173 = _Cell(value_172)
                            _stmt_stack[-1].append(value_173)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_174 = local_t2p_l980_a8ab78fe8b_21
                                    value_175 = _Cell(value_174)
                                    _stmt_stack[-1].append(value_175)
                                    value_176 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_175)
                                    _stmt_stack[-1].append(value_176)
                                    value_177 = _Cell(value_176)
                                    _stmt_stack[-1].append(value_177)
                                    value_178 = _roots.keep(_Vector([value_177], 1))
                                    local_t2p_l994_e408dcbc06_178 = _roots.bind(_Cell(value_178))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_180 = _roots.keep(local_t2p_l994_e408dcbc06_178)
                                value_181 = value_180
                            value_182 = _Cell(value_181)
                            _stmt_stack[-1].append(value_182)
                            value_183 = _Cell("flattenRef")
                            _stmt_stack[-1].append(value_183)
                            value_184 = _Cell(True)
                            _stmt_stack[-1].append(value_184)
                            value_185 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_171, value_173, value_182, value_183, value_184)
                            _stmt_stack[-1].append(value_185)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_186 = local_t2p_l991_c63456b38a_158.get()
                            _stmt_stack[-1].append(value_186)
                            value_187 = _Cell(value_186)
                            _stmt_stack[-1].append(value_187)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_188 = local_t2p_l971_7d5ffef7e2_0.get()
                                    _stmt_stack[-1].append(value_188)
                                    value_189 = _Cell(value_188)
                                    _stmt_stack[-1].append(value_189)
                                    value_190 = _Cell("seen")
                                    _stmt_stack[-1].append(value_190)
                                    value_191 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_189, value_190)
                                    _stmt_stack[-1].append(value_191)
                                    local_t2p_l995_e0740b51c7_191 = value_191
                                    _roots.scopes[-1].append(local_t2p_l995_e0740b51c7_191)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_193 = local_t2p_l995_e0740b51c7_191
                                    value_194 = _Cell(value_193)
                                    _stmt_stack[-1].append(value_194)
                                    value_195 = "get"
                                    value_196 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_195,))
                                    _stmt_stack[-1].append(value_196)
                                    value_197 = _Cell(value_196)
                                    _stmt_stack[-1].append(value_197)
                                    value_198 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_194, value_197)
                                    _stmt_stack[-1].append(value_198)
                                    local_t2p_l996_fe74c5e2ac_198 = value_198
                                    _roots.scopes[-1].append(local_t2p_l996_fe74c5e2ac_198)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_200 = local_t2p_l995_e0740b51c7_191
                                    value_201 = _Cell(value_200)
                                    _stmt_stack[-1].append(value_201)
                                    value_202 = local_t2p_l996_fe74c5e2ac_198
                                    value_203 = _Cell(value_202)
                                    _stmt_stack[-1].append(value_203)
                                    value_204 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_201, value_203)
                                    _stmt_stack[-1].append(value_204)
                                    local_t2p_l997_2b492acdb8_204 = value_204
                                    _roots.scopes[-1].append(local_t2p_l997_2b492acdb8_204)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_206 = local_t2p_l997_2b492acdb8_204
                                value_207 = _Cell(value_206)
                                _stmt_stack[-1].append(value_207)
                                value_208 = local_t2p_l995_e0740b51c7_191
                                value_209 = _Cell(value_208)
                                _stmt_stack[-1].append(value_209)
                                value_210 = local_t2p_l996_fe74c5e2ac_198
                                value_211 = _Cell(value_210)
                                _stmt_stack[-1].append(value_211)
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_212 = local_t2p_l980_a8ab78fe8b_21
                                        value_213 = _Cell(value_212)
                                        _stmt_stack[-1].append(value_213)
                                        value_214 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_213)
                                        _stmt_stack[-1].append(value_214)
                                        value_215 = _Cell(value_214)
                                        _stmt_stack[-1].append(value_215)
                                        value_216 = _roots.keep(_Vector([value_215], 1))
                                        local_t2p_l998_cf72a4614e_216 = _roots.bind(_Cell(value_216))
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_218 = _roots.keep(local_t2p_l998_cf72a4614e_216)
                                    value_219 = value_218
                                value_220 = _Cell(value_219)
                                _stmt_stack[-1].append(value_220)
                                value_221 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_207, value_209, value_211, value_220)
                                _stmt_stack[-1].append(value_221)
                                value_222 = value_221
                            value_223 = _Cell(value_222)
                            _stmt_stack[-1].append(value_223)
                            value_224 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_187, value_223)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_225 = local_t2p_l992_84ffb169fd_162.get()
                            _stmt_stack[-1].append(value_225)
                            value_226 = _Cell(value_225)
                            _stmt_stack[-1].append(value_226)
                            value_227 = local_t2p_l991_c63456b38a_158.get()
                            _stmt_stack[-1].append(value_227)
                            value_228 = _Cell(value_227)
                            _stmt_stack[-1].append(value_228)
                            value_229 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_228)
                            _stmt_stack[-1].append(value_229)
                            value_230 = _Cell(value_229)
                            _stmt_stack[-1].append(value_230)
                            value_231 = _Cell("schema")
                            _stmt_stack[-1].append(value_231)
                            value_232 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_230, value_231)
                            _stmt_stack[-1].append(value_232)
                            value_233 = _Cell(value_232)
                            _stmt_stack[-1].append(value_233)
                            value_234 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_226, value_233)
                        except (_Return, _Thrown) as _stmt_error:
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
                                    value_235 = local_t2p_l992_84ffb169fd_162.get()
                                    _stmt_stack[-1].append(value_235)
                                    value_236 = _Cell(value_235)
                                    _stmt_stack[-1].append(value_236)
                                    value_237 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_236)
                                    _stmt_stack[-1].append(value_237)
                                    value_238 = _Cell(value_237)
                                    _stmt_stack[-1].append(value_238)
                                    value_239 = _Cell("$ref")
                                    _stmt_stack[-1].append(value_239)
                                    value_240 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_238, value_239)
                                    _stmt_stack[-1].append(value_240)
                                    local_t2p_l999_3cd42adecc_240 = value_240
                                    _roots.scopes[-1].append(local_t2p_l999_3cd42adecc_240)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_242 = local_t2p_l999_3cd42adecc_240
                                value_243 = _Cell(value_242)
                                _stmt_stack[-1].append(value_243)
                                value_244 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_243)
                                if value_244:
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_246 = local_t2p_l971_7d5ffef7e2_0.get()
                                            _stmt_stack[-1].append(value_246)
                                            value_247 = _Cell(value_246)
                                            _stmt_stack[-1].append(value_247)
                                            value_248 = _Cell("target")
                                            _stmt_stack[-1].append(value_248)
                                            value_249 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_247, value_248)
                                            _stmt_stack[-1].append(value_249)
                                            value_250 = _Cell(value_249)
                                            _stmt_stack[-1].append(value_250)
                                            value_251 = "draft-07"
                                            value_252 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_251,))
                                            _stmt_stack[-1].append(value_252)
                                            value_253 = _Cell(value_252)
                                            _stmt_stack[-1].append(value_253)
                                            value_254 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_250, value_253)
                                            value_255 = value_254
                                            value_256 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_255,))
                                            _stmt_stack[-1].append(value_256)
                                            local_t2p_l1000_690feb8b54_256 = _roots.bind(_Cell(value_256))
                                        except (_Return, _Thrown) as _stmt_error:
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
                                                    value_258 = True
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                if not value_258:
                                                    break
                                                try:
                                                    def value_259():
                                                        with _roots.heap.statement_context:
                                                            value_260 = local_t2p_l1000_690feb8b54_256.get()
                                                            _stmt_stack[-1].append(value_260)
                                                            value_261 = _Cell(value_260)
                                                            _stmt_stack[-1].append(value_261)
                                                            value_262 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_261)
                                                            value_263 = not (value_262)
                                                            if value_263:
                                                                with _roots.heap.statement_context:
                                                                    value_264 = local_t2p_l971_7d5ffef7e2_0.get()
                                                                    _stmt_stack[-1].append(value_264)
                                                                    value_265 = _Cell(value_264)
                                                                    _stmt_stack[-1].append(value_265)
                                                                    value_266 = _Cell("target")
                                                                    _stmt_stack[-1].append(value_266)
                                                                    value_267 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_265, value_266)
                                                                    _stmt_stack[-1].append(value_267)
                                                                    value_268 = _Cell(value_267)
                                                                    _stmt_stack[-1].append(value_268)
                                                                    value_269 = "draft-04"
                                                                    value_270 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_269,))
                                                                    _stmt_stack[-1].append(value_270)
                                                                    value_271 = _Cell(value_270)
                                                                    _stmt_stack[-1].append(value_271)
                                                                    value_272 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_268, value_271)
                                                                    value_273 = value_272
                                                                    value_274 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_273,))
                                                                    _stmt_stack[-1].append(value_274)
                                                                    local_t2p_l1000_690feb8b54_256.value = value_274
                                                            else:
                                                                with _roots.heap.statement_context:
                                                                    raise _Break()
                                                        with _roots.heap.statement_context:
                                                            value_275 = local_t2p_l1000_690feb8b54_256.get()
                                                            _stmt_stack[-1].append(value_275)
                                                            value_276 = _Cell(value_275)
                                                            _stmt_stack[-1].append(value_276)
                                                            value_277 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_276)
                                                            value_278 = not (value_277)
                                                            if value_278:
                                                                with _roots.heap.statement_context:
                                                                    value_279 = local_t2p_l971_7d5ffef7e2_0.get()
                                                                    _stmt_stack[-1].append(value_279)
                                                                    value_280 = _Cell(value_279)
                                                                    _stmt_stack[-1].append(value_280)
                                                                    value_281 = _Cell("target")
                                                                    _stmt_stack[-1].append(value_281)
                                                                    value_282 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_280, value_281)
                                                                    _stmt_stack[-1].append(value_282)
                                                                    value_283 = _Cell(value_282)
                                                                    _stmt_stack[-1].append(value_283)
                                                                    value_284 = "openapi-3.0"
                                                                    value_285 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_284,))
                                                                    _stmt_stack[-1].append(value_285)
                                                                    value_286 = _Cell(value_285)
                                                                    _stmt_stack[-1].append(value_286)
                                                                    value_287 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_283, value_286)
                                                                    value_288 = value_287
                                                                    value_289 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_288,))
                                                                    _stmt_stack[-1].append(value_289)
                                                                    local_t2p_l1000_690feb8b54_256.value = value_289
                                                            else:
                                                                with _roots.heap.statement_context:
                                                                    raise _Break()
                                                        with _roots.heap.statement_context:
                                                            raise _Break()
                                                    value_259()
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
                                        value_290 = local_t2p_l1000_690feb8b54_256.get()
                                        _stmt_stack[-1].append(value_290)
                                        value_291 = value_290
                                    value_245 = value_291
                                else:
                                    value_292 = local_t2p_l999_3cd42adecc_240
                                    value_245 = value_292
                                value_293 = _roots.keep(value_245)
                            value_294 = _Cell(value_293)
                            _stmt_stack[-1].append(value_294)
                            value_295 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_294)
                            if value_295:
                                with _roots.heap.statement_context:
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_296 = local_t2p_l978_83591d0c96_13.get()
                                            _stmt_stack[-1].append(value_296)
                                            value_297 = _Cell(value_296)
                                            _stmt_stack[-1].append(value_297)
                                            value_298 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_297)
                                            _stmt_stack[-1].append(value_298)
                                            local_t2p_l1001_6a48753693_298 = _roots.bind(_Cell(value_298))
                                        except (_Return, _Thrown) as _stmt_error:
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
                                            value_300 = "allOf"
                                            value_301 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_300,))
                                            local_t2p_l1002_a29de88e82_301 = _roots.bind(_Cell(value_301))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        def value_303():
                                            with _roots.heap.scope_context:
                                                with _roots.heap.statement_context:
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            value_304 = local_t2p_l978_83591d0c96_13.get()
                                                            _stmt_stack[-1].append(value_304)
                                                            value_305 = _Cell(value_304)
                                                            _stmt_stack[-1].append(value_305)
                                                            value_306 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_305)
                                                            _stmt_stack[-1].append(value_306)
                                                            value_307 = _Cell(value_306)
                                                            _stmt_stack[-1].append(value_307)
                                                            value_308 = _Cell("allOf")
                                                            _stmt_stack[-1].append(value_308)
                                                            value_309 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_307, value_308)
                                                            _stmt_stack[-1].append(value_309)
                                                            local_t2p_l1003_db9667e87b_309 = value_309
                                                            _roots.scopes[-1].append(local_t2p_l1003_db9667e87b_309)
                                                        value_311 = local_t2p_l1003_db9667e87b_309
                                                        value_312 = value_311.tag
                                                        value_313 = value_312 == 0
                                                        value_314 = value_313
                                                        if not value_313:
                                                            value_315 = local_t2p_l1003_db9667e87b_309
                                                            value_316 = value_315.tag
                                                            value_317 = value_316 == 1
                                                            value_314 = value_317
                                                        if value_314:
                                                            with _roots.heap.scope_context:
                                                                try:
                                                                    value_319 = _Vector([], 0)
                                                                    local_t2p_l1004_c427ada3bf_319 = _roots.bind(_Cell(value_319))
                                                                finally:
                                                                    if _stmt_heap.tables:
                                                                        _stmt_heap.work += 1
                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                            _stmt_heap.collect()
                                                                value_321 = _roots.keep(local_t2p_l1004_c427ada3bf_319)
                                                                value_322 = value_321
                                                            value_323 = _Cell(value_322)
                                                            _stmt_stack[-1].append(value_323)
                                                            value_324 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_323)
                                                            _stmt_stack[-1].append(value_324)
                                                            value_318 = value_324
                                                        else:
                                                            value_325 = local_t2p_l1003_db9667e87b_309
                                                            value_318 = value_325
                                                        value_326 = _roots.keep(value_318)
                                                    local_t2p_l1005_b9cccd6e93_326 = value_326
                                                    _roots.scopes[-1].append(local_t2p_l1005_b9cccd6e93_326)
                                                _stmt_stack.append([])
                                                try:
                                                    value_328 = local_t2p_l1001_6a48753693_298.get()
                                                    _stmt_stack[-1].append(value_328)
                                                    value_329 = _Cell(value_328)
                                                    _stmt_stack[-1].append(value_329)
                                                    value_330 = local_t2p_l1002_a29de88e82_301.get()
                                                    _stmt_stack[-1].append(value_330)
                                                    value_331 = _Cell(value_330)
                                                    _stmt_stack[-1].append(value_331)
                                                    value_332 = local_t2p_l1005_b9cccd6e93_326
                                                    value_333 = _Cell(value_332)
                                                    _stmt_stack[-1].append(value_333)
                                                    value_334 = _Cell(True)
                                                    _stmt_stack[-1].append(value_334)
                                                    value_335 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_329, value_331, value_333, value_334)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_336 = local_t2p_l1005_b9cccd6e93_326
                                                value_337 = value_336
                                            return value_337
                                        value_338 = _roots.keep(value_303())
                                        value_339 = value_338
                                _stmt_stack.append([])
                                try:
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_340 = local_t2p_l978_83591d0c96_13.get()
                                            _stmt_stack[-1].append(value_340)
                                            value_341 = _Cell(value_340)
                                            _stmt_stack[-1].append(value_341)
                                            value_342 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_341)
                                            _stmt_stack[-1].append(value_342)
                                            value_343 = _Cell(value_342)
                                            _stmt_stack[-1].append(value_343)
                                            value_344 = _Cell("allOf")
                                            _stmt_stack[-1].append(value_344)
                                            value_345 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_343, value_344)
                                            _stmt_stack[-1].append(value_345)
                                            local_t2p_l1006_14395d4aad_345 = value_345
                                            _roots.scopes[-1].append(local_t2p_l1006_14395d4aad_345)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        _stmt_stack.append([])
                                        try:
                                            value_347 = local_t2p_l1006_14395d4aad_345
                                            value_348 = _Cell(value_347)
                                            _stmt_stack[-1].append(value_348)
                                            value_349 = "push"
                                            value_350 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_349,))
                                            _stmt_stack[-1].append(value_350)
                                            value_351 = _Cell(value_350)
                                            _stmt_stack[-1].append(value_351)
                                            value_352 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_348, value_351)
                                            _stmt_stack[-1].append(value_352)
                                            local_t2p_l1007_cf393ce8a8_352 = value_352
                                            _roots.scopes[-1].append(local_t2p_l1007_cf393ce8a8_352)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        _stmt_stack.append([])
                                        try:
                                            value_354 = local_t2p_l1006_14395d4aad_345
                                            value_355 = _Cell(value_354)
                                            _stmt_stack[-1].append(value_355)
                                            value_356 = local_t2p_l1007_cf393ce8a8_352
                                            value_357 = _Cell(value_356)
                                            _stmt_stack[-1].append(value_357)
                                            value_358 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_355, value_357)
                                            _stmt_stack[-1].append(value_358)
                                            local_t2p_l1008_bf0a245b94_358 = value_358
                                            _roots.scopes[-1].append(local_t2p_l1008_bf0a245b94_358)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_360 = local_t2p_l1008_bf0a245b94_358
                                        value_361 = _Cell(value_360)
                                        _stmt_stack[-1].append(value_361)
                                        value_362 = local_t2p_l1006_14395d4aad_345
                                        value_363 = _Cell(value_362)
                                        _stmt_stack[-1].append(value_363)
                                        value_364 = local_t2p_l1007_cf393ce8a8_352
                                        value_365 = _Cell(value_364)
                                        _stmt_stack[-1].append(value_365)
                                        def value_366():
                                            with _roots.heap.scope_context:
                                                _stmt_stack.append([])
                                                try:
                                                    value_367 = local_t2p_l992_84ffb169fd_162.get()
                                                    _stmt_stack[-1].append(value_367)
                                                    value_368 = _Cell(value_367)
                                                    _stmt_stack[-1].append(value_368)
                                                    value_369 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_368)
                                                    _stmt_stack[-1].append(value_369)
                                                    value_370 = _Cell(value_369)
                                                    _stmt_stack[-1].append(value_370)
                                                    value_371 = _roots.keep(_Vector([value_370], 1))
                                                    local_t2p_l1009_59750beb02_371 = _roots.bind(_Cell(value_371))
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_373 = _roots.keep(local_t2p_l1009_59750beb02_371)
                                                value_374 = value_373
                                            return value_374
                                        value_375 = _roots.keep(value_366())
                                        value_376 = _Cell(value_375)
                                        _stmt_stack[-1].append(value_376)
                                        value_377 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_361, value_363, value_365, value_376)
                                        _stmt_stack[-1].append(value_377)
                                        value_378 = value_377
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_379 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_to_json_schema_js:99")
                                    _stmt_stack[-1].append(value_379)
                                    value_380 = _Cell("assignProps")
                                    _stmt_stack[-1].append(value_380)
                                    value_381 = _Cell(1.0)
                                    _stmt_stack[-1].append(value_381)
                                    value_382 = _Cell("function assignProps(target, ...sources) {\n    for (const source of sources) {\n        for (const key of Reflect.ownKeys(source)) {\n            if (Object.prototype.propertyIsEnumerable.call(source, key)) {\n                assignProp(target, key, source[key]);\n            }\n        }\n    }\n    return target;\n}")
                                    _stmt_stack[-1].append(value_382)
                                    value_383 = _Cell(True)
                                    _stmt_stack[-1].append(value_383)
                                    value_384 = _Cell(True)
                                    _stmt_stack[-1].append(value_384)
                                    def value_385():
                                        def invoke(argument0, argument1, argument2, argument3):
                                            return unit_32323df03657.fn____npm_cache_packages_e149b34141797f1bdf_f68eafa66b(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                        def clone():
                                            return value_385()
                                        return _Function(unit_32323df03657.fn____npm_cache_packages_e149b34141797f1bdf_f68eafa66b, invoke, clone, state._function_code(unit_32323df03657.fn____npm_cache_packages_e149b34141797f1bdf_f68eafa66b), (state, ))
                                    value_386 = _roots.keep(value_385())
                                    value_387 = _Cell(value_386)
                                    _stmt_stack[-1].append(value_387)
                                    value_388 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_379, value_380, value_381, value_382, value_383, value_384, value_387)
                                    _stmt_stack[-1].append(value_388)
                                    value_389 = _Cell(value_388)
                                    _stmt_stack[-1].append(value_389)
                                    value_390 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                    _stmt_stack[-1].append(value_390)
                                    value_391 = _Cell(value_390)
                                    _stmt_stack[-1].append(value_391)
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_392 = local_t2p_l978_83591d0c96_13.get()
                                            _stmt_stack[-1].append(value_392)
                                            value_393 = _Cell(value_392)
                                            _stmt_stack[-1].append(value_393)
                                            value_394 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_393)
                                            _stmt_stack[-1].append(value_394)
                                            value_395 = _Cell(value_394)
                                            _stmt_stack[-1].append(value_395)
                                            value_396 = local_t2p_l992_84ffb169fd_162.get()
                                            _stmt_stack[-1].append(value_396)
                                            value_397 = _Cell(value_396)
                                            _stmt_stack[-1].append(value_397)
                                            value_398 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_397)
                                            _stmt_stack[-1].append(value_398)
                                            value_399 = _Cell(value_398)
                                            _stmt_stack[-1].append(value_399)
                                            value_400 = _roots.keep(_Vector([value_395, value_399], 2))
                                            local_t2p_l1010_9d06159309_400 = _roots.bind(_Cell(value_400))
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_402 = _roots.keep(local_t2p_l1010_9d06159309_400)
                                        value_403 = value_402
                                    value_404 = _Cell(value_403)
                                    _stmt_stack[-1].append(value_404)
                                    value_405 = _Cell("assignProps")
                                    _stmt_stack[-1].append(value_405)
                                    value_406 = _Cell(True)
                                    _stmt_stack[-1].append(value_406)
                                    value_407 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_389, value_391, value_404, value_405, value_406)
                                    _stmt_stack[-1].append(value_407)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_408 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_to_json_schema_js:99")
                            _stmt_stack[-1].append(value_408)
                            value_409 = _Cell("assignProps")
                            _stmt_stack[-1].append(value_409)
                            value_410 = _Cell(1.0)
                            _stmt_stack[-1].append(value_410)
                            value_411 = _Cell("function assignProps(target, ...sources) {\n    for (const source of sources) {\n        for (const key of Reflect.ownKeys(source)) {\n            if (Object.prototype.propertyIsEnumerable.call(source, key)) {\n                assignProp(target, key, source[key]);\n            }\n        }\n    }\n    return target;\n}")
                            _stmt_stack[-1].append(value_411)
                            value_412 = _Cell(True)
                            _stmt_stack[-1].append(value_412)
                            value_413 = _Cell(True)
                            _stmt_stack[-1].append(value_413)
                            def value_414():
                                def invoke(argument0, argument1, argument2, argument3):
                                    return unit_32323df03657.fn____npm_cache_packages_e149b34141797f1bdf_f68eafa66b(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                def clone():
                                    return value_414()
                                return _Function(unit_32323df03657.fn____npm_cache_packages_e149b34141797f1bdf_f68eafa66b, invoke, clone, state._function_code(unit_32323df03657.fn____npm_cache_packages_e149b34141797f1bdf_f68eafa66b), (state, ))
                            value_415 = _roots.keep(value_414())
                            value_416 = _Cell(value_415)
                            _stmt_stack[-1].append(value_416)
                            value_417 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_408, value_409, value_410, value_411, value_412, value_413, value_416)
                            _stmt_stack[-1].append(value_417)
                            value_418 = _Cell(value_417)
                            _stmt_stack[-1].append(value_418)
                            value_419 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                            _stmt_stack[-1].append(value_419)
                            value_420 = _Cell(value_419)
                            _stmt_stack[-1].append(value_420)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_421 = local_t2p_l978_83591d0c96_13.get()
                                    _stmt_stack[-1].append(value_421)
                                    value_422 = _Cell(value_421)
                                    _stmt_stack[-1].append(value_422)
                                    value_423 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_422)
                                    _stmt_stack[-1].append(value_423)
                                    value_424 = _Cell(value_423)
                                    _stmt_stack[-1].append(value_424)
                                    value_425 = local_t2p_l979_34bd622c05_17.get()
                                    _stmt_stack[-1].append(value_425)
                                    value_426 = _Cell(value_425)
                                    _stmt_stack[-1].append(value_426)
                                    value_427 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_426)
                                    _stmt_stack[-1].append(value_427)
                                    value_428 = _Cell(value_427)
                                    _stmt_stack[-1].append(value_428)
                                    value_429 = _roots.keep(_Vector([value_424, value_428], 2))
                                    local_t2p_l1011_0b8148a55f_429 = _roots.bind(_Cell(value_429))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_431 = _roots.keep(local_t2p_l1011_0b8148a55f_429)
                                value_432 = value_431
                            value_433 = _Cell(value_432)
                            _stmt_stack[-1].append(value_433)
                            value_434 = _Cell("assignProps")
                            _stmt_stack[-1].append(value_434)
                            value_435 = _Cell(True)
                            _stmt_stack[-1].append(value_435)
                            value_436 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_418, value_420, value_433, value_434, value_435)
                            _stmt_stack[-1].append(value_436)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_437 = local_t2p_l993_41c02d6681_166
                            value_438 = _Cell(value_437)
                            _stmt_stack[-1].append(value_438)
                            value_439 = local_t2p_l976_f1addb610b_5.get()
                            _stmt_stack[-1].append(value_439)
                            value_440 = _Cell(value_439)
                            _stmt_stack[-1].append(value_440)
                            value_441 = _Cell("_zod")
                            _stmt_stack[-1].append(value_441)
                            value_442 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_440, value_441)
                            _stmt_stack[-1].append(value_442)
                            value_443 = _Cell(value_442)
                            _stmt_stack[-1].append(value_443)
                            value_444 = _Cell("parent")
                            _stmt_stack[-1].append(value_444)
                            value_445 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_443, value_444)
                            _stmt_stack[-1].append(value_445)
                            value_446 = _Cell(value_445)
                            _stmt_stack[-1].append(value_446)
                            value_447 = local_t2p_l980_a8ab78fe8b_21
                            value_448 = _Cell(value_447)
                            _stmt_stack[-1].append(value_448)
                            value_449 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_448)
                            _stmt_stack[-1].append(value_449)
                            value_450 = _Cell(value_449)
                            _stmt_stack[-1].append(value_450)
                            value_451 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_446, value_450)
                            value_452 = value_451
                            value_453 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_452,))
                            _stmt_stack[-1].append(value_453)
                            value_454 = _Cell(value_453)
                            _stmt_stack[-1].append(value_454)
                            value_455 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_438, value_454)
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_456 = local_t2p_l993_41c02d6681_166
                            value_457 = _Cell(value_456)
                            _stmt_stack[-1].append(value_457)
                            value_458 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_457)
                            _stmt_stack[-1].append(value_458)
                            value_459 = _Cell(value_458)
                            _stmt_stack[-1].append(value_459)
                            value_460 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_459)
                            if value_460:
                                with _roots.heap.statement_context:
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_461 = _Cell("key")
                                            _stmt_stack[-1].append(value_461)
                                            value_462 = _Cell(False)
                                            _stmt_stack[-1].append(value_462)
                                            value_463 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_461, value_462)
                                            _stmt_stack[-1].append(value_463)
                                            local_t2p_l1012_d9641f60b9_463 = value_463
                                            _roots.scopes[-1].append(local_t2p_l1012_d9641f60b9_463)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        _stmt_stack.append([])
                                        try:
                                            value_465 = local_t2p_l978_83591d0c96_13.get()
                                            _stmt_stack[-1].append(value_465)
                                            value_466 = _Cell(value_465)
                                            _stmt_stack[-1].append(value_466)
                                            value_467 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_466)
                                            _stmt_stack[-1].append(value_467)
                                            value_468 = _Cell(value_467)
                                            _stmt_stack[-1].append(value_468)
                                            value_469 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForInStart_311950____7261e1a6dc(state, value_468)
                                            _stmt_stack[-1].append(value_469)
                                            local_t2p_l1013_78f7c393d1_469 = _roots.bind(_Cell(value_469))
                                        except (_Return, _Thrown) as _stmt_error:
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
                                                    value_471 = local_t2p_l1013_78f7c393d1_469.get()
                                                    _stmt_stack[-1].append(value_471)
                                                    value_472 = _Cell(value_471)
                                                    _stmt_stack[-1].append(value_472)
                                                    value_473 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsForInNext_315752____1ec244e5d4(state, value_472)
                                                    value_474 = value_473
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                if not value_474:
                                                    break
                                                try:
                                                    def value_475():
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_476 = _Cell("key")
                                                                _stmt_stack[-1].append(value_476)
                                                                value_477 = _Cell(False)
                                                                _stmt_stack[-1].append(value_477)
                                                                value_478 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_476, value_477)
                                                                _stmt_stack[-1].append(value_478)
                                                                local_t2p_l1014_c613cca9a6_478 = value_478
                                                                _roots.scopes[-1].append(local_t2p_l1014_c613cca9a6_478)
                                                            with _roots.heap.statement_context:
                                                                value_480 = local_t2p_l1014_c613cca9a6_478
                                                                value_481 = _Cell(value_480)
                                                                _stmt_stack[-1].append(value_481)
                                                                value_482 = local_t2p_l1013_78f7c393d1_469.get()
                                                                _stmt_stack[-1].append(value_482)
                                                                value_483 = _Cell(value_482)
                                                                _stmt_stack[-1].append(value_483)
                                                                value_484 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForInValue_316328____8e4a295f0b(state, value_483)
                                                                _stmt_stack[-1].append(value_484)
                                                                value_485 = _Cell(value_484)
                                                                _stmt_stack[-1].append(value_485)
                                                                value_486 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_481, value_485)
                                                            with _roots.heap.statement_context:
                                                                with _roots.heap.scope_context:
                                                                    with _roots.heap.statement_context:
                                                                        value_487 = local_t2p_l1014_c613cca9a6_478
                                                                        value_488 = _Cell(value_487)
                                                                        _stmt_stack[-1].append(value_488)
                                                                        value_489 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_488)
                                                                        _stmt_stack[-1].append(value_489)
                                                                        value_490 = _Cell(value_489)
                                                                        _stmt_stack[-1].append(value_490)
                                                                        value_491 = "$ref"
                                                                        value_492 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_491,))
                                                                        _stmt_stack[-1].append(value_492)
                                                                        value_493 = _Cell(value_492)
                                                                        _stmt_stack[-1].append(value_493)
                                                                        value_494 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_490, value_493)
                                                                        value_495 = value_494
                                                                        value_496 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_495,))
                                                                        _stmt_stack[-1].append(value_496)
                                                                        local_t2p_l1015_0e45ce844a_496 = value_496
                                                                        _roots.scopes[-1].append(local_t2p_l1015_0e45ce844a_496)
                                                                    value_498 = local_t2p_l1015_0e45ce844a_496
                                                                    value_499 = _Cell(value_498)
                                                                    _stmt_stack[-1].append(value_499)
                                                                    value_500 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_499)
                                                                    if value_500:
                                                                        value_502 = local_t2p_l1015_0e45ce844a_496
                                                                        value_501 = value_502
                                                                    else:
                                                                        value_503 = local_t2p_l1014_c613cca9a6_478
                                                                        value_504 = _Cell(value_503)
                                                                        _stmt_stack[-1].append(value_504)
                                                                        value_505 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_504)
                                                                        _stmt_stack[-1].append(value_505)
                                                                        value_506 = _Cell(value_505)
                                                                        _stmt_stack[-1].append(value_506)
                                                                        value_507 = "allOf"
                                                                        value_508 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_507,))
                                                                        _stmt_stack[-1].append(value_508)
                                                                        value_509 = _Cell(value_508)
                                                                        _stmt_stack[-1].append(value_509)
                                                                        value_510 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_506, value_509)
                                                                        value_511 = value_510
                                                                        value_512 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_511,))
                                                                        _stmt_stack[-1].append(value_512)
                                                                        value_501 = value_512
                                                                    value_513 = _roots.keep(value_501)
                                                                value_514 = _Cell(value_513)
                                                                _stmt_stack[-1].append(value_514)
                                                                value_515 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_514)
                                                                if value_515:
                                                                    with _roots.heap.statement_context:
                                                                        raise _Continue()
                                                                else:
                                                                    pass
                                                            with _roots.heap.statement_context:
                                                                value_516 = local_t2p_l979_34bd622c05_17.get()
                                                                _stmt_stack[-1].append(value_516)
                                                                value_517 = _Cell(value_516)
                                                                _stmt_stack[-1].append(value_517)
                                                                value_518 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_517)
                                                                _stmt_stack[-1].append(value_518)
                                                                value_519 = _Cell(value_518)
                                                                _stmt_stack[-1].append(value_519)
                                                                value_520 = local_t2p_l1014_c613cca9a6_478
                                                                value_521 = _Cell(value_520)
                                                                _stmt_stack[-1].append(value_521)
                                                                value_522 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_521)
                                                                _stmt_stack[-1].append(value_522)
                                                                value_523 = _Cell(value_522)
                                                                _stmt_stack[-1].append(value_523)
                                                                value_524 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsIn_395481____1ba714026b(state, value_519, value_523)
                                                                value_525 = value_524
                                                                value_526 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_525,))
                                                                _stmt_stack[-1].append(value_526)
                                                                value_527 = _Cell(value_526)
                                                                _stmt_stack[-1].append(value_527)
                                                                value_528 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_527)
                                                                value_529 = not (value_528)
                                                                value_530 = value_529
                                                                value_531 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_530,))
                                                                _stmt_stack[-1].append(value_531)
                                                                value_532 = _Cell(value_531)
                                                                _stmt_stack[-1].append(value_532)
                                                                value_533 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_532)
                                                                if value_533:
                                                                    with _roots.heap.statement_context:
                                                                        value_534 = local_t2p_l978_83591d0c96_13.get()
                                                                        _stmt_stack[-1].append(value_534)
                                                                        value_535 = _Cell(value_534)
                                                                        _stmt_stack[-1].append(value_535)
                                                                        value_536 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_535)
                                                                        _stmt_stack[-1].append(value_536)
                                                                        value_537 = _Cell(value_536)
                                                                        _stmt_stack[-1].append(value_537)
                                                                        value_538 = local_t2p_l1014_c613cca9a6_478
                                                                        value_539 = _Cell(value_538)
                                                                        _stmt_stack[-1].append(value_539)
                                                                        value_540 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_539)
                                                                        _stmt_stack[-1].append(value_540)
                                                                        value_541 = _Cell(value_540)
                                                                        _stmt_stack[-1].append(value_541)
                                                                        value_542 = _Cell(True)
                                                                        _stmt_stack[-1].append(value_542)
                                                                        value_543 = unit_73e301235121.fn_t2p_rt_core_ts_jsDeleteKeyMode_351297____f2c2de7101(state, value_537, value_541, value_542)
                                                                        value_544 = value_543
                                                                        value_545 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_544,))
                                                                        _stmt_stack[-1].append(value_545)
                                                                else:
                                                                    pass
                                                    value_475()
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
                        with _roots.heap.statement_context:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_546 = local_t2p_l992_84ffb169fd_162.get()
                                    _stmt_stack[-1].append(value_546)
                                    value_547 = _Cell(value_546)
                                    _stmt_stack[-1].append(value_547)
                                    value_548 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_547)
                                    _stmt_stack[-1].append(value_548)
                                    value_549 = _Cell(value_548)
                                    _stmt_stack[-1].append(value_549)
                                    value_550 = _Cell("$ref")
                                    _stmt_stack[-1].append(value_550)
                                    value_551 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_549, value_550)
                                    _stmt_stack[-1].append(value_551)
                                    local_t2p_l1016_c31e294762_551 = value_551
                                    _roots.scopes[-1].append(local_t2p_l1016_c31e294762_551)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_553 = local_t2p_l1016_c31e294762_551
                                value_554 = _Cell(value_553)
                                _stmt_stack[-1].append(value_554)
                                value_555 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_554)
                                if value_555:
                                    value_557 = local_t2p_l991_c63456b38a_158.get()
                                    _stmt_stack[-1].append(value_557)
                                    value_558 = _Cell(value_557)
                                    _stmt_stack[-1].append(value_558)
                                    value_559 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_558)
                                    _stmt_stack[-1].append(value_559)
                                    value_560 = _Cell(value_559)
                                    _stmt_stack[-1].append(value_560)
                                    value_561 = _Cell("def")
                                    _stmt_stack[-1].append(value_561)
                                    value_562 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_560, value_561)
                                    _stmt_stack[-1].append(value_562)
                                    value_556 = value_562
                                else:
                                    value_563 = local_t2p_l1016_c31e294762_551
                                    value_556 = value_563
                                value_564 = _roots.keep(value_556)
                            value_565 = _Cell(value_564)
                            _stmt_stack[-1].append(value_565)
                            value_566 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_565)
                            if value_566:
                                with _roots.heap.statement_context:
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_567 = _Cell("key")
                                            _stmt_stack[-1].append(value_567)
                                            value_568 = _Cell(False)
                                            _stmt_stack[-1].append(value_568)
                                            value_569 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_567, value_568)
                                            _stmt_stack[-1].append(value_569)
                                            local_t2p_l1017_9476119c8e_569 = value_569
                                            _roots.scopes[-1].append(local_t2p_l1017_9476119c8e_569)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        _stmt_stack.append([])
                                        try:
                                            value_571 = local_t2p_l978_83591d0c96_13.get()
                                            _stmt_stack[-1].append(value_571)
                                            value_572 = _Cell(value_571)
                                            _stmt_stack[-1].append(value_572)
                                            value_573 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_572)
                                            _stmt_stack[-1].append(value_573)
                                            value_574 = _Cell(value_573)
                                            _stmt_stack[-1].append(value_574)
                                            value_575 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForInStart_311950____7261e1a6dc(state, value_574)
                                            _stmt_stack[-1].append(value_575)
                                            local_t2p_l1018_14cb2ba68c_575 = _roots.bind(_Cell(value_575))
                                        except (_Return, _Thrown) as _stmt_error:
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
                                                    value_577 = local_t2p_l1018_14cb2ba68c_575.get()
                                                    _stmt_stack[-1].append(value_577)
                                                    value_578 = _Cell(value_577)
                                                    _stmt_stack[-1].append(value_578)
                                                    value_579 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsForInNext_315752____1ec244e5d4(state, value_578)
                                                    value_580 = value_579
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                if not value_580:
                                                    break
                                                try:
                                                    def value_581():
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_582 = _Cell("key")
                                                                _stmt_stack[-1].append(value_582)
                                                                value_583 = _Cell(False)
                                                                _stmt_stack[-1].append(value_583)
                                                                value_584 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_582, value_583)
                                                                _stmt_stack[-1].append(value_584)
                                                                local_t2p_l1019_ac9ed1027f_584 = value_584
                                                                _roots.scopes[-1].append(local_t2p_l1019_ac9ed1027f_584)
                                                            with _roots.heap.statement_context:
                                                                value_586 = local_t2p_l1019_ac9ed1027f_584
                                                                value_587 = _Cell(value_586)
                                                                _stmt_stack[-1].append(value_587)
                                                                value_588 = local_t2p_l1018_14cb2ba68c_575.get()
                                                                _stmt_stack[-1].append(value_588)
                                                                value_589 = _Cell(value_588)
                                                                _stmt_stack[-1].append(value_589)
                                                                value_590 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForInValue_316328____8e4a295f0b(state, value_589)
                                                                _stmt_stack[-1].append(value_590)
                                                                value_591 = _Cell(value_590)
                                                                _stmt_stack[-1].append(value_591)
                                                                value_592 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_587, value_591)
                                                            with _roots.heap.statement_context:
                                                                with _roots.heap.scope_context:
                                                                    with _roots.heap.statement_context:
                                                                        value_593 = local_t2p_l1019_ac9ed1027f_584
                                                                        value_594 = _Cell(value_593)
                                                                        _stmt_stack[-1].append(value_594)
                                                                        value_595 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_594)
                                                                        _stmt_stack[-1].append(value_595)
                                                                        value_596 = _Cell(value_595)
                                                                        _stmt_stack[-1].append(value_596)
                                                                        value_597 = "$ref"
                                                                        value_598 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_597,))
                                                                        _stmt_stack[-1].append(value_598)
                                                                        value_599 = _Cell(value_598)
                                                                        _stmt_stack[-1].append(value_599)
                                                                        value_600 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_596, value_599)
                                                                        value_601 = value_600
                                                                        value_602 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_601,))
                                                                        _stmt_stack[-1].append(value_602)
                                                                        local_t2p_l1020_1030a3f7bd_602 = value_602
                                                                        _roots.scopes[-1].append(local_t2p_l1020_1030a3f7bd_602)
                                                                    value_604 = local_t2p_l1020_1030a3f7bd_602
                                                                    value_605 = _Cell(value_604)
                                                                    _stmt_stack[-1].append(value_605)
                                                                    value_606 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_605)
                                                                    if value_606:
                                                                        value_608 = local_t2p_l1020_1030a3f7bd_602
                                                                        value_607 = value_608
                                                                    else:
                                                                        value_609 = local_t2p_l1019_ac9ed1027f_584
                                                                        value_610 = _Cell(value_609)
                                                                        _stmt_stack[-1].append(value_610)
                                                                        value_611 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_610)
                                                                        _stmt_stack[-1].append(value_611)
                                                                        value_612 = _Cell(value_611)
                                                                        _stmt_stack[-1].append(value_612)
                                                                        value_613 = "allOf"
                                                                        value_614 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_613,))
                                                                        _stmt_stack[-1].append(value_614)
                                                                        value_615 = _Cell(value_614)
                                                                        _stmt_stack[-1].append(value_615)
                                                                        value_616 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_612, value_615)
                                                                        value_617 = value_616
                                                                        value_618 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_617,))
                                                                        _stmt_stack[-1].append(value_618)
                                                                        value_607 = value_618
                                                                    value_619 = _roots.keep(value_607)
                                                                value_620 = _Cell(value_619)
                                                                _stmt_stack[-1].append(value_620)
                                                                value_621 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_620)
                                                                if value_621:
                                                                    with _roots.heap.statement_context:
                                                                        raise _Continue()
                                                                else:
                                                                    pass
                                                            with _roots.heap.statement_context:
                                                                with _roots.heap.scope_context:
                                                                    with _roots.heap.statement_context:
                                                                        value_622 = local_t2p_l991_c63456b38a_158.get()
                                                                        _stmt_stack[-1].append(value_622)
                                                                        value_623 = _Cell(value_622)
                                                                        _stmt_stack[-1].append(value_623)
                                                                        value_624 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_623)
                                                                        _stmt_stack[-1].append(value_624)
                                                                        value_625 = _Cell(value_624)
                                                                        _stmt_stack[-1].append(value_625)
                                                                        value_626 = _Cell("def")
                                                                        _stmt_stack[-1].append(value_626)
                                                                        value_627 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_625, value_626)
                                                                        _stmt_stack[-1].append(value_627)
                                                                        value_628 = _Cell(value_627)
                                                                        _stmt_stack[-1].append(value_628)
                                                                        value_629 = local_t2p_l1019_ac9ed1027f_584
                                                                        value_630 = _Cell(value_629)
                                                                        _stmt_stack[-1].append(value_630)
                                                                        value_631 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_630)
                                                                        _stmt_stack[-1].append(value_631)
                                                                        value_632 = _Cell(value_631)
                                                                        _stmt_stack[-1].append(value_632)
                                                                        value_633 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsIn_395481____1ba714026b(state, value_628, value_632)
                                                                        value_634 = value_633
                                                                        value_635 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_634,))
                                                                        _stmt_stack[-1].append(value_635)
                                                                        local_t2p_l1021_4bcb4f8976_635 = value_635
                                                                        _roots.scopes[-1].append(local_t2p_l1021_4bcb4f8976_635)
                                                                    value_637 = local_t2p_l1021_4bcb4f8976_635
                                                                    value_638 = _Cell(value_637)
                                                                    _stmt_stack[-1].append(value_638)
                                                                    value_639 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_638)
                                                                    if value_639:
                                                                        with _roots.heap.scope_context:
                                                                            with _roots.heap.statement_context:
                                                                                value_641 = _Cell("JSON")
                                                                                _stmt_stack[-1].append(value_641)
                                                                                value_642 = _Cell(True)
                                                                                _stmt_stack[-1].append(value_642)
                                                                                value_643 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_641, value_642)
                                                                                _stmt_stack[-1].append(value_643)
                                                                                local_t2p_l1022_a0269abee9_643 = value_643
                                                                                _roots.scopes[-1].append(local_t2p_l1022_a0269abee9_643)
                                                                            with _roots.heap.statement_context:
                                                                                value_645 = local_t2p_l1022_a0269abee9_643
                                                                                value_646 = _Cell(value_645)
                                                                                _stmt_stack[-1].append(value_646)
                                                                                value_647 = "stringify"
                                                                                value_648 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_647,))
                                                                                _stmt_stack[-1].append(value_648)
                                                                                value_649 = _Cell(value_648)
                                                                                _stmt_stack[-1].append(value_649)
                                                                                value_650 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_646, value_649)
                                                                                _stmt_stack[-1].append(value_650)
                                                                                local_t2p_l1023_c295018892_650 = value_650
                                                                                _roots.scopes[-1].append(local_t2p_l1023_c295018892_650)
                                                                            with _roots.heap.statement_context:
                                                                                value_652 = local_t2p_l1022_a0269abee9_643
                                                                                value_653 = _Cell(value_652)
                                                                                _stmt_stack[-1].append(value_653)
                                                                                value_654 = local_t2p_l1023_c295018892_650
                                                                                value_655 = _Cell(value_654)
                                                                                _stmt_stack[-1].append(value_655)
                                                                                value_656 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_653, value_655)
                                                                                _stmt_stack[-1].append(value_656)
                                                                                local_t2p_l1024_b77f686448_656 = value_656
                                                                                _roots.scopes[-1].append(local_t2p_l1024_b77f686448_656)
                                                                            value_658 = local_t2p_l1024_b77f686448_656
                                                                            value_659 = _Cell(value_658)
                                                                            _stmt_stack[-1].append(value_659)
                                                                            value_660 = local_t2p_l1022_a0269abee9_643
                                                                            value_661 = _Cell(value_660)
                                                                            _stmt_stack[-1].append(value_661)
                                                                            value_662 = local_t2p_l1023_c295018892_650
                                                                            value_663 = _Cell(value_662)
                                                                            _stmt_stack[-1].append(value_663)
                                                                            with _roots.heap.scope_context:
                                                                                with _roots.heap.statement_context:
                                                                                    value_664 = local_t2p_l978_83591d0c96_13.get()
                                                                                    _stmt_stack[-1].append(value_664)
                                                                                    value_665 = _Cell(value_664)
                                                                                    _stmt_stack[-1].append(value_665)
                                                                                    value_666 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_665)
                                                                                    _stmt_stack[-1].append(value_666)
                                                                                    value_667 = _Cell(value_666)
                                                                                    _stmt_stack[-1].append(value_667)
                                                                                    value_668 = local_t2p_l1019_ac9ed1027f_584
                                                                                    value_669 = _Cell(value_668)
                                                                                    _stmt_stack[-1].append(value_669)
                                                                                    value_670 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_669)
                                                                                    _stmt_stack[-1].append(value_670)
                                                                                    value_671 = _Cell(value_670)
                                                                                    _stmt_stack[-1].append(value_671)
                                                                                    value_672 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_667, value_671)
                                                                                    _stmt_stack[-1].append(value_672)
                                                                                    value_673 = _Cell(value_672)
                                                                                    _stmt_stack[-1].append(value_673)
                                                                                    value_674 = _roots.keep(_Vector([value_673], 1))
                                                                                    local_t2p_l1025_d9659c70bd_674 = _roots.bind(_Cell(value_674))
                                                                                value_676 = _roots.keep(local_t2p_l1025_d9659c70bd_674)
                                                                                value_677 = value_676
                                                                            value_678 = _Cell(value_677)
                                                                            _stmt_stack[-1].append(value_678)
                                                                            value_679 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_659, value_661, value_663, value_678)
                                                                            _stmt_stack[-1].append(value_679)
                                                                            value_680 = value_679
                                                                        value_681 = _Cell(value_680)
                                                                        _stmt_stack[-1].append(value_681)
                                                                        with _roots.heap.scope_context:
                                                                            with _roots.heap.statement_context:
                                                                                value_682 = _Cell("JSON")
                                                                                _stmt_stack[-1].append(value_682)
                                                                                value_683 = _Cell(True)
                                                                                _stmt_stack[-1].append(value_683)
                                                                                value_684 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_682, value_683)
                                                                                _stmt_stack[-1].append(value_684)
                                                                                local_t2p_l1026_e9986fd524_684 = value_684
                                                                                _roots.scopes[-1].append(local_t2p_l1026_e9986fd524_684)
                                                                            with _roots.heap.statement_context:
                                                                                value_686 = local_t2p_l1026_e9986fd524_684
                                                                                value_687 = _Cell(value_686)
                                                                                _stmt_stack[-1].append(value_687)
                                                                                value_688 = "stringify"
                                                                                value_689 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_688,))
                                                                                _stmt_stack[-1].append(value_689)
                                                                                value_690 = _Cell(value_689)
                                                                                _stmt_stack[-1].append(value_690)
                                                                                value_691 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_687, value_690)
                                                                                _stmt_stack[-1].append(value_691)
                                                                                local_t2p_l1027_13f322c0dc_691 = value_691
                                                                                _roots.scopes[-1].append(local_t2p_l1027_13f322c0dc_691)
                                                                            with _roots.heap.statement_context:
                                                                                value_693 = local_t2p_l1026_e9986fd524_684
                                                                                value_694 = _Cell(value_693)
                                                                                _stmt_stack[-1].append(value_694)
                                                                                value_695 = local_t2p_l1027_13f322c0dc_691
                                                                                value_696 = _Cell(value_695)
                                                                                _stmt_stack[-1].append(value_696)
                                                                                value_697 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_694, value_696)
                                                                                _stmt_stack[-1].append(value_697)
                                                                                local_t2p_l1028_479a90378c_697 = value_697
                                                                                _roots.scopes[-1].append(local_t2p_l1028_479a90378c_697)
                                                                            value_699 = local_t2p_l1028_479a90378c_697
                                                                            value_700 = _Cell(value_699)
                                                                            _stmt_stack[-1].append(value_700)
                                                                            value_701 = local_t2p_l1026_e9986fd524_684
                                                                            value_702 = _Cell(value_701)
                                                                            _stmt_stack[-1].append(value_702)
                                                                            value_703 = local_t2p_l1027_13f322c0dc_691
                                                                            value_704 = _Cell(value_703)
                                                                            _stmt_stack[-1].append(value_704)
                                                                            with _roots.heap.scope_context:
                                                                                with _roots.heap.statement_context:
                                                                                    value_705 = local_t2p_l991_c63456b38a_158.get()
                                                                                    _stmt_stack[-1].append(value_705)
                                                                                    value_706 = _Cell(value_705)
                                                                                    _stmt_stack[-1].append(value_706)
                                                                                    value_707 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_706)
                                                                                    _stmt_stack[-1].append(value_707)
                                                                                    value_708 = _Cell(value_707)
                                                                                    _stmt_stack[-1].append(value_708)
                                                                                    value_709 = _Cell("def")
                                                                                    _stmt_stack[-1].append(value_709)
                                                                                    value_710 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_708, value_709)
                                                                                    _stmt_stack[-1].append(value_710)
                                                                                    value_711 = _Cell(value_710)
                                                                                    _stmt_stack[-1].append(value_711)
                                                                                    value_712 = local_t2p_l1019_ac9ed1027f_584
                                                                                    value_713 = _Cell(value_712)
                                                                                    _stmt_stack[-1].append(value_713)
                                                                                    value_714 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_713)
                                                                                    _stmt_stack[-1].append(value_714)
                                                                                    value_715 = _Cell(value_714)
                                                                                    _stmt_stack[-1].append(value_715)
                                                                                    value_716 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_711, value_715)
                                                                                    _stmt_stack[-1].append(value_716)
                                                                                    value_717 = _Cell(value_716)
                                                                                    _stmt_stack[-1].append(value_717)
                                                                                    value_718 = _roots.keep(_Vector([value_717], 1))
                                                                                    local_t2p_l1029_2426763fb3_718 = _roots.bind(_Cell(value_718))
                                                                                value_720 = _roots.keep(local_t2p_l1029_2426763fb3_718)
                                                                                value_721 = value_720
                                                                            value_722 = _Cell(value_721)
                                                                            _stmt_stack[-1].append(value_722)
                                                                            value_723 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_700, value_702, value_704, value_722)
                                                                            _stmt_stack[-1].append(value_723)
                                                                            value_724 = value_723
                                                                        value_725 = _Cell(value_724)
                                                                        _stmt_stack[-1].append(value_725)
                                                                        value_726 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_681, value_725)
                                                                        value_727 = value_726
                                                                        value_728 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_727,))
                                                                        _stmt_stack[-1].append(value_728)
                                                                        value_640 = value_728
                                                                    else:
                                                                        value_729 = local_t2p_l1021_4bcb4f8976_635
                                                                        value_640 = value_729
                                                                    value_730 = _roots.keep(value_640)
                                                                value_731 = _Cell(value_730)
                                                                _stmt_stack[-1].append(value_731)
                                                                value_732 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_731)
                                                                if value_732:
                                                                    with _roots.heap.statement_context:
                                                                        value_733 = local_t2p_l978_83591d0c96_13.get()
                                                                        _stmt_stack[-1].append(value_733)
                                                                        value_734 = _Cell(value_733)
                                                                        _stmt_stack[-1].append(value_734)
                                                                        value_735 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_734)
                                                                        _stmt_stack[-1].append(value_735)
                                                                        value_736 = _Cell(value_735)
                                                                        _stmt_stack[-1].append(value_736)
                                                                        value_737 = local_t2p_l1019_ac9ed1027f_584
                                                                        value_738 = _Cell(value_737)
                                                                        _stmt_stack[-1].append(value_738)
                                                                        value_739 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_738)
                                                                        _stmt_stack[-1].append(value_739)
                                                                        value_740 = _Cell(value_739)
                                                                        _stmt_stack[-1].append(value_740)
                                                                        value_741 = _Cell(True)
                                                                        _stmt_stack[-1].append(value_741)
                                                                        value_742 = unit_73e301235121.fn_t2p_rt_core_ts_jsDeleteKeyMode_351297____f2c2de7101(state, value_736, value_740, value_741)
                                                                        value_743 = value_742
                                                                        value_744 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_743,))
                                                                        _stmt_stack[-1].append(value_744)
                                                                else:
                                                                    pass
                                                    value_581()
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
                else:
                    pass
            _stmt_stack.append([])
            try:
                value_745 = local_t2p_l981_fdcc19d9fb_25
                value_746 = _Cell(value_745)
                _stmt_stack[-1].append(value_746)
                value_747 = local_t2p_l976_f1addb610b_5.get()
                _stmt_stack[-1].append(value_747)
                value_748 = _Cell(value_747)
                _stmt_stack[-1].append(value_748)
                value_749 = _Cell("_zod")
                _stmt_stack[-1].append(value_749)
                value_750 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_748, value_749)
                _stmt_stack[-1].append(value_750)
                value_751 = _Cell(value_750)
                _stmt_stack[-1].append(value_751)
                value_752 = _Cell("parent")
                _stmt_stack[-1].append(value_752)
                value_753 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_751, value_752)
                _stmt_stack[-1].append(value_753)
                value_754 = _Cell(value_753)
                _stmt_stack[-1].append(value_754)
                value_755 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_746, value_754)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_756 = local_t2p_l981_fdcc19d9fb_25
                        value_757 = _Cell(value_756)
                        _stmt_stack[-1].append(value_757)
                        value_758 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_757)
                        _stmt_stack[-1].append(value_758)
                        local_t2p_l1030_27ce635381_758 = value_758
                        _roots.scopes[-1].append(local_t2p_l1030_27ce635381_758)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_760 = local_t2p_l1030_27ce635381_758
                    value_761 = _Cell(value_760)
                    _stmt_stack[-1].append(value_761)
                    value_762 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_761)
                    if value_762:
                        value_764 = local_t2p_l981_fdcc19d9fb_25
                        value_765 = _Cell(value_764)
                        _stmt_stack[-1].append(value_765)
                        value_766 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_765)
                        _stmt_stack[-1].append(value_766)
                        value_767 = _Cell(value_766)
                        _stmt_stack[-1].append(value_767)
                        value_768 = local_t2p_l980_a8ab78fe8b_21
                        value_769 = _Cell(value_768)
                        _stmt_stack[-1].append(value_769)
                        value_770 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_769)
                        _stmt_stack[-1].append(value_770)
                        value_771 = _Cell(value_770)
                        _stmt_stack[-1].append(value_771)
                        value_772 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_767, value_771)
                        value_773 = not (value_772)
                        value_774 = value_773
                        value_775 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_774,))
                        _stmt_stack[-1].append(value_775)
                        value_763 = value_775
                    else:
                        value_776 = local_t2p_l1030_27ce635381_758
                        value_763 = value_776
                    value_777 = _roots.keep(value_763)
                value_778 = _Cell(value_777)
                _stmt_stack[-1].append(value_778)
                value_779 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_778)
                if value_779:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_780 = _Cell("parentSeen")
                            _stmt_stack[-1].append(value_780)
                            value_781 = _Cell(False)
                            _stmt_stack[-1].append(value_781)
                            value_782 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_780, value_781)
                            _stmt_stack[-1].append(value_782)
                            local_t2p_l1031_6529ea265b_782 = _roots.bind(_Cell(value_782))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_784 = local_t2p_l972_aad8dd7193_1.get()
                            _stmt_stack[-1].append(value_784)
                            value_785 = _Cell(value_784)
                            _stmt_stack[-1].append(value_785)
                            value_786 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_785)
                            _stmt_stack[-1].append(value_786)
                            value_787 = _Cell(value_786)
                            _stmt_stack[-1].append(value_787)
                            value_788 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                            _stmt_stack[-1].append(value_788)
                            value_789 = _Cell(value_788)
                            _stmt_stack[-1].append(value_789)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_790 = local_t2p_l981_fdcc19d9fb_25
                                    value_791 = _Cell(value_790)
                                    _stmt_stack[-1].append(value_791)
                                    value_792 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_791)
                                    _stmt_stack[-1].append(value_792)
                                    value_793 = _Cell(value_792)
                                    _stmt_stack[-1].append(value_793)
                                    value_794 = _roots.keep(_Vector([value_793], 1))
                                    local_t2p_l1032_ef2c76b35d_794 = _roots.bind(_Cell(value_794))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_796 = _roots.keep(local_t2p_l1032_ef2c76b35d_794)
                                value_797 = value_796
                            value_798 = _Cell(value_797)
                            _stmt_stack[-1].append(value_798)
                            value_799 = _Cell("flattenRef")
                            _stmt_stack[-1].append(value_799)
                            value_800 = _Cell(True)
                            _stmt_stack[-1].append(value_800)
                            value_801 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_787, value_789, value_798, value_799, value_800)
                            _stmt_stack[-1].append(value_801)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_802 = local_t2p_l1031_6529ea265b_782.get()
                            _stmt_stack[-1].append(value_802)
                            value_803 = _Cell(value_802)
                            _stmt_stack[-1].append(value_803)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_804 = local_t2p_l971_7d5ffef7e2_0.get()
                                    _stmt_stack[-1].append(value_804)
                                    value_805 = _Cell(value_804)
                                    _stmt_stack[-1].append(value_805)
                                    value_806 = _Cell("seen")
                                    _stmt_stack[-1].append(value_806)
                                    value_807 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_805, value_806)
                                    _stmt_stack[-1].append(value_807)
                                    local_t2p_l1033_2226c52d3e_807 = value_807
                                    _roots.scopes[-1].append(local_t2p_l1033_2226c52d3e_807)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_809 = local_t2p_l1033_2226c52d3e_807
                                    value_810 = _Cell(value_809)
                                    _stmt_stack[-1].append(value_810)
                                    value_811 = "get"
                                    value_812 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_811,))
                                    _stmt_stack[-1].append(value_812)
                                    value_813 = _Cell(value_812)
                                    _stmt_stack[-1].append(value_813)
                                    value_814 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_810, value_813)
                                    _stmt_stack[-1].append(value_814)
                                    local_t2p_l1034_89709077ed_814 = value_814
                                    _roots.scopes[-1].append(local_t2p_l1034_89709077ed_814)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_816 = local_t2p_l1033_2226c52d3e_807
                                    value_817 = _Cell(value_816)
                                    _stmt_stack[-1].append(value_817)
                                    value_818 = local_t2p_l1034_89709077ed_814
                                    value_819 = _Cell(value_818)
                                    _stmt_stack[-1].append(value_819)
                                    value_820 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_817, value_819)
                                    _stmt_stack[-1].append(value_820)
                                    local_t2p_l1035_96afe2a29e_820 = value_820
                                    _roots.scopes[-1].append(local_t2p_l1035_96afe2a29e_820)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_822 = local_t2p_l1035_96afe2a29e_820
                                value_823 = _Cell(value_822)
                                _stmt_stack[-1].append(value_823)
                                value_824 = local_t2p_l1033_2226c52d3e_807
                                value_825 = _Cell(value_824)
                                _stmt_stack[-1].append(value_825)
                                value_826 = local_t2p_l1034_89709077ed_814
                                value_827 = _Cell(value_826)
                                _stmt_stack[-1].append(value_827)
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_828 = local_t2p_l981_fdcc19d9fb_25
                                        value_829 = _Cell(value_828)
                                        _stmt_stack[-1].append(value_829)
                                        value_830 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_829)
                                        _stmt_stack[-1].append(value_830)
                                        value_831 = _Cell(value_830)
                                        _stmt_stack[-1].append(value_831)
                                        value_832 = _roots.keep(_Vector([value_831], 1))
                                        local_t2p_l1036_fc230e2556_832 = _roots.bind(_Cell(value_832))
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_834 = _roots.keep(local_t2p_l1036_fc230e2556_832)
                                    value_835 = value_834
                                value_836 = _Cell(value_835)
                                _stmt_stack[-1].append(value_836)
                                value_837 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_823, value_825, value_827, value_836)
                                _stmt_stack[-1].append(value_837)
                                value_838 = value_837
                            value_839 = _Cell(value_838)
                            _stmt_stack[-1].append(value_839)
                            value_840 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_803, value_839)
                        except (_Return, _Thrown) as _stmt_error:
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
                                    value_841 = local_t2p_l1031_6529ea265b_782.get()
                                    _stmt_stack[-1].append(value_841)
                                    value_842 = _Cell(value_841)
                                    _stmt_stack[-1].append(value_842)
                                    value_843 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_842)
                                    _stmt_stack[-1].append(value_843)
                                    local_t2p_l1037_810c09e7d3_843 = value_843
                                    _roots.scopes[-1].append(local_t2p_l1037_810c09e7d3_843)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_845 = local_t2p_l1037_810c09e7d3_843
                                value_846 = value_845.tag
                                value_847 = value_846 == 0
                                value_848 = value_847
                                if not value_847:
                                    value_849 = local_t2p_l1037_810c09e7d3_843
                                    value_850 = value_849.tag
                                    value_851 = value_850 == 1
                                    value_848 = value_851
                                if value_848:
                                    value_853 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                    _stmt_stack[-1].append(value_853)
                                    value_852 = value_853
                                else:
                                    value_854 = local_t2p_l1037_810c09e7d3_843
                                    value_855 = _Cell(value_854)
                                    _stmt_stack[-1].append(value_855)
                                    value_856 = _Cell("schema")
                                    _stmt_stack[-1].append(value_856)
                                    value_857 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_855, value_856)
                                    _stmt_stack[-1].append(value_857)
                                    value_858 = _Cell(value_857)
                                    _stmt_stack[-1].append(value_858)
                                    value_859 = _Cell("$ref")
                                    _stmt_stack[-1].append(value_859)
                                    value_860 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_858, value_859)
                                    _stmt_stack[-1].append(value_860)
                                    value_852 = value_860
                                value_861 = _roots.keep(value_852)
                            value_862 = _Cell(value_861)
                            _stmt_stack[-1].append(value_862)
                            value_863 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_862)
                            if value_863:
                                _stmt_stack.append([])
                                try:
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_864 = local_t2p_l978_83591d0c96_13.get()
                                            _stmt_stack[-1].append(value_864)
                                            value_865 = _Cell(value_864)
                                            _stmt_stack[-1].append(value_865)
                                            value_866 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_865)
                                            _stmt_stack[-1].append(value_866)
                                            local_t2p_l1038_e517f62b16_866 = _roots.bind(_Cell(value_866))
                                        except (_Return, _Thrown) as _stmt_error:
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
                                            value_868 = "$ref"
                                            value_869 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_868,))
                                            local_t2p_l1039_1785849b0e_869 = _roots.bind(_Cell(value_869))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        def value_871():
                                            with _roots.heap.scope_context:
                                                _stmt_stack.append([])
                                                try:
                                                    value_872 = local_t2p_l1031_6529ea265b_782.get()
                                                    _stmt_stack[-1].append(value_872)
                                                    value_873 = _Cell(value_872)
                                                    _stmt_stack[-1].append(value_873)
                                                    value_874 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_873)
                                                    _stmt_stack[-1].append(value_874)
                                                    value_875 = _Cell(value_874)
                                                    _stmt_stack[-1].append(value_875)
                                                    value_876 = _Cell("schema")
                                                    _stmt_stack[-1].append(value_876)
                                                    value_877 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_875, value_876)
                                                    _stmt_stack[-1].append(value_877)
                                                    value_878 = _Cell(value_877)
                                                    _stmt_stack[-1].append(value_878)
                                                    value_879 = _Cell("$ref")
                                                    _stmt_stack[-1].append(value_879)
                                                    value_880 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_878, value_879)
                                                    _stmt_stack[-1].append(value_880)
                                                    local_t2p_l1040_4a3a623d6b_880 = value_880
                                                    _roots.scopes[-1].append(local_t2p_l1040_4a3a623d6b_880)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                _stmt_stack.append([])
                                                try:
                                                    value_882 = local_t2p_l1038_e517f62b16_866.get()
                                                    _stmt_stack[-1].append(value_882)
                                                    value_883 = _Cell(value_882)
                                                    _stmt_stack[-1].append(value_883)
                                                    value_884 = local_t2p_l1039_1785849b0e_869.get()
                                                    _stmt_stack[-1].append(value_884)
                                                    value_885 = _Cell(value_884)
                                                    _stmt_stack[-1].append(value_885)
                                                    value_886 = local_t2p_l1040_4a3a623d6b_880
                                                    value_887 = _Cell(value_886)
                                                    _stmt_stack[-1].append(value_887)
                                                    value_888 = _Cell(True)
                                                    _stmt_stack[-1].append(value_888)
                                                    value_889 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_883, value_885, value_887, value_888)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_890 = local_t2p_l1040_4a3a623d6b_880
                                                value_891 = value_890
                                            return value_891
                                        value_892 = _roots.keep(value_871())
                                        value_893 = value_892
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_894 = local_t2p_l1031_6529ea265b_782.get()
                                    _stmt_stack[-1].append(value_894)
                                    value_895 = _Cell(value_894)
                                    _stmt_stack[-1].append(value_895)
                                    value_896 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_895)
                                    _stmt_stack[-1].append(value_896)
                                    value_897 = _Cell(value_896)
                                    _stmt_stack[-1].append(value_897)
                                    value_898 = _Cell("def")
                                    _stmt_stack[-1].append(value_898)
                                    value_899 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_897, value_898)
                                    _stmt_stack[-1].append(value_899)
                                    value_900 = _Cell(value_899)
                                    _stmt_stack[-1].append(value_900)
                                    value_901 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_900)
                                    if value_901:
                                        def value_902():
                                            with _roots.heap.statement_context:
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_903 = _Cell("key")
                                                        _stmt_stack[-1].append(value_903)
                                                        value_904 = _Cell(False)
                                                        _stmt_stack[-1].append(value_904)
                                                        value_905 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_903, value_904)
                                                        _stmt_stack[-1].append(value_905)
                                                        local_t2p_l1041_ac7d1b4b58_905 = value_905
                                                        _roots.scopes[-1].append(local_t2p_l1041_ac7d1b4b58_905)
                                                    with _roots.heap.statement_context:
                                                        value_907 = local_t2p_l978_83591d0c96_13.get()
                                                        _stmt_stack[-1].append(value_907)
                                                        value_908 = _Cell(value_907)
                                                        _stmt_stack[-1].append(value_908)
                                                        value_909 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_908)
                                                        _stmt_stack[-1].append(value_909)
                                                        value_910 = _Cell(value_909)
                                                        _stmt_stack[-1].append(value_910)
                                                        value_911 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForInStart_311950____7261e1a6dc(state, value_910)
                                                        _stmt_stack[-1].append(value_911)
                                                        local_t2p_l1042_a61ab5391d_911 = value_911
                                                        _roots.scopes[-1].append(local_t2p_l1042_a61ab5391d_911)
                                                    with _roots.heap.statement_context:
                                                        while True:
                                                            with _roots.heap.statement_context:
                                                                value_913 = local_t2p_l1042_a61ab5391d_911
                                                                value_914 = _Cell(value_913)
                                                                _stmt_stack[-1].append(value_914)
                                                                value_915 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsForInNext_315752____1ec244e5d4(state, value_914)
                                                                value_916 = value_915
                                                            if not value_916:
                                                                break
                                                            try:
                                                                with _roots.heap.scope_context:
                                                                    with _roots.heap.statement_context:
                                                                        value_917 = _Cell("key")
                                                                        _stmt_stack[-1].append(value_917)
                                                                        value_918 = _Cell(False)
                                                                        _stmt_stack[-1].append(value_918)
                                                                        value_919 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_917, value_918)
                                                                        _stmt_stack[-1].append(value_919)
                                                                        local_t2p_l1043_5ebca06a31_919 = _roots.bind(_Cell(value_919))
                                                                    with _roots.heap.statement_context:
                                                                        value_921 = local_t2p_l1043_5ebca06a31_919.get()
                                                                        _stmt_stack[-1].append(value_921)
                                                                        value_922 = _Cell(value_921)
                                                                        _stmt_stack[-1].append(value_922)
                                                                        value_923 = local_t2p_l1042_a61ab5391d_911
                                                                        value_924 = _Cell(value_923)
                                                                        _stmt_stack[-1].append(value_924)
                                                                        value_925 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForInValue_316328____8e4a295f0b(state, value_924)
                                                                        _stmt_stack[-1].append(value_925)
                                                                        value_926 = _Cell(value_925)
                                                                        _stmt_stack[-1].append(value_926)
                                                                        value_927 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_922, value_926)
                                                                    with _roots.heap.statement_context:
                                                                        with _roots.heap.scope_context:
                                                                            with _roots.heap.statement_context:
                                                                                value_928 = local_t2p_l1043_5ebca06a31_919.get()
                                                                                _stmt_stack[-1].append(value_928)
                                                                                value_929 = _Cell(value_928)
                                                                                _stmt_stack[-1].append(value_929)
                                                                                value_930 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_929)
                                                                                _stmt_stack[-1].append(value_930)
                                                                                value_931 = _Cell(value_930)
                                                                                _stmt_stack[-1].append(value_931)
                                                                                value_932 = "$ref"
                                                                                value_933 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_932,))
                                                                                _stmt_stack[-1].append(value_933)
                                                                                value_934 = _Cell(value_933)
                                                                                _stmt_stack[-1].append(value_934)
                                                                                value_935 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_931, value_934)
                                                                                value_936 = value_935
                                                                                value_937 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_936,))
                                                                                _stmt_stack[-1].append(value_937)
                                                                                local_t2p_l1044_8a09be45bd_937 = value_937
                                                                                _roots.scopes[-1].append(local_t2p_l1044_8a09be45bd_937)
                                                                            value_939 = local_t2p_l1044_8a09be45bd_937
                                                                            value_940 = _Cell(value_939)
                                                                            _stmt_stack[-1].append(value_940)
                                                                            value_941 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_940)
                                                                            if value_941:
                                                                                value_943 = local_t2p_l1044_8a09be45bd_937
                                                                                value_942 = value_943
                                                                            else:
                                                                                value_944 = local_t2p_l1043_5ebca06a31_919.get()
                                                                                _stmt_stack[-1].append(value_944)
                                                                                value_945 = _Cell(value_944)
                                                                                _stmt_stack[-1].append(value_945)
                                                                                value_946 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_945)
                                                                                _stmt_stack[-1].append(value_946)
                                                                                value_947 = _Cell(value_946)
                                                                                _stmt_stack[-1].append(value_947)
                                                                                value_948 = "allOf"
                                                                                value_949 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_948,))
                                                                                _stmt_stack[-1].append(value_949)
                                                                                value_950 = _Cell(value_949)
                                                                                _stmt_stack[-1].append(value_950)
                                                                                value_951 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_947, value_950)
                                                                                value_952 = value_951
                                                                                value_953 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_952,))
                                                                                _stmt_stack[-1].append(value_953)
                                                                                value_942 = value_953
                                                                            value_954 = _roots.keep(value_942)
                                                                        value_955 = _Cell(value_954)
                                                                        _stmt_stack[-1].append(value_955)
                                                                        value_956 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_955)
                                                                        if value_956:
                                                                            with _roots.heap.statement_context:
                                                                                raise _Continue()
                                                                        else:
                                                                            pass
                                                                    with _roots.heap.statement_context:
                                                                        with _roots.heap.scope_context:
                                                                            with _roots.heap.statement_context:
                                                                                value_957 = local_t2p_l1031_6529ea265b_782.get()
                                                                                _stmt_stack[-1].append(value_957)
                                                                                value_958 = _Cell(value_957)
                                                                                _stmt_stack[-1].append(value_958)
                                                                                value_959 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_958)
                                                                                _stmt_stack[-1].append(value_959)
                                                                                value_960 = _Cell(value_959)
                                                                                _stmt_stack[-1].append(value_960)
                                                                                value_961 = _Cell("def")
                                                                                _stmt_stack[-1].append(value_961)
                                                                                value_962 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_960, value_961)
                                                                                _stmt_stack[-1].append(value_962)
                                                                                value_963 = _Cell(value_962)
                                                                                _stmt_stack[-1].append(value_963)
                                                                                value_964 = local_t2p_l1043_5ebca06a31_919.get()
                                                                                _stmt_stack[-1].append(value_964)
                                                                                value_965 = _Cell(value_964)
                                                                                _stmt_stack[-1].append(value_965)
                                                                                value_966 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_965)
                                                                                _stmt_stack[-1].append(value_966)
                                                                                value_967 = _Cell(value_966)
                                                                                _stmt_stack[-1].append(value_967)
                                                                                value_968 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsIn_395481____1ba714026b(state, value_963, value_967)
                                                                                value_969 = value_968
                                                                                value_970 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_969,))
                                                                                _stmt_stack[-1].append(value_970)
                                                                                local_t2p_l1045_ab2d5a769b_970 = value_970
                                                                                _roots.scopes[-1].append(local_t2p_l1045_ab2d5a769b_970)
                                                                            value_972 = local_t2p_l1045_ab2d5a769b_970
                                                                            value_973 = _Cell(value_972)
                                                                            _stmt_stack[-1].append(value_973)
                                                                            value_974 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_973)
                                                                            if value_974:
                                                                                with _roots.heap.scope_context:
                                                                                    with _roots.heap.statement_context:
                                                                                        value_976 = _Cell("JSON")
                                                                                        _stmt_stack[-1].append(value_976)
                                                                                        value_977 = _Cell(True)
                                                                                        _stmt_stack[-1].append(value_977)
                                                                                        value_978 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_976, value_977)
                                                                                        _stmt_stack[-1].append(value_978)
                                                                                        local_t2p_l1046_8a5979f102_978 = value_978
                                                                                        _roots.scopes[-1].append(local_t2p_l1046_8a5979f102_978)
                                                                                    with _roots.heap.statement_context:
                                                                                        value_980 = local_t2p_l1046_8a5979f102_978
                                                                                        value_981 = _Cell(value_980)
                                                                                        _stmt_stack[-1].append(value_981)
                                                                                        value_982 = "stringify"
                                                                                        value_983 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_982,))
                                                                                        _stmt_stack[-1].append(value_983)
                                                                                        value_984 = _Cell(value_983)
                                                                                        _stmt_stack[-1].append(value_984)
                                                                                        value_985 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_981, value_984)
                                                                                        _stmt_stack[-1].append(value_985)
                                                                                        local_t2p_l1047_ebda1aa032_985 = value_985
                                                                                        _roots.scopes[-1].append(local_t2p_l1047_ebda1aa032_985)
                                                                                    with _roots.heap.statement_context:
                                                                                        value_987 = local_t2p_l1046_8a5979f102_978
                                                                                        value_988 = _Cell(value_987)
                                                                                        _stmt_stack[-1].append(value_988)
                                                                                        value_989 = local_t2p_l1047_ebda1aa032_985
                                                                                        value_990 = _Cell(value_989)
                                                                                        _stmt_stack[-1].append(value_990)
                                                                                        value_991 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_988, value_990)
                                                                                        _stmt_stack[-1].append(value_991)
                                                                                        local_t2p_l1048_766e164b27_991 = value_991
                                                                                        _roots.scopes[-1].append(local_t2p_l1048_766e164b27_991)
                                                                                    value_993 = local_t2p_l1048_766e164b27_991
                                                                                    value_994 = _Cell(value_993)
                                                                                    _stmt_stack[-1].append(value_994)
                                                                                    value_995 = local_t2p_l1046_8a5979f102_978
                                                                                    value_996 = _Cell(value_995)
                                                                                    _stmt_stack[-1].append(value_996)
                                                                                    value_997 = local_t2p_l1047_ebda1aa032_985
                                                                                    value_998 = _Cell(value_997)
                                                                                    _stmt_stack[-1].append(value_998)
                                                                                    def value_999():
                                                                                        with _roots.heap.scope_context:
                                                                                            with _roots.heap.statement_context:
                                                                                                value_1000 = local_t2p_l978_83591d0c96_13.get()
                                                                                                _stmt_stack[-1].append(value_1000)
                                                                                                value_1001 = _Cell(value_1000)
                                                                                                _stmt_stack[-1].append(value_1001)
                                                                                                value_1002 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1001)
                                                                                                _stmt_stack[-1].append(value_1002)
                                                                                                value_1003 = _Cell(value_1002)
                                                                                                _stmt_stack[-1].append(value_1003)
                                                                                                value_1004 = local_t2p_l1043_5ebca06a31_919.get()
                                                                                                _stmt_stack[-1].append(value_1004)
                                                                                                value_1005 = _Cell(value_1004)
                                                                                                _stmt_stack[-1].append(value_1005)
                                                                                                value_1006 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1005)
                                                                                                _stmt_stack[-1].append(value_1006)
                                                                                                value_1007 = _Cell(value_1006)
                                                                                                _stmt_stack[-1].append(value_1007)
                                                                                                value_1008 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_1003, value_1007)
                                                                                                _stmt_stack[-1].append(value_1008)
                                                                                                value_1009 = _Cell(value_1008)
                                                                                                _stmt_stack[-1].append(value_1009)
                                                                                                value_1010 = _roots.keep(_Vector([value_1009], 1))
                                                                                                local_t2p_l1049_1a0bc7ea77_1010 = _roots.bind(_Cell(value_1010))
                                                                                            value_1012 = _roots.keep(local_t2p_l1049_1a0bc7ea77_1010)
                                                                                            value_1013 = value_1012
                                                                                        return value_1013
                                                                                    value_1014 = _roots.keep(value_999())
                                                                                    value_1015 = _Cell(value_1014)
                                                                                    _stmt_stack[-1].append(value_1015)
                                                                                    value_1016 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_994, value_996, value_998, value_1015)
                                                                                    _stmt_stack[-1].append(value_1016)
                                                                                    value_1017 = value_1016
                                                                                value_1018 = _Cell(value_1017)
                                                                                _stmt_stack[-1].append(value_1018)
                                                                                with _roots.heap.scope_context:
                                                                                    with _roots.heap.statement_context:
                                                                                        value_1019 = _Cell("JSON")
                                                                                        _stmt_stack[-1].append(value_1019)
                                                                                        value_1020 = _Cell(True)
                                                                                        _stmt_stack[-1].append(value_1020)
                                                                                        value_1021 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_1019, value_1020)
                                                                                        _stmt_stack[-1].append(value_1021)
                                                                                        local_t2p_l1050_c6e972a369_1021 = value_1021
                                                                                        _roots.scopes[-1].append(local_t2p_l1050_c6e972a369_1021)
                                                                                    with _roots.heap.statement_context:
                                                                                        value_1023 = local_t2p_l1050_c6e972a369_1021
                                                                                        value_1024 = _Cell(value_1023)
                                                                                        _stmt_stack[-1].append(value_1024)
                                                                                        value_1025 = "stringify"
                                                                                        value_1026 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1025,))
                                                                                        _stmt_stack[-1].append(value_1026)
                                                                                        value_1027 = _Cell(value_1026)
                                                                                        _stmt_stack[-1].append(value_1027)
                                                                                        value_1028 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_1024, value_1027)
                                                                                        _stmt_stack[-1].append(value_1028)
                                                                                        local_t2p_l1051_c275c7fbfe_1028 = value_1028
                                                                                        _roots.scopes[-1].append(local_t2p_l1051_c275c7fbfe_1028)
                                                                                    with _roots.heap.statement_context:
                                                                                        value_1030 = local_t2p_l1050_c6e972a369_1021
                                                                                        value_1031 = _Cell(value_1030)
                                                                                        _stmt_stack[-1].append(value_1031)
                                                                                        value_1032 = local_t2p_l1051_c275c7fbfe_1028
                                                                                        value_1033 = _Cell(value_1032)
                                                                                        _stmt_stack[-1].append(value_1033)
                                                                                        value_1034 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_1031, value_1033)
                                                                                        _stmt_stack[-1].append(value_1034)
                                                                                        local_t2p_l1052_78b45c0cec_1034 = value_1034
                                                                                        _roots.scopes[-1].append(local_t2p_l1052_78b45c0cec_1034)
                                                                                    value_1036 = local_t2p_l1052_78b45c0cec_1034
                                                                                    value_1037 = _Cell(value_1036)
                                                                                    _stmt_stack[-1].append(value_1037)
                                                                                    value_1038 = local_t2p_l1050_c6e972a369_1021
                                                                                    value_1039 = _Cell(value_1038)
                                                                                    _stmt_stack[-1].append(value_1039)
                                                                                    value_1040 = local_t2p_l1051_c275c7fbfe_1028
                                                                                    value_1041 = _Cell(value_1040)
                                                                                    _stmt_stack[-1].append(value_1041)
                                                                                    def value_1042():
                                                                                        with _roots.heap.scope_context:
                                                                                            with _roots.heap.statement_context:
                                                                                                value_1043 = local_t2p_l1031_6529ea265b_782.get()
                                                                                                _stmt_stack[-1].append(value_1043)
                                                                                                value_1044 = _Cell(value_1043)
                                                                                                _stmt_stack[-1].append(value_1044)
                                                                                                value_1045 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1044)
                                                                                                _stmt_stack[-1].append(value_1045)
                                                                                                value_1046 = _Cell(value_1045)
                                                                                                _stmt_stack[-1].append(value_1046)
                                                                                                value_1047 = _Cell("def")
                                                                                                _stmt_stack[-1].append(value_1047)
                                                                                                value_1048 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1046, value_1047)
                                                                                                _stmt_stack[-1].append(value_1048)
                                                                                                value_1049 = _Cell(value_1048)
                                                                                                _stmt_stack[-1].append(value_1049)
                                                                                                value_1050 = local_t2p_l1043_5ebca06a31_919.get()
                                                                                                _stmt_stack[-1].append(value_1050)
                                                                                                value_1051 = _Cell(value_1050)
                                                                                                _stmt_stack[-1].append(value_1051)
                                                                                                value_1052 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1051)
                                                                                                _stmt_stack[-1].append(value_1052)
                                                                                                value_1053 = _Cell(value_1052)
                                                                                                _stmt_stack[-1].append(value_1053)
                                                                                                value_1054 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_1049, value_1053)
                                                                                                _stmt_stack[-1].append(value_1054)
                                                                                                value_1055 = _Cell(value_1054)
                                                                                                _stmt_stack[-1].append(value_1055)
                                                                                                value_1056 = _roots.keep(_Vector([value_1055], 1))
                                                                                                local_t2p_l1053_2918442e62_1056 = _roots.bind(_Cell(value_1056))
                                                                                            value_1058 = _roots.keep(local_t2p_l1053_2918442e62_1056)
                                                                                            value_1059 = value_1058
                                                                                        return value_1059
                                                                                    value_1060 = _roots.keep(value_1042())
                                                                                    value_1061 = _Cell(value_1060)
                                                                                    _stmt_stack[-1].append(value_1061)
                                                                                    value_1062 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_1037, value_1039, value_1041, value_1061)
                                                                                    _stmt_stack[-1].append(value_1062)
                                                                                    value_1063 = value_1062
                                                                                value_1064 = _Cell(value_1063)
                                                                                _stmt_stack[-1].append(value_1064)
                                                                                value_1065 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_1018, value_1064)
                                                                                value_1066 = value_1065
                                                                                value_1067 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_1066,))
                                                                                _stmt_stack[-1].append(value_1067)
                                                                                value_975 = value_1067
                                                                            else:
                                                                                value_1068 = local_t2p_l1045_ab2d5a769b_970
                                                                                value_975 = value_1068
                                                                            value_1069 = _roots.keep(value_975)
                                                                        value_1070 = _Cell(value_1069)
                                                                        _stmt_stack[-1].append(value_1070)
                                                                        value_1071 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_1070)
                                                                        if value_1071:
                                                                            with _roots.heap.statement_context:
                                                                                value_1072 = local_t2p_l978_83591d0c96_13.get()
                                                                                _stmt_stack[-1].append(value_1072)
                                                                                value_1073 = _Cell(value_1072)
                                                                                _stmt_stack[-1].append(value_1073)
                                                                                value_1074 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1073)
                                                                                _stmt_stack[-1].append(value_1074)
                                                                                value_1075 = _Cell(value_1074)
                                                                                _stmt_stack[-1].append(value_1075)
                                                                                value_1076 = local_t2p_l1043_5ebca06a31_919.get()
                                                                                _stmt_stack[-1].append(value_1076)
                                                                                value_1077 = _Cell(value_1076)
                                                                                _stmt_stack[-1].append(value_1077)
                                                                                value_1078 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1077)
                                                                                _stmt_stack[-1].append(value_1078)
                                                                                value_1079 = _Cell(value_1078)
                                                                                _stmt_stack[-1].append(value_1079)
                                                                                value_1080 = _Cell(True)
                                                                                _stmt_stack[-1].append(value_1080)
                                                                                value_1081 = unit_73e301235121.fn_t2p_rt_core_ts_jsDeleteKeyMode_351297____f2c2de7101(state, value_1075, value_1079, value_1080)
                                                                                value_1082 = value_1081
                                                                                value_1083 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_1082,))
                                                                                _stmt_stack[-1].append(value_1083)
                                                                        else:
                                                                            pass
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
                                        value_902()
                                    else:
                                        pass
                            else:
                                pass
                else:
                    pass
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_1084 = local_t2p_l971_7d5ffef7e2_0.get()
                        local_t2p_l1054_6d22659b4b_1084 = value_1084
                        _roots.scopes[-1].append(local_t2p_l1054_6d22659b4b_1084)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_1086 = local_t2p_l1054_6d22659b4b_1084
                        value_1087 = _Cell(value_1086)
                        _stmt_stack[-1].append(value_1087)
                        value_1088 = "override"
                        value_1089 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1088,))
                        _stmt_stack[-1].append(value_1089)
                        value_1090 = _Cell(value_1089)
                        _stmt_stack[-1].append(value_1090)
                        value_1091 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_1087, value_1090)
                        _stmt_stack[-1].append(value_1091)
                        local_t2p_l1055_c754651b30_1091 = value_1091
                        _roots.scopes[-1].append(local_t2p_l1055_c754651b30_1091)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_1093 = local_t2p_l1054_6d22659b4b_1084
                        value_1094 = _Cell(value_1093)
                        _stmt_stack[-1].append(value_1094)
                        value_1095 = local_t2p_l1055_c754651b30_1091
                        value_1096 = _Cell(value_1095)
                        _stmt_stack[-1].append(value_1096)
                        value_1097 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_1094, value_1096)
                        _stmt_stack[-1].append(value_1097)
                        local_t2p_l1056_07a6cac437_1097 = value_1097
                        _roots.scopes[-1].append(local_t2p_l1056_07a6cac437_1097)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_1099 = local_t2p_l1056_07a6cac437_1097
                    value_1100 = _Cell(value_1099)
                    _stmt_stack[-1].append(value_1100)
                    value_1101 = local_t2p_l1054_6d22659b4b_1084
                    value_1102 = _Cell(value_1101)
                    _stmt_stack[-1].append(value_1102)
                    value_1103 = local_t2p_l1055_c754651b30_1091
                    value_1104 = _Cell(value_1103)
                    _stmt_stack[-1].append(value_1104)
                    with _roots.heap.scope_context:
                        with _roots.heap.statement_context:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_1105 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                    _stmt_stack[-1].append(value_1105)
                                    local_t2p_l1057_38a370793d_1105 = value_1105
                                    _roots.scopes[-1].append(local_t2p_l1057_38a370793d_1105)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_1107 = local_t2p_l1057_38a370793d_1105
                                    value_1108 = _Cell(value_1107)
                                    _stmt_stack[-1].append(value_1108)
                                    value_1109 = _Cell("zodSchema")
                                    _stmt_stack[-1].append(value_1109)
                                    value_1110 = local_t2p_l976_f1addb610b_5.get()
                                    _stmt_stack[-1].append(value_1110)
                                    value_1111 = _Cell(value_1110)
                                    _stmt_stack[-1].append(value_1111)
                                    value_1112 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_1108, value_1109, value_1111)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_1113 = local_t2p_l1057_38a370793d_1105
                                    value_1114 = _Cell(value_1113)
                                    _stmt_stack[-1].append(value_1114)
                                    value_1115 = _Cell("jsonSchema")
                                    _stmt_stack[-1].append(value_1115)
                                    value_1116 = local_t2p_l978_83591d0c96_13.get()
                                    _stmt_stack[-1].append(value_1116)
                                    value_1117 = _Cell(value_1116)
                                    _stmt_stack[-1].append(value_1117)
                                    value_1118 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1117)
                                    _stmt_stack[-1].append(value_1118)
                                    value_1119 = _Cell(value_1118)
                                    _stmt_stack[-1].append(value_1119)
                                    value_1120 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_1114, value_1115, value_1119)
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_1121 = local_t2p_l1057_38a370793d_1105
                                    value_1122 = _Cell(value_1121)
                                    _stmt_stack[-1].append(value_1122)
                                    value_1123 = _Cell("path")
                                    _stmt_stack[-1].append(value_1123)
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_1124 = local_t2p_l977_5ddcbbd744_9
                                            value_1125 = _Cell(value_1124)
                                            _stmt_stack[-1].append(value_1125)
                                            value_1126 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1125)
                                            _stmt_stack[-1].append(value_1126)
                                            value_1127 = _Cell(value_1126)
                                            _stmt_stack[-1].append(value_1127)
                                            value_1128 = _Cell("path")
                                            _stmt_stack[-1].append(value_1128)
                                            value_1129 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1127, value_1128)
                                            _stmt_stack[-1].append(value_1129)
                                            local_t2p_l1058_45c2ad1b1e_1129 = value_1129
                                            _roots.scopes[-1].append(local_t2p_l1058_45c2ad1b1e_1129)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_1131 = local_t2p_l1058_45c2ad1b1e_1129
                                        value_1132 = value_1131.tag
                                        value_1133 = value_1132 == 0
                                        value_1134 = value_1133
                                        if not value_1133:
                                            value_1135 = local_t2p_l1058_45c2ad1b1e_1129
                                            value_1136 = value_1135.tag
                                            value_1137 = value_1136 == 1
                                            value_1134 = value_1137
                                        if value_1134:
                                            def value_1139():
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_1140 = _Vector([], 0)
                                                        local_t2p_l1059_28710943fe_1140 = _roots.bind(_Cell(value_1140))
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    value_1142 = _roots.keep(local_t2p_l1059_28710943fe_1140)
                                                    value_1143 = value_1142
                                                return value_1143
                                            value_1144 = _roots.keep(value_1139())
                                            value_1145 = _Cell(value_1144)
                                            _stmt_stack[-1].append(value_1145)
                                            value_1146 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_1145)
                                            _stmt_stack[-1].append(value_1146)
                                            value_1138 = value_1146
                                        else:
                                            value_1147 = local_t2p_l1058_45c2ad1b1e_1129
                                            value_1138 = value_1147
                                        value_1148 = _roots.keep(value_1138)
                                    value_1149 = _Cell(value_1148)
                                    _stmt_stack[-1].append(value_1149)
                                    value_1150 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_1122, value_1123, value_1149)
                                value_1151 = local_t2p_l1057_38a370793d_1105
                                value_1152 = value_1151
                            value_1153 = _Cell(value_1152)
                            _stmt_stack[-1].append(value_1153)
                            value_1154 = _roots.keep(_Vector([value_1153], 1))
                            local_t2p_l1060_b52a25be5c_1154 = _roots.bind(_Cell(value_1154))
                        value_1156 = _roots.keep(local_t2p_l1060_b52a25be5c_1154)
                        value_1157 = value_1156
                    value_1158 = _Cell(value_1157)
                    _stmt_stack[-1].append(value_1158)
                    value_1159 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_1100, value_1102, value_1104, value_1158)
                    _stmt_stack[-1].append(value_1159)
                    value_1160 = value_1159
            try:
                value_1161 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_1161)
                return value_1161
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_1c20e6c6e3 = False
def fn____npm_cache_packages_e149b34141797f1bdf_1c20e6c6e3(state, local_t2p_l1067_c3e4b71e2a_0, local_t2p_l1068_9c6f4a6a20_1, local_t2p_l1069_35e641afb9_2, local_t2p_l1070_222e61ecf2_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_1c20e6c6e3"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_1c20e6c6e3, unit_3a82fba7b74a, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_1c20e6c6e3:
        from pcc_npm_zod.units.v4.core.to_json_schema_2660ebdc59.functions import part_1 as unit_3a82fba7b74a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_1c20e6c6e3 = True
    with state._heap.frame(state, (local_t2p_l1067_c3e4b71e2a_0, local_t2p_l1068_9c6f4a6a20_1, local_t2p_l1069_35e641afb9_2, local_t2p_l1070_222e61ecf2_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l1068_9c6f4a6a20_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l1070_222e61ecf2_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l1067_c3e4b71e2a_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l1070_222e61ecf2_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_3a82fba7b74a.fn____npm_cache_packages_e149b34141797f1bdf_6e6dc1d2e1(state, value_6, value_8, value_10, value_15)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_864b58facf = False
def fn____npm_cache_packages_e149b34141797f1bdf_864b58facf(state, local_t2p_l1140_d1dba124eb_0, local_t2p_l1141_7fa8b14fcb_1, local_t2p_l1142_1894439895_2, local_t2p_l1143_8eebfb4069_3, local_t2p_l1144_c87b11c899_4, local_t2p_l1145_410750a4d8_5):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_864b58facf"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_864b58facf, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_b4498f1e517c, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_864b58facf:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_npm_zod.units.v4.core.to_json_schema_2660ebdc59.functions import part_7 as unit_b4498f1e517c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_864b58facf = True
    with state._heap.frame(state, (local_t2p_l1140_d1dba124eb_0, local_t2p_l1141_7fa8b14fcb_1, local_t2p_l1142_1894439895_2, local_t2p_l1143_8eebfb4069_3, local_t2p_l1144_c87b11c899_4, local_t2p_l1145_410750a4d8_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_7 = local_t2p_l1145_410750a4d8_5.get()
                        local_t2p_l1146_cfff42b6f7_7 = value_7
                        _roots.scopes[-1].append(local_t2p_l1146_cfff42b6f7_7)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_9 = local_t2p_l1146_cfff42b6f7_7
                    value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                    _stmt_stack[-1].append(value_10)
                    value_11 = _storage._equal_e18b50ad06c684(value_9, value_10)
                    if value_11:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_13 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                _stmt_stack[-1].append(value_13)
                                local_t2p_l1147_0f0441cc3f_13 = value_13
                                _roots.scopes[-1].append(local_t2p_l1147_0f0441cc3f_13)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_15 = local_t2p_l1147_0f0441cc3f_13
                            value_16 = value_15
                        value_12 = value_16
                    else:
                        value_17 = local_t2p_l1146_cfff42b6f7_7
                        value_12 = value_17
                    value_18 = _roots.keep(value_12)
                local_t2p_l1148_47a2de92d5_18 = value_18
                _roots.scopes[-1].append(local_t2p_l1148_47a2de92d5_18)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_20 = _Cell("")
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(1.0)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell("(params) => {\n    const { libraryOptions, target } = params ?? {};\n    const ctx = initializeContext({ ...(libraryOptions ?? {}), target, io, processors });\n    processSchema(schema, ctx);\n    extractDefs(ctx, schema);\n    return finalize(ctx, schema);\n}")
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(False)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(True)
                _stmt_stack[-1].append(value_24)
                value_25 = local_t2p_l1143_8eebfb4069_3.get()
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = local_t2p_l1144_c87b11c899_4.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = local_t2p_l1148_47a2de92d5_18
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                def value_31(capture0, capture1, capture2):
                    def invoke(argument3, argument4, argument5, argument6):
                        return unit_b4498f1e517c.fn____npm_cache_packages_e149b34141797f1bdf_d48879d797(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4), _Cell(argument5), _Cell(argument6))
                    def clone():
                        value_32 = capture0.get()
                        value_33 = _storage._copy_e18b50ad06c684(value_32, True)
                        value_34 = _Cell(value_33)
                        value_35 = capture1.get()
                        value_36 = _storage._copy_e18b50ad06c684(value_35, True)
                        value_37 = _Cell(value_36)
                        value_38 = capture2.get()
                        value_39 = _storage._copy_e18b50ad06c684(value_38, True)
                        value_40 = _Cell(value_39)
                        return value_31(value_34, value_37, value_40)
                    return _Function(unit_b4498f1e517c.fn____npm_cache_packages_e149b34141797f1bdf_d48879d797, invoke, clone, state._function_code(unit_b4498f1e517c.fn____npm_cache_packages_e149b34141797f1bdf_d48879d797), (state, capture0, capture1, capture2,))
                value_41 = _roots.keep(value_31(value_26, value_28, value_30))
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_20, value_21, value_22, value_23, value_24, value_42)
                _stmt_stack[-1].append(value_43)
                _roots.operands[0].append(value_43)
                return value_43
            except (_Return, _Thrown) as _stmt_error:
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
