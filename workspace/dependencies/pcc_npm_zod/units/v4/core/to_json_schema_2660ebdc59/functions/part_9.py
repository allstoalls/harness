# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zod._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zod import _values as _storage
_linked_fn____npm_cache_packages_e149b34141797f1bdf_49e1480c85 = False
def fn____npm_cache_packages_e149b34141797f1bdf_49e1480c85(state, local_t2p_l179_3f91bb9e57_0, local_t2p_l180_1b5db7117d_1, local_t2p_l181_d33c509333_2, local_t2p_l182_cadb927072_3, local_t2p_l183_c8ce4b4dfb_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_49e1480c85"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_49e1480c85, unit_232313f05355, unit_32323df03657, unit_3a82fba7b74a, unit_4d89f1d7a209, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_de618a50001c, unit_eb829ee37b31, unit_f27a6b9cd6f7, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_49e1480c85:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_npm_zod.units.v4.core.to_json_schema_2660ebdc59.functions import part_8 as unit_32323df03657
        from pcc_npm_zod.units.v4.core.to_json_schema_2660ebdc59.functions import part_1 as unit_3a82fba7b74a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_49e1480c85 = True
    with state._heap.frame(state, (local_t2p_l179_3f91bb9e57_0, local_t2p_l180_1b5db7117d_1, local_t2p_l181_d33c509333_2, local_t2p_l182_cadb927072_3, local_t2p_l183_c8ce4b4dfb_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = _Cell("root")
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(False)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_6, value_7)
                _stmt_stack[-1].append(value_8)
                local_t2p_l184_b59a86a168_8 = value_8
                _roots.scopes[-1].append(local_t2p_l184_b59a86a168_8)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_10 = _Cell("idToSchema")
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(False)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_10, value_11)
                _stmt_stack[-1].append(value_12)
                local_t2p_l185_cf50a3ed13_12 = _roots.bind(_Cell(value_12))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_14 = _Cell("makeURI")
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(False)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_14, value_15)
                _stmt_stack[-1].append(value_16)
                local_t2p_l186_9ff616a9ae_16 = value_16
                _roots.scopes[-1].append(local_t2p_l186_9ff616a9ae_16)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_18 = _Cell("extractToDef")
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(False)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_18, value_19)
                _stmt_stack[-1].append(value_20)
                local_t2p_l187_a8ac76b31e_20 = _roots.bind(_Cell(value_20))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_22 = local_t2p_l184_b59a86a168_8
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_24 = local_t2p_l182_cadb927072_3.get()
                        _stmt_stack[-1].append(value_24)
                        value_25 = _Cell(value_24)
                        _stmt_stack[-1].append(value_25)
                        value_26 = _Cell("seen")
                        _stmt_stack[-1].append(value_26)
                        value_27 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_25, value_26)
                        _stmt_stack[-1].append(value_27)
                        local_t2p_l188_42f5e9db0d_27 = value_27
                        _roots.scopes[-1].append(local_t2p_l188_42f5e9db0d_27)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_29 = local_t2p_l188_42f5e9db0d_27
                        value_30 = _Cell(value_29)
                        _stmt_stack[-1].append(value_30)
                        value_31 = "get"
                        value_32 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_31,))
                        _stmt_stack[-1].append(value_32)
                        value_33 = _Cell(value_32)
                        _stmt_stack[-1].append(value_33)
                        value_34 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_30, value_33)
                        _stmt_stack[-1].append(value_34)
                        local_t2p_l189_8a5c294126_34 = value_34
                        _roots.scopes[-1].append(local_t2p_l189_8a5c294126_34)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_36 = local_t2p_l188_42f5e9db0d_27
                        value_37 = _Cell(value_36)
                        _stmt_stack[-1].append(value_37)
                        value_38 = local_t2p_l189_8a5c294126_34
                        value_39 = _Cell(value_38)
                        _stmt_stack[-1].append(value_39)
                        value_40 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_37, value_39)
                        _stmt_stack[-1].append(value_40)
                        local_t2p_l190_f685e4f0ec_40 = value_40
                        _roots.scopes[-1].append(local_t2p_l190_f685e4f0ec_40)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_42 = local_t2p_l190_f685e4f0ec_40
                    value_43 = _Cell(value_42)
                    _stmt_stack[-1].append(value_43)
                    value_44 = local_t2p_l188_42f5e9db0d_27
                    value_45 = _Cell(value_44)
                    _stmt_stack[-1].append(value_45)
                    value_46 = local_t2p_l189_8a5c294126_34
                    value_47 = _Cell(value_46)
                    _stmt_stack[-1].append(value_47)
                    with _roots.heap.scope_context:
                        try:
                            value_48 = local_t2p_l183_c8ce4b4dfb_4.get()
                            value_49 = _Cell(value_48)
                            value_50 = _Vector([value_49], 1)
                            local_t2p_l191_cb775d94fb_50 = _roots.bind(_Cell(value_50))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_52 = _roots.keep(local_t2p_l191_cb775d94fb_50)
                        value_53 = value_52
                    value_54 = _Cell(value_53)
                    _stmt_stack[-1].append(value_54)
                    value_55 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_43, value_45, value_47, value_54)
                    _stmt_stack[-1].append(value_55)
                    value_56 = value_55
                value_57 = _Cell(value_56)
                _stmt_stack[-1].append(value_57)
                value_58 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_23, value_57)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_59 = local_t2p_l184_b59a86a168_8
                value_60 = _Cell(value_59)
                _stmt_stack[-1].append(value_60)
                value_61 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_60)
                _stmt_stack[-1].append(value_61)
                value_62 = _Cell(value_61)
                _stmt_stack[-1].append(value_62)
                value_63 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_62)
                value_64 = not (value_63)
                value_65 = value_64
                value_66 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_65,))
                _stmt_stack[-1].append(value_66)
                value_67 = _Cell(value_66)
                _stmt_stack[-1].append(value_67)
                value_68 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_67)
                if value_68:
                    _stmt_stack.append([])
                    try:
                        value_69 = _Cell("Error")
                        _stmt_stack[-1].append(value_69)
                        value_70 = _Cell(True)
                        _stmt_stack[-1].append(value_70)
                        value_71 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_69, value_70)
                        _stmt_stack[-1].append(value_71)
                        value_72 = _Cell(value_71)
                        _stmt_stack[-1].append(value_72)
                        with _roots.heap.scope_context:
                            try:
                                value_73 = "Unprocessed schema. This is a bug in Zod."
                                value_74 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_73,))
                                value_75 = _Cell(value_74)
                                value_76 = _Vector([value_75], 1)
                                local_t2p_l192_b4c235048b_76 = _roots.bind(_Cell(value_76))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_78 = _roots.keep(local_t2p_l192_b4c235048b_76)
                            value_79 = value_78
                        value_80 = _Cell(value_79)
                        _stmt_stack[-1].append(value_80)
                        value_81 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2(state, value_72, value_80)
                        _stmt_stack[-1].append(value_81)
                        raise _Thrown("_exception_e18b50ad06c684", value_81, True)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_82 = local_t2p_l182_cadb927072_3.get()
                        _stmt_stack[-1].append(value_82)
                        value_83 = _Cell(value_82)
                        _stmt_stack[-1].append(value_83)
                        value_84 = _Cell("external")
                        _stmt_stack[-1].append(value_84)
                        value_85 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_83, value_84)
                        _stmt_stack[-1].append(value_85)
                        local_t2p_l193_447a231ebb_85 = value_85
                        _roots.scopes[-1].append(local_t2p_l193_447a231ebb_85)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_87 = local_t2p_l193_447a231ebb_85
                    value_88 = _Cell(value_87)
                    _stmt_stack[-1].append(value_88)
                    value_89 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_88)
                    if value_89:
                        value_91 = local_t2p_l182_cadb927072_3.get()
                        _stmt_stack[-1].append(value_91)
                        value_92 = _Cell(value_91)
                        _stmt_stack[-1].append(value_92)
                        value_93 = _Cell("sharedDefsExtractedFor")
                        _stmt_stack[-1].append(value_93)
                        value_94 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_92, value_93)
                        _stmt_stack[-1].append(value_94)
                        value_95 = _Cell(value_94)
                        _stmt_stack[-1].append(value_95)
                        value_96 = local_t2p_l182_cadb927072_3.get()
                        _stmt_stack[-1].append(value_96)
                        value_97 = _Cell(value_96)
                        _stmt_stack[-1].append(value_97)
                        value_98 = _Cell("external")
                        _stmt_stack[-1].append(value_98)
                        value_99 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_97, value_98)
                        _stmt_stack[-1].append(value_99)
                        value_100 = _Cell(value_99)
                        _stmt_stack[-1].append(value_100)
                        value_101 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_95, value_100)
                        value_102 = value_101
                        value_103 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_102,))
                        _stmt_stack[-1].append(value_103)
                        value_90 = value_103
                    else:
                        value_104 = local_t2p_l193_447a231ebb_85
                        value_90 = value_104
                    value_105 = _roots.keep(value_90)
                value_106 = _Cell(value_105)
                _stmt_stack[-1].append(value_106)
                value_107 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_106)
                if value_107:
                    _stmt_stack.append([])
                    try:
                        value_108 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_108)
                        raise _Return(value_108)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_109 = local_t2p_l185_cf50a3ed13_12.get()
                _stmt_stack[-1].append(value_109)
                value_110 = _Cell(value_109)
                _stmt_stack[-1].append(value_110)
                value_111 = _Cell("Map")
                _stmt_stack[-1].append(value_111)
                value_112 = _Cell(True)
                _stmt_stack[-1].append(value_112)
                value_113 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_111, value_112)
                _stmt_stack[-1].append(value_113)
                value_114 = _Cell(value_113)
                _stmt_stack[-1].append(value_114)
                with _roots.heap.scope_context:
                    try:
                        value_115 = _Vector([], 0)
                        local_t2p_l194_cfeac37c04_115 = _roots.bind(_Cell(value_115))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_117 = _roots.keep(local_t2p_l194_cfeac37c04_115)
                    value_118 = value_117
                value_119 = _Cell(value_118)
                _stmt_stack[-1].append(value_119)
                value_120 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2(state, value_114, value_119)
                _stmt_stack[-1].append(value_120)
                value_121 = _Cell(value_120)
                _stmt_stack[-1].append(value_121)
                value_122 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_110, value_121)
            except (_Return, _Thrown) as _stmt_error:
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
                                value_123 = local_t2p_l182_cadb927072_3.get()
                                _stmt_stack[-1].append(value_123)
                                value_124 = _Cell(value_123)
                                _stmt_stack[-1].append(value_124)
                                value_125 = _Cell("seen")
                                _stmt_stack[-1].append(value_125)
                                value_126 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_124, value_125)
                                _stmt_stack[-1].append(value_126)
                                local_t2p_l195_c327a541d6_126 = value_126
                                _roots.scopes[-1].append(local_t2p_l195_c327a541d6_126)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_128 = local_t2p_l195_c327a541d6_126
                                value_129 = _Cell(value_128)
                                _stmt_stack[-1].append(value_129)
                                value_130 = "entries"
                                value_131 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_130,))
                                _stmt_stack[-1].append(value_131)
                                value_132 = _Cell(value_131)
                                _stmt_stack[-1].append(value_132)
                                value_133 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_129, value_132)
                                _stmt_stack[-1].append(value_133)
                                local_t2p_l196_c7afb23433_133 = value_133
                                _roots.scopes[-1].append(local_t2p_l196_c7afb23433_133)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_135 = local_t2p_l195_c327a541d6_126
                                value_136 = _Cell(value_135)
                                _stmt_stack[-1].append(value_136)
                                value_137 = local_t2p_l196_c7afb23433_133
                                value_138 = _Cell(value_137)
                                _stmt_stack[-1].append(value_138)
                                value_139 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_136, value_138)
                                _stmt_stack[-1].append(value_139)
                                local_t2p_l197_205f8a75d2_139 = value_139
                                _roots.scopes[-1].append(local_t2p_l197_205f8a75d2_139)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_141 = local_t2p_l197_205f8a75d2_139
                            value_142 = _Cell(value_141)
                            _stmt_stack[-1].append(value_142)
                            value_143 = local_t2p_l195_c327a541d6_126
                            value_144 = _Cell(value_143)
                            _stmt_stack[-1].append(value_144)
                            value_145 = local_t2p_l196_c7afb23433_133
                            value_146 = _Cell(value_145)
                            _stmt_stack[-1].append(value_146)
                            with _roots.heap.scope_context:
                                try:
                                    value_147 = _Vector([], 0)
                                    local_t2p_l198_da5bf2b888_147 = _roots.bind(_Cell(value_147))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_149 = _roots.keep(local_t2p_l198_da5bf2b888_147)
                                value_150 = value_149
                            value_151 = _Cell(value_150)
                            _stmt_stack[-1].append(value_151)
                            value_152 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_142, value_144, value_146, value_151)
                            _stmt_stack[-1].append(value_152)
                            value_153 = value_152
                        value_154 = _Cell(value_153)
                        _stmt_stack[-1].append(value_154)
                        value_155 = unit_de618a50001c.fn_t2p_rt_core_ts_jsForOfStart_282654____0e673d8674(state, value_154)
                        _stmt_stack[-1].append(value_155)
                        local_t2p_l199_7c77063e68_155 = _roots.bind(_Cell(value_155))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_157 = local_t2p_l199_7c77063e68_155.get()
                        _stmt_stack[-1].append(value_157)
                        value_158 = _Cell(value_157)
                        _stmt_stack[-1].append(value_158)
                        value_159 = _Cell(0.0)
                        _stmt_stack[-1].append(value_159)
                        value_160 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_158, value_159)
                        local_t2p_l200_41909c15b8_160 = value_160
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_162 = None
                        try:
                            try:
                                with _roots.heap.statement_context:
                                    while True:
                                        try:
                                            value_164 = local_t2p_l200_41909c15b8_160
                                            value_165 = value_164 >= 0.0
                                            value_166 = value_165
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        if not value_166:
                                            break
                                        try:
                                            def value_167():
                                                nonlocal local_t2p_l200_41909c15b8_160
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_168 = local_t2p_l199_7c77063e68_155.get()
                                                        _stmt_stack[-1].append(value_168)
                                                        value_169 = _Cell(value_168)
                                                        _stmt_stack[-1].append(value_169)
                                                        value_170 = local_t2p_l200_41909c15b8_160
                                                        value_171 = _Cell(value_170)
                                                        _stmt_stack[-1].append(value_171)
                                                        value_172 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForOfAt_287495____d78341d09b(state, value_169, value_171)
                                                        _stmt_stack[-1].append(value_172)
                                                        local_t2p_l201_6cec617665_172 = value_172
                                                        _roots.scopes[-1].append(local_t2p_l201_6cec617665_172)
                                                    with _roots.heap.statement_context:
                                                        value_174 = _Cell("id")
                                                        _stmt_stack[-1].append(value_174)
                                                        value_175 = _Cell(False)
                                                        _stmt_stack[-1].append(value_175)
                                                        value_176 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_174, value_175)
                                                        _stmt_stack[-1].append(value_176)
                                                        local_t2p_l202_29620d5fd4_176 = value_176
                                                        _roots.scopes[-1].append(local_t2p_l202_29620d5fd4_176)
                                                    with _roots.heap.statement_context:
                                                        value_178 = local_t2p_l202_29620d5fd4_176
                                                        value_179 = _Cell(value_178)
                                                        _stmt_stack[-1].append(value_179)
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                with _roots.heap.scope_context:
                                                                    with _roots.heap.statement_context:
                                                                        value_180 = local_t2p_l182_cadb927072_3.get()
                                                                        _stmt_stack[-1].append(value_180)
                                                                        value_181 = _Cell(value_180)
                                                                        _stmt_stack[-1].append(value_181)
                                                                        value_182 = _Cell("metadataRegistry")
                                                                        _stmt_stack[-1].append(value_182)
                                                                        value_183 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_181, value_182)
                                                                        _stmt_stack[-1].append(value_183)
                                                                        local_t2p_l203_4e0e49947a_183 = value_183
                                                                        _roots.scopes[-1].append(local_t2p_l203_4e0e49947a_183)
                                                                    with _roots.heap.statement_context:
                                                                        value_185 = local_t2p_l203_4e0e49947a_183
                                                                        value_186 = _Cell(value_185)
                                                                        _stmt_stack[-1].append(value_186)
                                                                        value_187 = "get"
                                                                        value_188 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_187,))
                                                                        _stmt_stack[-1].append(value_188)
                                                                        value_189 = _Cell(value_188)
                                                                        _stmt_stack[-1].append(value_189)
                                                                        value_190 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_186, value_189)
                                                                        _stmt_stack[-1].append(value_190)
                                                                        local_t2p_l204_5d2babe075_190 = value_190
                                                                        _roots.scopes[-1].append(local_t2p_l204_5d2babe075_190)
                                                                    with _roots.heap.statement_context:
                                                                        value_192 = local_t2p_l203_4e0e49947a_183
                                                                        value_193 = _Cell(value_192)
                                                                        _stmt_stack[-1].append(value_193)
                                                                        value_194 = local_t2p_l204_5d2babe075_190
                                                                        value_195 = _Cell(value_194)
                                                                        _stmt_stack[-1].append(value_195)
                                                                        value_196 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_193, value_195)
                                                                        _stmt_stack[-1].append(value_196)
                                                                        local_t2p_l205_1523613f66_196 = value_196
                                                                        _roots.scopes[-1].append(local_t2p_l205_1523613f66_196)
                                                                    value_198 = local_t2p_l205_1523613f66_196
                                                                    value_199 = _Cell(value_198)
                                                                    _stmt_stack[-1].append(value_199)
                                                                    value_200 = local_t2p_l203_4e0e49947a_183
                                                                    value_201 = _Cell(value_200)
                                                                    _stmt_stack[-1].append(value_201)
                                                                    value_202 = local_t2p_l204_5d2babe075_190
                                                                    value_203 = _Cell(value_202)
                                                                    _stmt_stack[-1].append(value_203)
                                                                    with _roots.heap.scope_context:
                                                                        with _roots.heap.statement_context:
                                                                            value_204 = local_t2p_l201_6cec617665_172
                                                                            value_205 = _Cell(value_204)
                                                                            _stmt_stack[-1].append(value_205)
                                                                            value_206 = 0.0
                                                                            value_207 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_206,))
                                                                            _stmt_stack[-1].append(value_207)
                                                                            value_208 = _Cell(value_207)
                                                                            _stmt_stack[-1].append(value_208)
                                                                            value_209 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_205, value_208)
                                                                            _stmt_stack[-1].append(value_209)
                                                                            value_210 = _Cell(value_209)
                                                                            _stmt_stack[-1].append(value_210)
                                                                            value_211 = _roots.keep(_Vector([value_210], 1))
                                                                            local_t2p_l206_5d7f623191_211 = _roots.bind(_Cell(value_211))
                                                                        value_213 = _roots.keep(local_t2p_l206_5d7f623191_211)
                                                                        value_214 = value_213
                                                                    value_215 = _Cell(value_214)
                                                                    _stmt_stack[-1].append(value_215)
                                                                    value_216 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_199, value_201, value_203, value_215)
                                                                    _stmt_stack[-1].append(value_216)
                                                                    value_217 = value_216
                                                                local_t2p_l207_f203ca8f52_217 = value_217
                                                                _roots.scopes[-1].append(local_t2p_l207_f203ca8f52_217)
                                                            value_219 = local_t2p_l207_f203ca8f52_217
                                                            value_220 = value_219.tag
                                                            value_221 = value_220 == 0
                                                            value_222 = value_221
                                                            if not value_221:
                                                                value_223 = local_t2p_l207_f203ca8f52_217
                                                                value_224 = value_223.tag
                                                                value_225 = value_224 == 1
                                                                value_222 = value_225
                                                            if value_222:
                                                                value_227 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                                _stmt_stack[-1].append(value_227)
                                                                value_226 = value_227
                                                            else:
                                                                value_228 = local_t2p_l207_f203ca8f52_217
                                                                value_229 = _Cell(value_228)
                                                                _stmt_stack[-1].append(value_229)
                                                                value_230 = _Cell("id")
                                                                _stmt_stack[-1].append(value_230)
                                                                value_231 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_229, value_230)
                                                                _stmt_stack[-1].append(value_231)
                                                                value_226 = value_231
                                                            value_232 = _roots.keep(value_226)
                                                        value_233 = _Cell(value_232)
                                                        _stmt_stack[-1].append(value_233)
                                                        value_234 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_179, value_233)
                                                    with _roots.heap.statement_context:
                                                        value_235 = local_t2p_l202_29620d5fd4_176
                                                        value_236 = _Cell(value_235)
                                                        _stmt_stack[-1].append(value_236)
                                                        value_237 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_236)
                                                        _stmt_stack[-1].append(value_237)
                                                        value_238 = _Cell(value_237)
                                                        _stmt_stack[-1].append(value_238)
                                                        value_239 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_238)
                                                        if value_239:
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.statement_context:
                                                                    value_240 = _Cell("existing")
                                                                    _stmt_stack[-1].append(value_240)
                                                                    value_241 = _Cell(False)
                                                                    _stmt_stack[-1].append(value_241)
                                                                    value_242 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_240, value_241)
                                                                    _stmt_stack[-1].append(value_242)
                                                                    local_t2p_l208_22c452a454_242 = value_242
                                                                    _roots.scopes[-1].append(local_t2p_l208_22c452a454_242)
                                                                with _roots.heap.statement_context:
                                                                    value_244 = local_t2p_l208_22c452a454_242
                                                                    value_245 = _Cell(value_244)
                                                                    _stmt_stack[-1].append(value_245)
                                                                    with _roots.heap.scope_context:
                                                                        with _roots.heap.statement_context:
                                                                            value_246 = local_t2p_l185_cf50a3ed13_12.get()
                                                                            _stmt_stack[-1].append(value_246)
                                                                            value_247 = _Cell(value_246)
                                                                            _stmt_stack[-1].append(value_247)
                                                                            value_248 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_247)
                                                                            _stmt_stack[-1].append(value_248)
                                                                            local_t2p_l209_724b6680cc_248 = value_248
                                                                            _roots.scopes[-1].append(local_t2p_l209_724b6680cc_248)
                                                                        with _roots.heap.statement_context:
                                                                            value_250 = local_t2p_l209_724b6680cc_248
                                                                            value_251 = _Cell(value_250)
                                                                            _stmt_stack[-1].append(value_251)
                                                                            value_252 = "get"
                                                                            value_253 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_252,))
                                                                            _stmt_stack[-1].append(value_253)
                                                                            value_254 = _Cell(value_253)
                                                                            _stmt_stack[-1].append(value_254)
                                                                            value_255 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_251, value_254)
                                                                            _stmt_stack[-1].append(value_255)
                                                                            local_t2p_l210_0f00f135c2_255 = value_255
                                                                            _roots.scopes[-1].append(local_t2p_l210_0f00f135c2_255)
                                                                        with _roots.heap.statement_context:
                                                                            value_257 = local_t2p_l209_724b6680cc_248
                                                                            value_258 = _Cell(value_257)
                                                                            _stmt_stack[-1].append(value_258)
                                                                            value_259 = local_t2p_l210_0f00f135c2_255
                                                                            value_260 = _Cell(value_259)
                                                                            _stmt_stack[-1].append(value_260)
                                                                            value_261 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_258, value_260)
                                                                            _stmt_stack[-1].append(value_261)
                                                                            local_t2p_l211_804722c2e7_261 = value_261
                                                                            _roots.scopes[-1].append(local_t2p_l211_804722c2e7_261)
                                                                        value_263 = local_t2p_l211_804722c2e7_261
                                                                        value_264 = _Cell(value_263)
                                                                        _stmt_stack[-1].append(value_264)
                                                                        value_265 = local_t2p_l209_724b6680cc_248
                                                                        value_266 = _Cell(value_265)
                                                                        _stmt_stack[-1].append(value_266)
                                                                        value_267 = local_t2p_l210_0f00f135c2_255
                                                                        value_268 = _Cell(value_267)
                                                                        _stmt_stack[-1].append(value_268)
                                                                        with _roots.heap.scope_context:
                                                                            with _roots.heap.statement_context:
                                                                                value_269 = local_t2p_l202_29620d5fd4_176
                                                                                value_270 = _Cell(value_269)
                                                                                _stmt_stack[-1].append(value_270)
                                                                                value_271 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_270)
                                                                                _stmt_stack[-1].append(value_271)
                                                                                value_272 = _Cell(value_271)
                                                                                _stmt_stack[-1].append(value_272)
                                                                                value_273 = _roots.keep(_Vector([value_272], 1))
                                                                                local_t2p_l212_c44a312e45_273 = _roots.bind(_Cell(value_273))
                                                                            value_275 = _roots.keep(local_t2p_l212_c44a312e45_273)
                                                                            value_276 = value_275
                                                                        value_277 = _Cell(value_276)
                                                                        _stmt_stack[-1].append(value_277)
                                                                        value_278 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_264, value_266, value_268, value_277)
                                                                        _stmt_stack[-1].append(value_278)
                                                                        value_279 = value_278
                                                                    value_280 = _Cell(value_279)
                                                                    _stmt_stack[-1].append(value_280)
                                                                    value_281 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_245, value_280)
                                                                with _roots.heap.statement_context:
                                                                    with _roots.heap.scope_context:
                                                                        with _roots.heap.statement_context:
                                                                            value_282 = local_t2p_l208_22c452a454_242
                                                                            value_283 = _Cell(value_282)
                                                                            _stmt_stack[-1].append(value_283)
                                                                            value_284 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_283)
                                                                            _stmt_stack[-1].append(value_284)
                                                                            local_t2p_l213_82c75efeee_284 = value_284
                                                                            _roots.scopes[-1].append(local_t2p_l213_82c75efeee_284)
                                                                        value_286 = local_t2p_l213_82c75efeee_284
                                                                        value_287 = _Cell(value_286)
                                                                        _stmt_stack[-1].append(value_287)
                                                                        value_288 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_287)
                                                                        if value_288:
                                                                            value_290 = local_t2p_l208_22c452a454_242
                                                                            value_291 = _Cell(value_290)
                                                                            _stmt_stack[-1].append(value_291)
                                                                            value_292 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_291)
                                                                            _stmt_stack[-1].append(value_292)
                                                                            value_293 = _Cell(value_292)
                                                                            _stmt_stack[-1].append(value_293)
                                                                            value_294 = local_t2p_l201_6cec617665_172
                                                                            value_295 = _Cell(value_294)
                                                                            _stmt_stack[-1].append(value_295)
                                                                            value_296 = 0.0
                                                                            value_297 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_296,))
                                                                            _stmt_stack[-1].append(value_297)
                                                                            value_298 = _Cell(value_297)
                                                                            _stmt_stack[-1].append(value_298)
                                                                            value_299 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_295, value_298)
                                                                            _stmt_stack[-1].append(value_299)
                                                                            value_300 = _Cell(value_299)
                                                                            _stmt_stack[-1].append(value_300)
                                                                            value_301 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_293, value_300)
                                                                            value_302 = not (value_301)
                                                                            value_303 = value_302
                                                                            value_304 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_303,))
                                                                            _stmt_stack[-1].append(value_304)
                                                                            value_289 = value_304
                                                                        else:
                                                                            value_305 = local_t2p_l213_82c75efeee_284
                                                                            value_289 = value_305
                                                                        value_306 = _roots.keep(value_289)
                                                                    value_307 = _Cell(value_306)
                                                                    _stmt_stack[-1].append(value_307)
                                                                    value_308 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_307)
                                                                    if value_308:
                                                                        with _roots.heap.statement_context:
                                                                            value_309 = _Cell("Error")
                                                                            _stmt_stack[-1].append(value_309)
                                                                            value_310 = _Cell(True)
                                                                            _stmt_stack[-1].append(value_310)
                                                                            value_311 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_309, value_310)
                                                                            _stmt_stack[-1].append(value_311)
                                                                            value_312 = _Cell(value_311)
                                                                            _stmt_stack[-1].append(value_312)
                                                                            with _roots.heap.scope_context:
                                                                                with _roots.heap.statement_context:
                                                                                    value_313 = "Duplicate schema id \""
                                                                                    value_314 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_313,))
                                                                                    _stmt_stack[-1].append(value_314)
                                                                                    value_315 = _Cell(value_314)
                                                                                    _stmt_stack[-1].append(value_315)
                                                                                    value_316 = local_t2p_l202_29620d5fd4_176
                                                                                    value_317 = _Cell(value_316)
                                                                                    _stmt_stack[-1].append(value_317)
                                                                                    value_318 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_317)
                                                                                    _stmt_stack[-1].append(value_318)
                                                                                    value_319 = _Cell(value_318)
                                                                                    _stmt_stack[-1].append(value_319)
                                                                                    value_320 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_319)
                                                                                    _stmt_stack[-1].append(value_320)
                                                                                    value_321 = _Cell(value_320)
                                                                                    _stmt_stack[-1].append(value_321)
                                                                                    value_322 = "\" detected during JSON Schema conversion. Two different schemas cannot share the same id when converted together."
                                                                                    value_323 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_322,))
                                                                                    _stmt_stack[-1].append(value_323)
                                                                                    value_324 = _Cell(value_323)
                                                                                    _stmt_stack[-1].append(value_324)
                                                                                    value_325 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_321, value_324)
                                                                                    _stmt_stack[-1].append(value_325)
                                                                                    value_326 = _Cell(value_325)
                                                                                    _stmt_stack[-1].append(value_326)
                                                                                    value_327 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_315, value_326)
                                                                                    _stmt_stack[-1].append(value_327)
                                                                                    value_328 = _Cell(value_327)
                                                                                    _stmt_stack[-1].append(value_328)
                                                                                    value_329 = _roots.keep(_Vector([value_328], 1))
                                                                                    local_t2p_l214_0cab2ba1c0_329 = _roots.bind(_Cell(value_329))
                                                                                value_331 = _roots.keep(local_t2p_l214_0cab2ba1c0_329)
                                                                                value_332 = value_331
                                                                            value_333 = _Cell(value_332)
                                                                            _stmt_stack[-1].append(value_333)
                                                                            value_334 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2(state, value_312, value_333)
                                                                            _stmt_stack[-1].append(value_334)
                                                                            raise _Thrown("_exception_e18b50ad06c684", value_334, True)
                                                                    else:
                                                                        pass
                                                                with _roots.heap.statement_context:
                                                                    with _roots.heap.scope_context:
                                                                        with _roots.heap.statement_context:
                                                                            value_335 = local_t2p_l185_cf50a3ed13_12.get()
                                                                            _stmt_stack[-1].append(value_335)
                                                                            value_336 = _Cell(value_335)
                                                                            _stmt_stack[-1].append(value_336)
                                                                            value_337 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_336)
                                                                            _stmt_stack[-1].append(value_337)
                                                                            local_t2p_l215_d22d0faa12_337 = value_337
                                                                            _roots.scopes[-1].append(local_t2p_l215_d22d0faa12_337)
                                                                        with _roots.heap.statement_context:
                                                                            value_339 = local_t2p_l215_d22d0faa12_337
                                                                            value_340 = _Cell(value_339)
                                                                            _stmt_stack[-1].append(value_340)
                                                                            value_341 = "set"
                                                                            value_342 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_341,))
                                                                            _stmt_stack[-1].append(value_342)
                                                                            value_343 = _Cell(value_342)
                                                                            _stmt_stack[-1].append(value_343)
                                                                            value_344 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_340, value_343)
                                                                            _stmt_stack[-1].append(value_344)
                                                                            local_t2p_l216_8c17a7d239_344 = value_344
                                                                            _roots.scopes[-1].append(local_t2p_l216_8c17a7d239_344)
                                                                        with _roots.heap.statement_context:
                                                                            value_346 = local_t2p_l215_d22d0faa12_337
                                                                            value_347 = _Cell(value_346)
                                                                            _stmt_stack[-1].append(value_347)
                                                                            value_348 = local_t2p_l216_8c17a7d239_344
                                                                            value_349 = _Cell(value_348)
                                                                            _stmt_stack[-1].append(value_349)
                                                                            value_350 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_347, value_349)
                                                                            _stmt_stack[-1].append(value_350)
                                                                            local_t2p_l217_b4ca42f6f8_350 = value_350
                                                                            _roots.scopes[-1].append(local_t2p_l217_b4ca42f6f8_350)
                                                                        value_352 = local_t2p_l217_b4ca42f6f8_350
                                                                        value_353 = _Cell(value_352)
                                                                        _stmt_stack[-1].append(value_353)
                                                                        value_354 = local_t2p_l215_d22d0faa12_337
                                                                        value_355 = _Cell(value_354)
                                                                        _stmt_stack[-1].append(value_355)
                                                                        value_356 = local_t2p_l216_8c17a7d239_344
                                                                        value_357 = _Cell(value_356)
                                                                        _stmt_stack[-1].append(value_357)
                                                                        with _roots.heap.scope_context:
                                                                            with _roots.heap.statement_context:
                                                                                value_358 = local_t2p_l202_29620d5fd4_176
                                                                                value_359 = _Cell(value_358)
                                                                                _stmt_stack[-1].append(value_359)
                                                                                value_360 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_359)
                                                                                _stmt_stack[-1].append(value_360)
                                                                                value_361 = _Cell(value_360)
                                                                                _stmt_stack[-1].append(value_361)
                                                                                value_362 = local_t2p_l201_6cec617665_172
                                                                                value_363 = _Cell(value_362)
                                                                                _stmt_stack[-1].append(value_363)
                                                                                value_364 = 0.0
                                                                                value_365 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_364,))
                                                                                _stmt_stack[-1].append(value_365)
                                                                                value_366 = _Cell(value_365)
                                                                                _stmt_stack[-1].append(value_366)
                                                                                value_367 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_363, value_366)
                                                                                _stmt_stack[-1].append(value_367)
                                                                                value_368 = _Cell(value_367)
                                                                                _stmt_stack[-1].append(value_368)
                                                                                value_369 = _roots.keep(_Vector([value_361, value_368], 2))
                                                                                local_t2p_l218_d0778f7314_369 = _roots.bind(_Cell(value_369))
                                                                            value_371 = _roots.keep(local_t2p_l218_d0778f7314_369)
                                                                            value_372 = value_371
                                                                        value_373 = _Cell(value_372)
                                                                        _stmt_stack[-1].append(value_373)
                                                                        value_374 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_353, value_355, value_357, value_373)
                                                                        _stmt_stack[-1].append(value_374)
                                                                        value_375 = value_374
                                                        else:
                                                            pass
                                            value_167()
                                        except _Continue:
                                            pass
                                        except _Break:
                                            break
                                        try:
                                            def value_376():
                                                nonlocal local_t2p_l200_41909c15b8_160
                                                _stmt_stack.append([])
                                                try:
                                                    value_377 = local_t2p_l199_7c77063e68_155.get()
                                                    _stmt_stack[-1].append(value_377)
                                                    value_378 = _Cell(value_377)
                                                    _stmt_stack[-1].append(value_378)
                                                    value_379 = local_t2p_l200_41909c15b8_160
                                                    value_380 = value_379 + 1.0
                                                    value_381 = _Cell(value_380)
                                                    _stmt_stack[-1].append(value_381)
                                                    value_382 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_378, value_381)
                                                    local_t2p_l200_41909c15b8_160 = value_382
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_376()
                                        except _Continue:
                                            continue
                                        except _Break:
                                            break
                            except _Thrown as value_163:
                                if value_163.type_key == "_exception_e18b50ad06c684":
                                    with _roots.heap.scope_context:
                                        local_t2p_l219_02df5149c4_382 = _roots.bind(_Cell(value_163.value))
                                        with _roots.heap.statement_context:
                                            value_384 = None
                                            try:
                                                try:
                                                    def value_386():
                                                        nonlocal local_t2p_l200_41909c15b8_160
                                                        with _roots.heap.statement_context:
                                                            value_387 = local_t2p_l199_7c77063e68_155.get()
                                                            _stmt_stack[-1].append(value_387)
                                                            value_388 = _Cell(value_387)
                                                            _stmt_stack[-1].append(value_388)
                                                            value_389 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForOfClose_285116____88fcd48c70(state, value_388)
                                                    value_386()
                                                except _Thrown as value_385:
                                                    if value_385.type_key == "_exception_e18b50ad06c684":
                                                        with _roots.heap.scope_context:
                                                            local_t2p_l220_e44eb8cb0e_389 = _roots.bind(_Cell(value_385.value))
                                                    else:
                                                        raise
                                            except BaseException as value_385:
                                                value_384 = value_385
                                            if not isinstance(value_384, (_Exit, _Abort)):
                                                try:
                                                    with _Unwinding(state, value_384):
                                                        pass
                                                except BaseException as value_385:
                                                    value_384 = value_385
                                            if value_384 is not None:
                                                raise value_384
                                        _stmt_stack.append([])
                                        try:
                                            value_391 = local_t2p_l219_02df5149c4_382.get()
                                            _stmt_stack[-1].append(value_391)
                                            raise _Thrown("_exception_e18b50ad06c684", value_391, True)
                                        except (_Return, _Thrown) as _stmt_error:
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
                        except BaseException as value_163:
                            value_162 = value_163
                        if not isinstance(value_162, (_Exit, _Abort)):
                            try:
                                with _Unwinding(state, value_162):
                                    _stmt_stack.append([])
                                    try:
                                        value_392 = local_t2p_l199_7c77063e68_155.get()
                                        _stmt_stack[-1].append(value_392)
                                        value_393 = _Cell(value_392)
                                        _stmt_stack[-1].append(value_393)
                                        value_394 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForOfClose_285116____88fcd48c70(state, value_393)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                            except BaseException as value_163:
                                value_162 = value_163
                        if value_162 is not None:
                            raise value_162
            _stmt_stack.append([])
            try:
                value_395 = local_t2p_l186_9ff616a9ae_16
                value_396 = _Cell(value_395)
                _stmt_stack[-1].append(value_396)
                value_397 = _Cell("makeURI")
                _stmt_stack[-1].append(value_397)
                value_398 = _Cell(1.0)
                _stmt_stack[-1].append(value_398)
                value_399 = _Cell("(entry) => {\n        // comparing the seen objects because sometimes multiple schemas map to the same seen object. e.g. lazy\n        // external is configured\n        const defsSegment = ctx.target === \"draft-2020-12\" ? \"$defs\" : \"definitions\";\n        if (ctx.external) {\n            const externalId = ctx.external.registry.get(entry[0])?.id; // ?? \"__shared\";// `__schema${ctx.counter++}`;\n            // check if schema is in the external registry\n            const uriGenerator = ctx.external.uri ?? ((id) => id);\n            if (externalId) {\n                return { ref: uriGenerator(externalId) };\n            }\n            // otherwise, add to __shared\n            const id = entry[1].defId ?? entry[1].schema.id ?? `schema${ctx.counter++}`;\n            entry[1].defId = id; // set defId so it will be reused if needed\n            return { defId: id, ref: `${uriGenerator(\"__shared\")}#/${defsSegment}/${encodeJSONPointerSegment(id)}` };\n        }\n        const uriPrefix = `#`;\n        const defUriPrefix = `${uriPrefix}/${defsSegment}/`;\n        // an id-less root has nowhere to be extracted to, so it stays inline and self-references as `#`\n        if (entry[1] === root && !entry[1].schema.id) {\n            return { ref: uriPrefix };\n        }\n        // self-contained schema\n        const defId = entry[1].schema.id ?? `__schema${ctx.counter++}`;\n        return { defId, ref: defUriPrefix + encodeJSONPointerSegment(defId) };\n    }")
                _stmt_stack[-1].append(value_399)
                value_400 = _Cell(False)
                _stmt_stack[-1].append(value_400)
                value_401 = _Cell(True)
                _stmt_stack[-1].append(value_401)
                value_402 = local_t2p_l182_cadb927072_3.get()
                _stmt_stack[-1].append(value_402)
                value_403 = _Cell(value_402)
                _stmt_stack[-1].append(value_403)
                value_404 = local_t2p_l184_b59a86a168_8
                value_405 = _Cell(value_404)
                _stmt_stack[-1].append(value_405)
                def value_406(capture0, capture1):
                    def invoke(argument2, argument3, argument4, argument5):
                        return unit_32323df03657.fn____npm_cache_packages_e149b34141797f1bdf_938f09747a(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                    def clone():
                        value_407 = capture0.get()
                        value_408 = _storage._copy_e18b50ad06c684(value_407, True)
                        value_409 = _Cell(value_408)
                        value_410 = capture1.get()
                        value_411 = _Cell(value_410)
                        return value_406(value_409, value_411)
                    return _Function(unit_32323df03657.fn____npm_cache_packages_e149b34141797f1bdf_938f09747a, invoke, clone, state._function_code(unit_32323df03657.fn____npm_cache_packages_e149b34141797f1bdf_938f09747a), (state, capture0, capture1,))
                value_412 = _roots.keep(value_406(value_403, value_405))
                value_413 = _Cell(value_412)
                _stmt_stack[-1].append(value_413)
                value_414 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_397, value_398, value_399, value_400, value_401, value_413)
                _stmt_stack[-1].append(value_414)
                value_415 = _Cell(value_414)
                _stmt_stack[-1].append(value_415)
                value_416 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_396, value_415)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_417 = local_t2p_l187_a8ac76b31e_20.get()
                _stmt_stack[-1].append(value_417)
                value_418 = _Cell(value_417)
                _stmt_stack[-1].append(value_418)
                value_419 = _Cell("extractToDef")
                _stmt_stack[-1].append(value_419)
                value_420 = _Cell(1.0)
                _stmt_stack[-1].append(value_420)
                value_421 = _Cell("(entry) => {\n        // if the schema is already a reference, do not extract it\n        if (entry[1].schema.$ref) {\n            return;\n        }\n        const seen = entry[1];\n        const { ref, defId } = makeURI(entry);\n        seen.def = { ...seen.schema };\n        // defId won't be set if the schema is a reference to an external schema or if the schema is the root schema\n        if (defId)\n            seen.defId = defId;\n        // wipe away all properties except $ref\n        const schema = seen.schema;\n        for (const key in schema) {\n            delete schema[key];\n        }\n        schema.$ref = ref;\n    }")
                _stmt_stack[-1].append(value_421)
                value_422 = _Cell(False)
                _stmt_stack[-1].append(value_422)
                value_423 = _Cell(True)
                _stmt_stack[-1].append(value_423)
                value_424 = local_t2p_l186_9ff616a9ae_16
                value_425 = _Cell(value_424)
                _stmt_stack[-1].append(value_425)
                def value_426(capture0):
                    def invoke(argument1, argument2, argument3, argument4):
                        return unit_3a82fba7b74a.fn____npm_cache_packages_e149b34141797f1bdf_b701f33b57(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                    def clone():
                        value_427 = capture0.get()
                        value_428 = _Cell(value_427)
                        return value_426(value_428)
                    return _Function(unit_3a82fba7b74a.fn____npm_cache_packages_e149b34141797f1bdf_b701f33b57, invoke, clone, state._function_code(unit_3a82fba7b74a.fn____npm_cache_packages_e149b34141797f1bdf_b701f33b57), (state, capture0,))
                value_429 = _roots.keep(value_426(value_425))
                value_430 = _Cell(value_429)
                _stmt_stack[-1].append(value_430)
                value_431 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_419, value_420, value_421, value_422, value_423, value_430)
                _stmt_stack[-1].append(value_431)
                value_432 = _Cell(value_431)
                _stmt_stack[-1].append(value_432)
                value_433 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_418, value_432)
            except (_Return, _Thrown) as _stmt_error:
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
                value_434 = local_t2p_l182_cadb927072_3.get()
                _stmt_stack[-1].append(value_434)
                value_435 = _Cell(value_434)
                _stmt_stack[-1].append(value_435)
                value_436 = _Cell("cycles")
                _stmt_stack[-1].append(value_436)
                value_437 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_435, value_436)
                _stmt_stack[-1].append(value_437)
                value_438 = _Cell(value_437)
                _stmt_stack[-1].append(value_438)
                value_439 = "throw"
                value_440 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_439,))
                _stmt_stack[-1].append(value_440)
                value_441 = _Cell(value_440)
                _stmt_stack[-1].append(value_441)
                value_442 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_438, value_441)
                value_443 = value_442
                value_444 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_443,))
                _stmt_stack[-1].append(value_444)
                value_445 = _Cell(value_444)
                _stmt_stack[-1].append(value_445)
                value_446 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_445)
                if value_446:
                    with _roots.heap.statement_context:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_447 = local_t2p_l182_cadb927072_3.get()
                                        _stmt_stack[-1].append(value_447)
                                        value_448 = _Cell(value_447)
                                        _stmt_stack[-1].append(value_448)
                                        value_449 = _Cell("seen")
                                        _stmt_stack[-1].append(value_449)
                                        value_450 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_448, value_449)
                                        _stmt_stack[-1].append(value_450)
                                        local_t2p_l221_d6c300ab65_450 = value_450
                                        _roots.scopes[-1].append(local_t2p_l221_d6c300ab65_450)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_452 = local_t2p_l221_d6c300ab65_450
                                        value_453 = _Cell(value_452)
                                        _stmt_stack[-1].append(value_453)
                                        value_454 = "entries"
                                        value_455 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_454,))
                                        _stmt_stack[-1].append(value_455)
                                        value_456 = _Cell(value_455)
                                        _stmt_stack[-1].append(value_456)
                                        value_457 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_453, value_456)
                                        _stmt_stack[-1].append(value_457)
                                        local_t2p_l222_6f0d581dde_457 = value_457
                                        _roots.scopes[-1].append(local_t2p_l222_6f0d581dde_457)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_459 = local_t2p_l221_d6c300ab65_450
                                        value_460 = _Cell(value_459)
                                        _stmt_stack[-1].append(value_460)
                                        value_461 = local_t2p_l222_6f0d581dde_457
                                        value_462 = _Cell(value_461)
                                        _stmt_stack[-1].append(value_462)
                                        value_463 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_460, value_462)
                                        _stmt_stack[-1].append(value_463)
                                        local_t2p_l223_5ab93ccfa9_463 = value_463
                                        _roots.scopes[-1].append(local_t2p_l223_5ab93ccfa9_463)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_465 = local_t2p_l223_5ab93ccfa9_463
                                    value_466 = _Cell(value_465)
                                    _stmt_stack[-1].append(value_466)
                                    value_467 = local_t2p_l221_d6c300ab65_450
                                    value_468 = _Cell(value_467)
                                    _stmt_stack[-1].append(value_468)
                                    value_469 = local_t2p_l222_6f0d581dde_457
                                    value_470 = _Cell(value_469)
                                    _stmt_stack[-1].append(value_470)
                                    with _roots.heap.scope_context:
                                        try:
                                            value_471 = _Vector([], 0)
                                            local_t2p_l224_cf6aece5de_471 = _roots.bind(_Cell(value_471))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_473 = _roots.keep(local_t2p_l224_cf6aece5de_471)
                                        value_474 = value_473
                                    value_475 = _Cell(value_474)
                                    _stmt_stack[-1].append(value_475)
                                    value_476 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_466, value_468, value_470, value_475)
                                    _stmt_stack[-1].append(value_476)
                                    value_477 = value_476
                                value_478 = _Cell(value_477)
                                _stmt_stack[-1].append(value_478)
                                value_479 = unit_de618a50001c.fn_t2p_rt_core_ts_jsForOfStart_282654____0e673d8674(state, value_478)
                                _stmt_stack[-1].append(value_479)
                                local_t2p_l225_a8efe57cb0_479 = _roots.bind(_Cell(value_479))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_481 = local_t2p_l225_a8efe57cb0_479.get()
                                _stmt_stack[-1].append(value_481)
                                value_482 = _Cell(value_481)
                                _stmt_stack[-1].append(value_482)
                                value_483 = _Cell(0.0)
                                _stmt_stack[-1].append(value_483)
                                value_484 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_482, value_483)
                                local_t2p_l226_6c9e9c148d_484 = value_484
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_486 = None
                                try:
                                    try:
                                        def value_488():
                                            nonlocal local_t2p_l226_6c9e9c148d_484
                                            with _roots.heap.statement_context:
                                                while True:
                                                    try:
                                                        value_489 = local_t2p_l226_6c9e9c148d_484
                                                        value_490 = value_489 >= 0.0
                                                        value_491 = value_490
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    if not value_491:
                                                        break
                                                    try:
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_492 = local_t2p_l225_a8efe57cb0_479.get()
                                                                _stmt_stack[-1].append(value_492)
                                                                value_493 = _Cell(value_492)
                                                                _stmt_stack[-1].append(value_493)
                                                                value_494 = local_t2p_l226_6c9e9c148d_484
                                                                value_495 = _Cell(value_494)
                                                                _stmt_stack[-1].append(value_495)
                                                                value_496 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForOfAt_287495____d78341d09b(state, value_493, value_495)
                                                                _stmt_stack[-1].append(value_496)
                                                                local_t2p_l227_2d4d13c241_496 = value_496
                                                                _roots.scopes[-1].append(local_t2p_l227_2d4d13c241_496)
                                                            with _roots.heap.statement_context:
                                                                value_498 = _Cell("seen")
                                                                _stmt_stack[-1].append(value_498)
                                                                value_499 = _Cell(False)
                                                                _stmt_stack[-1].append(value_499)
                                                                value_500 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_498, value_499)
                                                                _stmt_stack[-1].append(value_500)
                                                                local_t2p_l228_6a7fb1bc94_500 = value_500
                                                                _roots.scopes[-1].append(local_t2p_l228_6a7fb1bc94_500)
                                                            with _roots.heap.statement_context:
                                                                value_502 = local_t2p_l228_6a7fb1bc94_500
                                                                value_503 = _Cell(value_502)
                                                                _stmt_stack[-1].append(value_503)
                                                                value_504 = local_t2p_l227_2d4d13c241_496
                                                                value_505 = _Cell(value_504)
                                                                _stmt_stack[-1].append(value_505)
                                                                value_506 = 1.0
                                                                value_507 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_506,))
                                                                _stmt_stack[-1].append(value_507)
                                                                value_508 = _Cell(value_507)
                                                                _stmt_stack[-1].append(value_508)
                                                                value_509 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_505, value_508)
                                                                _stmt_stack[-1].append(value_509)
                                                                value_510 = _Cell(value_509)
                                                                _stmt_stack[-1].append(value_510)
                                                                value_511 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_503, value_510)
                                                            with _roots.heap.statement_context:
                                                                value_512 = local_t2p_l228_6a7fb1bc94_500
                                                                value_513 = _Cell(value_512)
                                                                _stmt_stack[-1].append(value_513)
                                                                value_514 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_513)
                                                                _stmt_stack[-1].append(value_514)
                                                                value_515 = _Cell(value_514)
                                                                _stmt_stack[-1].append(value_515)
                                                                value_516 = _Cell("cycle")
                                                                _stmt_stack[-1].append(value_516)
                                                                value_517 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_515, value_516)
                                                                _stmt_stack[-1].append(value_517)
                                                                value_518 = _Cell(value_517)
                                                                _stmt_stack[-1].append(value_518)
                                                                value_519 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_518)
                                                                if value_519:
                                                                    with _roots.heap.statement_context:
                                                                        value_520 = _Cell("Error")
                                                                        _stmt_stack[-1].append(value_520)
                                                                        value_521 = _Cell(True)
                                                                        _stmt_stack[-1].append(value_521)
                                                                        value_522 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_520, value_521)
                                                                        _stmt_stack[-1].append(value_522)
                                                                        value_523 = _Cell(value_522)
                                                                        _stmt_stack[-1].append(value_523)
                                                                        with _roots.heap.scope_context:
                                                                            with _roots.heap.statement_context:
                                                                                value_524 = "Cycle detected: "
                                                                                value_525 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_524,))
                                                                                _stmt_stack[-1].append(value_525)
                                                                                value_526 = _Cell(value_525)
                                                                                _stmt_stack[-1].append(value_526)
                                                                                value_527 = "#/"
                                                                                value_528 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_527,))
                                                                                _stmt_stack[-1].append(value_528)
                                                                                value_529 = _Cell(value_528)
                                                                                _stmt_stack[-1].append(value_529)
                                                                                with _roots.heap.scope_context:
                                                                                    with _roots.heap.statement_context:
                                                                                        value_530 = local_t2p_l228_6a7fb1bc94_500
                                                                                        value_531 = _Cell(value_530)
                                                                                        _stmt_stack[-1].append(value_531)
                                                                                        value_532 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_531)
                                                                                        _stmt_stack[-1].append(value_532)
                                                                                        value_533 = _Cell(value_532)
                                                                                        _stmt_stack[-1].append(value_533)
                                                                                        value_534 = _Cell("cycle")
                                                                                        _stmt_stack[-1].append(value_534)
                                                                                        value_535 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_533, value_534)
                                                                                        _stmt_stack[-1].append(value_535)
                                                                                        local_t2p_l229_5aaa784563_535 = _roots.bind(_Cell(value_535))
                                                                                    value_537 = local_t2p_l229_5aaa784563_535.get()
                                                                                    _stmt_stack[-1].append(value_537)
                                                                                    value_538 = value_537.tag
                                                                                    value_539 = value_538 == 0
                                                                                    value_540 = value_539
                                                                                    if not value_539:
                                                                                        value_541 = local_t2p_l229_5aaa784563_535.get()
                                                                                        _stmt_stack[-1].append(value_541)
                                                                                        value_542 = value_541.tag
                                                                                        value_543 = value_542 == 1
                                                                                        value_540 = value_543
                                                                                    if value_540:
                                                                                        value_545 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                                                        _stmt_stack[-1].append(value_545)
                                                                                        value_544 = value_545
                                                                                    else:
                                                                                        def value_546():
                                                                                            nonlocal local_t2p_l226_6c9e9c148d_484
                                                                                            with _roots.heap.scope_context:
                                                                                                try:
                                                                                                    value_547 = local_t2p_l229_5aaa784563_535.get()
                                                                                                    local_t2p_l230_8e22a7c75d_547 = value_547
                                                                                                    _roots.scopes[-1].append(local_t2p_l230_8e22a7c75d_547)
                                                                                                finally:
                                                                                                    if _stmt_heap.tables:
                                                                                                        _stmt_heap.work += 1
                                                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                            _stmt_heap.collect()
                                                                                                with _roots.heap.statement_context:
                                                                                                    value_549 = local_t2p_l230_8e22a7c75d_547
                                                                                                    value_550 = _Cell(value_549)
                                                                                                    _stmt_stack[-1].append(value_550)
                                                                                                    value_551 = "join"
                                                                                                    value_552 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_551,))
                                                                                                    _stmt_stack[-1].append(value_552)
                                                                                                    value_553 = _Cell(value_552)
                                                                                                    _stmt_stack[-1].append(value_553)
                                                                                                    value_554 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_550, value_553)
                                                                                                    _stmt_stack[-1].append(value_554)
                                                                                                    local_t2p_l231_a364d5672e_554 = value_554
                                                                                                    _roots.scopes[-1].append(local_t2p_l231_a364d5672e_554)
                                                                                                with _roots.heap.statement_context:
                                                                                                    value_556 = local_t2p_l230_8e22a7c75d_547
                                                                                                    value_557 = _Cell(value_556)
                                                                                                    _stmt_stack[-1].append(value_557)
                                                                                                    value_558 = local_t2p_l231_a364d5672e_554
                                                                                                    value_559 = _Cell(value_558)
                                                                                                    _stmt_stack[-1].append(value_559)
                                                                                                    value_560 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_557, value_559)
                                                                                                    _stmt_stack[-1].append(value_560)
                                                                                                    local_t2p_l232_30d45adcf1_560 = value_560
                                                                                                    _roots.scopes[-1].append(local_t2p_l232_30d45adcf1_560)
                                                                                                value_562 = local_t2p_l232_30d45adcf1_560
                                                                                                value_563 = _Cell(value_562)
                                                                                                _stmt_stack[-1].append(value_563)
                                                                                                value_564 = local_t2p_l230_8e22a7c75d_547
                                                                                                value_565 = _Cell(value_564)
                                                                                                _stmt_stack[-1].append(value_565)
                                                                                                value_566 = local_t2p_l231_a364d5672e_554
                                                                                                value_567 = _Cell(value_566)
                                                                                                _stmt_stack[-1].append(value_567)
                                                                                                with _roots.heap.scope_context:
                                                                                                    try:
                                                                                                        value_568 = "/"
                                                                                                        value_569 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_568,))
                                                                                                        value_570 = _Cell(value_569)
                                                                                                        value_571 = _Vector([value_570], 1)
                                                                                                        local_t2p_l233_e0ea624ee3_571 = _roots.bind(_Cell(value_571))
                                                                                                    finally:
                                                                                                        if _stmt_heap.tables:
                                                                                                            _stmt_heap.work += 1
                                                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                                _stmt_heap.collect()
                                                                                                    value_573 = _roots.keep(local_t2p_l233_e0ea624ee3_571)
                                                                                                    value_574 = value_573
                                                                                                value_575 = _Cell(value_574)
                                                                                                _stmt_stack[-1].append(value_575)
                                                                                                value_576 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_563, value_565, value_567, value_575)
                                                                                                _stmt_stack[-1].append(value_576)
                                                                                                value_577 = value_576
                                                                                            return value_577
                                                                                        value_578 = _roots.keep(value_546())
                                                                                        value_544 = value_578
                                                                                    value_579 = _roots.keep(value_544)
                                                                                value_580 = _Cell(value_579)
                                                                                _stmt_stack[-1].append(value_580)
                                                                                value_581 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_580)
                                                                                _stmt_stack[-1].append(value_581)
                                                                                value_582 = _Cell(value_581)
                                                                                _stmt_stack[-1].append(value_582)
                                                                                value_583 = "/<root>"
                                                                                value_584 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_583,))
                                                                                _stmt_stack[-1].append(value_584)
                                                                                value_585 = _Cell(value_584)
                                                                                _stmt_stack[-1].append(value_585)
                                                                                value_586 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_582, value_585)
                                                                                _stmt_stack[-1].append(value_586)
                                                                                value_587 = _Cell(value_586)
                                                                                _stmt_stack[-1].append(value_587)
                                                                                value_588 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_529, value_587)
                                                                                _stmt_stack[-1].append(value_588)
                                                                                value_589 = _Cell(value_588)
                                                                                _stmt_stack[-1].append(value_589)
                                                                                value_590 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_526, value_589)
                                                                                _stmt_stack[-1].append(value_590)
                                                                                value_591 = _Cell(value_590)
                                                                                _stmt_stack[-1].append(value_591)
                                                                                value_592 = "\n\nSet the `cycles` parameter to `\"ref\"` to resolve cyclical schemas with defs."
                                                                                value_593 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_592,))
                                                                                _stmt_stack[-1].append(value_593)
                                                                                value_594 = _Cell(value_593)
                                                                                _stmt_stack[-1].append(value_594)
                                                                                value_595 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_591, value_594)
                                                                                _stmt_stack[-1].append(value_595)
                                                                                value_596 = _Cell(value_595)
                                                                                _stmt_stack[-1].append(value_596)
                                                                                value_597 = _roots.keep(_Vector([value_596], 1))
                                                                                local_t2p_l234_99f8724dff_597 = _roots.bind(_Cell(value_597))
                                                                            value_599 = _roots.keep(local_t2p_l234_99f8724dff_597)
                                                                            value_600 = value_599
                                                                        value_601 = _Cell(value_600)
                                                                        _stmt_stack[-1].append(value_601)
                                                                        value_602 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2(state, value_523, value_601)
                                                                        _stmt_stack[-1].append(value_602)
                                                                        raise _Thrown("_exception_e18b50ad06c684", value_602, True)
                                                                else:
                                                                    pass
                                                    except _Continue:
                                                        pass
                                                    except _Break:
                                                        break
                                                    try:
                                                        with _roots.heap.statement_context:
                                                            value_603 = local_t2p_l225_a8efe57cb0_479.get()
                                                            _stmt_stack[-1].append(value_603)
                                                            value_604 = _Cell(value_603)
                                                            _stmt_stack[-1].append(value_604)
                                                            value_605 = local_t2p_l226_6c9e9c148d_484
                                                            value_606 = value_605 + 1.0
                                                            value_607 = _Cell(value_606)
                                                            _stmt_stack[-1].append(value_607)
                                                            value_608 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_604, value_607)
                                                            local_t2p_l226_6c9e9c148d_484 = value_608
                                                    except _Continue:
                                                        continue
                                                    except _Break:
                                                        break
                                        value_488()
                                    except _Thrown as value_487:
                                        if value_487.type_key == "_exception_e18b50ad06c684":
                                            with _roots.heap.scope_context:
                                                local_t2p_l235_26c22d455c_608 = _roots.bind(_Cell(value_487.value))
                                                with _roots.heap.statement_context:
                                                    value_610 = None
                                                    try:
                                                        try:
                                                            def value_612():
                                                                nonlocal local_t2p_l226_6c9e9c148d_484
                                                                with _roots.heap.statement_context:
                                                                    value_613 = local_t2p_l225_a8efe57cb0_479.get()
                                                                    _stmt_stack[-1].append(value_613)
                                                                    value_614 = _Cell(value_613)
                                                                    _stmt_stack[-1].append(value_614)
                                                                    value_615 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForOfClose_285116____88fcd48c70(state, value_614)
                                                            value_612()
                                                        except _Thrown as value_611:
                                                            if value_611.type_key == "_exception_e18b50ad06c684":
                                                                with _roots.heap.scope_context:
                                                                    local_t2p_l236_fe30b3e5b5_615 = _roots.bind(_Cell(value_611.value))
                                                            else:
                                                                raise
                                                    except BaseException as value_611:
                                                        value_610 = value_611
                                                    if not isinstance(value_610, (_Exit, _Abort)):
                                                        try:
                                                            with _Unwinding(state, value_610):
                                                                pass
                                                        except BaseException as value_611:
                                                            value_610 = value_611
                                                    if value_610 is not None:
                                                        raise value_610
                                                _stmt_stack.append([])
                                                try:
                                                    value_617 = local_t2p_l235_26c22d455c_608.get()
                                                    _stmt_stack[-1].append(value_617)
                                                    raise _Thrown("_exception_e18b50ad06c684", value_617, True)
                                                except (_Return, _Thrown) as _stmt_error:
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
                                except BaseException as value_487:
                                    value_486 = value_487
                                if not isinstance(value_486, (_Exit, _Abort)):
                                    try:
                                        with _Unwinding(state, value_486):
                                            def value_618():
                                                nonlocal local_t2p_l226_6c9e9c148d_484
                                                _stmt_stack.append([])
                                                try:
                                                    value_619 = local_t2p_l225_a8efe57cb0_479.get()
                                                    _stmt_stack[-1].append(value_619)
                                                    value_620 = _Cell(value_619)
                                                    _stmt_stack[-1].append(value_620)
                                                    value_621 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForOfClose_285116____88fcd48c70(state, value_620)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_618()
                                    except BaseException as value_487:
                                        value_486 = value_487
                                if value_486 is not None:
                                    raise value_486
                else:
                    pass
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_622 = local_t2p_l182_cadb927072_3.get()
                                _stmt_stack[-1].append(value_622)
                                value_623 = _Cell(value_622)
                                _stmt_stack[-1].append(value_623)
                                value_624 = _Cell("seen")
                                _stmt_stack[-1].append(value_624)
                                value_625 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_623, value_624)
                                _stmt_stack[-1].append(value_625)
                                local_t2p_l237_c486ecb3d7_625 = value_625
                                _roots.scopes[-1].append(local_t2p_l237_c486ecb3d7_625)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_627 = local_t2p_l237_c486ecb3d7_625
                                value_628 = _Cell(value_627)
                                _stmt_stack[-1].append(value_628)
                                value_629 = "entries"
                                value_630 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_629,))
                                _stmt_stack[-1].append(value_630)
                                value_631 = _Cell(value_630)
                                _stmt_stack[-1].append(value_631)
                                value_632 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_628, value_631)
                                _stmt_stack[-1].append(value_632)
                                local_t2p_l238_82cc8a8f4f_632 = value_632
                                _roots.scopes[-1].append(local_t2p_l238_82cc8a8f4f_632)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_634 = local_t2p_l237_c486ecb3d7_625
                                value_635 = _Cell(value_634)
                                _stmt_stack[-1].append(value_635)
                                value_636 = local_t2p_l238_82cc8a8f4f_632
                                value_637 = _Cell(value_636)
                                _stmt_stack[-1].append(value_637)
                                value_638 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_635, value_637)
                                _stmt_stack[-1].append(value_638)
                                local_t2p_l239_4a1fc9c484_638 = value_638
                                _roots.scopes[-1].append(local_t2p_l239_4a1fc9c484_638)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_640 = local_t2p_l239_4a1fc9c484_638
                            value_641 = _Cell(value_640)
                            _stmt_stack[-1].append(value_641)
                            value_642 = local_t2p_l237_c486ecb3d7_625
                            value_643 = _Cell(value_642)
                            _stmt_stack[-1].append(value_643)
                            value_644 = local_t2p_l238_82cc8a8f4f_632
                            value_645 = _Cell(value_644)
                            _stmt_stack[-1].append(value_645)
                            with _roots.heap.scope_context:
                                try:
                                    value_646 = _Vector([], 0)
                                    local_t2p_l240_b2de68daa3_646 = _roots.bind(_Cell(value_646))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_648 = _roots.keep(local_t2p_l240_b2de68daa3_646)
                                value_649 = value_648
                            value_650 = _Cell(value_649)
                            _stmt_stack[-1].append(value_650)
                            value_651 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_641, value_643, value_645, value_650)
                            _stmt_stack[-1].append(value_651)
                            value_652 = value_651
                        value_653 = _Cell(value_652)
                        _stmt_stack[-1].append(value_653)
                        value_654 = unit_de618a50001c.fn_t2p_rt_core_ts_jsForOfStart_282654____0e673d8674(state, value_653)
                        _stmt_stack[-1].append(value_654)
                        local_t2p_l241_ea025e53d8_654 = _roots.bind(_Cell(value_654))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_656 = local_t2p_l241_ea025e53d8_654.get()
                        _stmt_stack[-1].append(value_656)
                        value_657 = _Cell(value_656)
                        _stmt_stack[-1].append(value_657)
                        value_658 = _Cell(0.0)
                        _stmt_stack[-1].append(value_658)
                        value_659 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_657, value_658)
                        local_t2p_l242_b6edf2537f_659 = value_659
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_661 = None
                        try:
                            try:
                                with _roots.heap.statement_context:
                                    while True:
                                        try:
                                            value_663 = local_t2p_l242_b6edf2537f_659
                                            value_664 = value_663 >= 0.0
                                            value_665 = value_664
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        if not value_665:
                                            break
                                        try:
                                            def value_666():
                                                nonlocal local_t2p_l242_b6edf2537f_659
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_667 = local_t2p_l241_ea025e53d8_654.get()
                                                        _stmt_stack[-1].append(value_667)
                                                        value_668 = _Cell(value_667)
                                                        _stmt_stack[-1].append(value_668)
                                                        value_669 = local_t2p_l242_b6edf2537f_659
                                                        value_670 = _Cell(value_669)
                                                        _stmt_stack[-1].append(value_670)
                                                        value_671 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForOfAt_287495____d78341d09b(state, value_668, value_670)
                                                        _stmt_stack[-1].append(value_671)
                                                        local_t2p_l243_ca8ea9adc4_671 = value_671
                                                        _roots.scopes[-1].append(local_t2p_l243_ca8ea9adc4_671)
                                                    with _roots.heap.statement_context:
                                                        value_673 = _Cell("seen")
                                                        _stmt_stack[-1].append(value_673)
                                                        value_674 = _Cell(False)
                                                        _stmt_stack[-1].append(value_674)
                                                        value_675 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_673, value_674)
                                                        _stmt_stack[-1].append(value_675)
                                                        local_t2p_l244_a1c0e986e2_675 = value_675
                                                        _roots.scopes[-1].append(local_t2p_l244_a1c0e986e2_675)
                                                    with _roots.heap.statement_context:
                                                        value_677 = _Cell("id")
                                                        _stmt_stack[-1].append(value_677)
                                                        value_678 = _Cell(False)
                                                        _stmt_stack[-1].append(value_678)
                                                        value_679 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_677, value_678)
                                                        _stmt_stack[-1].append(value_679)
                                                        local_t2p_l245_2dbae27358_679 = value_679
                                                        _roots.scopes[-1].append(local_t2p_l245_2dbae27358_679)
                                                    with _roots.heap.statement_context:
                                                        value_681 = local_t2p_l244_a1c0e986e2_675
                                                        value_682 = _Cell(value_681)
                                                        _stmt_stack[-1].append(value_682)
                                                        value_683 = local_t2p_l243_ca8ea9adc4_671
                                                        value_684 = _Cell(value_683)
                                                        _stmt_stack[-1].append(value_684)
                                                        value_685 = 1.0
                                                        value_686 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_685,))
                                                        _stmt_stack[-1].append(value_686)
                                                        value_687 = _Cell(value_686)
                                                        _stmt_stack[-1].append(value_687)
                                                        value_688 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_684, value_687)
                                                        _stmt_stack[-1].append(value_688)
                                                        value_689 = _Cell(value_688)
                                                        _stmt_stack[-1].append(value_689)
                                                        value_690 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_682, value_689)
                                                    with _roots.heap.statement_context:
                                                        value_691 = local_t2p_l183_c8ce4b4dfb_4.get()
                                                        _stmt_stack[-1].append(value_691)
                                                        value_692 = _Cell(value_691)
                                                        _stmt_stack[-1].append(value_692)
                                                        value_693 = local_t2p_l243_ca8ea9adc4_671
                                                        value_694 = _Cell(value_693)
                                                        _stmt_stack[-1].append(value_694)
                                                        value_695 = 0.0
                                                        value_696 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_695,))
                                                        _stmt_stack[-1].append(value_696)
                                                        value_697 = _Cell(value_696)
                                                        _stmt_stack[-1].append(value_697)
                                                        value_698 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_694, value_697)
                                                        _stmt_stack[-1].append(value_698)
                                                        value_699 = _Cell(value_698)
                                                        _stmt_stack[-1].append(value_699)
                                                        value_700 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_692, value_699)
                                                        value_701 = value_700
                                                        value_702 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_701,))
                                                        _stmt_stack[-1].append(value_702)
                                                        value_703 = _Cell(value_702)
                                                        _stmt_stack[-1].append(value_703)
                                                        value_704 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_703)
                                                        if value_704:
                                                            with _roots.heap.statement_context:
                                                                value_705 = local_t2p_l187_a8ac76b31e_20.get()
                                                                _stmt_stack[-1].append(value_705)
                                                                value_706 = _Cell(value_705)
                                                                _stmt_stack[-1].append(value_706)
                                                                value_707 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_706)
                                                                _stmt_stack[-1].append(value_707)
                                                                value_708 = _Cell(value_707)
                                                                _stmt_stack[-1].append(value_708)
                                                                value_709 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                                _stmt_stack[-1].append(value_709)
                                                                value_710 = _Cell(value_709)
                                                                _stmt_stack[-1].append(value_710)
                                                                with _roots.heap.scope_context:
                                                                    try:
                                                                        value_711 = local_t2p_l243_ca8ea9adc4_671
                                                                        value_712 = _Cell(value_711)
                                                                        value_713 = _Vector([value_712], 1)
                                                                        local_t2p_l246_0cb76d6b74_713 = _roots.bind(_Cell(value_713))
                                                                    finally:
                                                                        if _stmt_heap.tables:
                                                                            _stmt_heap.work += 1
                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                _stmt_heap.collect()
                                                                    value_715 = _roots.keep(local_t2p_l246_0cb76d6b74_713)
                                                                    value_716 = value_715
                                                                value_717 = _Cell(value_716)
                                                                _stmt_stack[-1].append(value_717)
                                                                value_718 = _Cell("extractToDef")
                                                                _stmt_stack[-1].append(value_718)
                                                                value_719 = _Cell(True)
                                                                _stmt_stack[-1].append(value_719)
                                                                value_720 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_708, value_710, value_717, value_718, value_719)
                                                                _stmt_stack[-1].append(value_720)
                                                            with _roots.heap.statement_context:
                                                                raise _Continue()
                                                        else:
                                                            pass
                                                    with _roots.heap.statement_context:
                                                        value_721 = local_t2p_l182_cadb927072_3.get()
                                                        _stmt_stack[-1].append(value_721)
                                                        value_722 = _Cell(value_721)
                                                        _stmt_stack[-1].append(value_722)
                                                        value_723 = _Cell("external")
                                                        _stmt_stack[-1].append(value_723)
                                                        value_724 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_722, value_723)
                                                        _stmt_stack[-1].append(value_724)
                                                        value_725 = _Cell(value_724)
                                                        _stmt_stack[-1].append(value_725)
                                                        value_726 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_725)
                                                        if value_726:
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.statement_context:
                                                                    value_727 = _Cell("ext")
                                                                    _stmt_stack[-1].append(value_727)
                                                                    value_728 = _Cell(False)
                                                                    _stmt_stack[-1].append(value_728)
                                                                    value_729 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_727, value_728)
                                                                    _stmt_stack[-1].append(value_729)
                                                                    local_t2p_l247_8ba40fafca_729 = value_729
                                                                    _roots.scopes[-1].append(local_t2p_l247_8ba40fafca_729)
                                                                with _roots.heap.statement_context:
                                                                    value_731 = local_t2p_l247_8ba40fafca_729
                                                                    value_732 = _Cell(value_731)
                                                                    _stmt_stack[-1].append(value_732)
                                                                    with _roots.heap.scope_context:
                                                                        with _roots.heap.statement_context:
                                                                            with _roots.heap.scope_context:
                                                                                with _roots.heap.statement_context:
                                                                                    value_733 = local_t2p_l182_cadb927072_3.get()
                                                                                    _stmt_stack[-1].append(value_733)
                                                                                    value_734 = _Cell(value_733)
                                                                                    _stmt_stack[-1].append(value_734)
                                                                                    value_735 = _Cell("external")
                                                                                    _stmt_stack[-1].append(value_735)
                                                                                    value_736 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_734, value_735)
                                                                                    _stmt_stack[-1].append(value_736)
                                                                                    value_737 = _Cell(value_736)
                                                                                    _stmt_stack[-1].append(value_737)
                                                                                    value_738 = _Cell("registry")
                                                                                    _stmt_stack[-1].append(value_738)
                                                                                    value_739 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_737, value_738)
                                                                                    _stmt_stack[-1].append(value_739)
                                                                                    local_t2p_l248_babe08786a_739 = value_739
                                                                                    _roots.scopes[-1].append(local_t2p_l248_babe08786a_739)
                                                                                with _roots.heap.statement_context:
                                                                                    value_741 = local_t2p_l248_babe08786a_739
                                                                                    value_742 = _Cell(value_741)
                                                                                    _stmt_stack[-1].append(value_742)
                                                                                    value_743 = "get"
                                                                                    value_744 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_743,))
                                                                                    _stmt_stack[-1].append(value_744)
                                                                                    value_745 = _Cell(value_744)
                                                                                    _stmt_stack[-1].append(value_745)
                                                                                    value_746 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_742, value_745)
                                                                                    _stmt_stack[-1].append(value_746)
                                                                                    local_t2p_l249_fdaedc4341_746 = value_746
                                                                                    _roots.scopes[-1].append(local_t2p_l249_fdaedc4341_746)
                                                                                with _roots.heap.statement_context:
                                                                                    value_748 = local_t2p_l248_babe08786a_739
                                                                                    value_749 = _Cell(value_748)
                                                                                    _stmt_stack[-1].append(value_749)
                                                                                    value_750 = local_t2p_l249_fdaedc4341_746
                                                                                    value_751 = _Cell(value_750)
                                                                                    _stmt_stack[-1].append(value_751)
                                                                                    value_752 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_749, value_751)
                                                                                    _stmt_stack[-1].append(value_752)
                                                                                    local_t2p_l250_56655f14ae_752 = value_752
                                                                                    _roots.scopes[-1].append(local_t2p_l250_56655f14ae_752)
                                                                                value_754 = local_t2p_l250_56655f14ae_752
                                                                                value_755 = _Cell(value_754)
                                                                                _stmt_stack[-1].append(value_755)
                                                                                value_756 = local_t2p_l248_babe08786a_739
                                                                                value_757 = _Cell(value_756)
                                                                                _stmt_stack[-1].append(value_757)
                                                                                value_758 = local_t2p_l249_fdaedc4341_746
                                                                                value_759 = _Cell(value_758)
                                                                                _stmt_stack[-1].append(value_759)
                                                                                with _roots.heap.scope_context:
                                                                                    with _roots.heap.statement_context:
                                                                                        value_760 = local_t2p_l243_ca8ea9adc4_671
                                                                                        value_761 = _Cell(value_760)
                                                                                        _stmt_stack[-1].append(value_761)
                                                                                        value_762 = 0.0
                                                                                        value_763 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_762,))
                                                                                        _stmt_stack[-1].append(value_763)
                                                                                        value_764 = _Cell(value_763)
                                                                                        _stmt_stack[-1].append(value_764)
                                                                                        value_765 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_761, value_764)
                                                                                        _stmt_stack[-1].append(value_765)
                                                                                        value_766 = _Cell(value_765)
                                                                                        _stmt_stack[-1].append(value_766)
                                                                                        value_767 = _roots.keep(_Vector([value_766], 1))
                                                                                        local_t2p_l251_ee109d0e5e_767 = _roots.bind(_Cell(value_767))
                                                                                    value_769 = _roots.keep(local_t2p_l251_ee109d0e5e_767)
                                                                                    value_770 = value_769
                                                                                value_771 = _Cell(value_770)
                                                                                _stmt_stack[-1].append(value_771)
                                                                                value_772 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_755, value_757, value_759, value_771)
                                                                                _stmt_stack[-1].append(value_772)
                                                                                value_773 = value_772
                                                                            local_t2p_l252_8ef0626be3_773 = value_773
                                                                            _roots.scopes[-1].append(local_t2p_l252_8ef0626be3_773)
                                                                        value_775 = local_t2p_l252_8ef0626be3_773
                                                                        value_776 = value_775.tag
                                                                        value_777 = value_776 == 0
                                                                        value_778 = value_777
                                                                        if not value_777:
                                                                            value_779 = local_t2p_l252_8ef0626be3_773
                                                                            value_780 = value_779.tag
                                                                            value_781 = value_780 == 1
                                                                            value_778 = value_781
                                                                        if value_778:
                                                                            value_783 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                                            _stmt_stack[-1].append(value_783)
                                                                            value_782 = value_783
                                                                        else:
                                                                            value_784 = local_t2p_l252_8ef0626be3_773
                                                                            value_785 = _Cell(value_784)
                                                                            _stmt_stack[-1].append(value_785)
                                                                            value_786 = _Cell("id")
                                                                            _stmt_stack[-1].append(value_786)
                                                                            value_787 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_785, value_786)
                                                                            _stmt_stack[-1].append(value_787)
                                                                            value_782 = value_787
                                                                        value_788 = _roots.keep(value_782)
                                                                    value_789 = _Cell(value_788)
                                                                    _stmt_stack[-1].append(value_789)
                                                                    value_790 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_732, value_789)
                                                                with _roots.heap.statement_context:
                                                                    with _roots.heap.scope_context:
                                                                        with _roots.heap.statement_context:
                                                                            value_791 = local_t2p_l183_c8ce4b4dfb_4.get()
                                                                            _stmt_stack[-1].append(value_791)
                                                                            value_792 = _Cell(value_791)
                                                                            _stmt_stack[-1].append(value_792)
                                                                            value_793 = local_t2p_l243_ca8ea9adc4_671
                                                                            value_794 = _Cell(value_793)
                                                                            _stmt_stack[-1].append(value_794)
                                                                            value_795 = 0.0
                                                                            value_796 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_795,))
                                                                            _stmt_stack[-1].append(value_796)
                                                                            value_797 = _Cell(value_796)
                                                                            _stmt_stack[-1].append(value_797)
                                                                            value_798 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_794, value_797)
                                                                            _stmt_stack[-1].append(value_798)
                                                                            value_799 = _Cell(value_798)
                                                                            _stmt_stack[-1].append(value_799)
                                                                            value_800 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_792, value_799)
                                                                            value_801 = not (value_800)
                                                                            value_802 = value_801
                                                                            value_803 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_802,))
                                                                            _stmt_stack[-1].append(value_803)
                                                                            local_t2p_l253_976a7ba71d_803 = value_803
                                                                            _roots.scopes[-1].append(local_t2p_l253_976a7ba71d_803)
                                                                        value_805 = local_t2p_l253_976a7ba71d_803
                                                                        value_806 = _Cell(value_805)
                                                                        _stmt_stack[-1].append(value_806)
                                                                        value_807 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_806)
                                                                        if value_807:
                                                                            value_809 = local_t2p_l247_8ba40fafca_729
                                                                            value_810 = _Cell(value_809)
                                                                            _stmt_stack[-1].append(value_810)
                                                                            value_811 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_810)
                                                                            _stmt_stack[-1].append(value_811)
                                                                            value_808 = value_811
                                                                        else:
                                                                            value_812 = local_t2p_l253_976a7ba71d_803
                                                                            value_808 = value_812
                                                                        value_813 = _roots.keep(value_808)
                                                                    value_814 = _Cell(value_813)
                                                                    _stmt_stack[-1].append(value_814)
                                                                    value_815 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_814)
                                                                    if value_815:
                                                                        with _roots.heap.statement_context:
                                                                            value_816 = local_t2p_l187_a8ac76b31e_20.get()
                                                                            _stmt_stack[-1].append(value_816)
                                                                            value_817 = _Cell(value_816)
                                                                            _stmt_stack[-1].append(value_817)
                                                                            value_818 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_817)
                                                                            _stmt_stack[-1].append(value_818)
                                                                            value_819 = _Cell(value_818)
                                                                            _stmt_stack[-1].append(value_819)
                                                                            value_820 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                                            _stmt_stack[-1].append(value_820)
                                                                            value_821 = _Cell(value_820)
                                                                            _stmt_stack[-1].append(value_821)
                                                                            with _roots.heap.scope_context:
                                                                                try:
                                                                                    value_822 = local_t2p_l243_ca8ea9adc4_671
                                                                                    value_823 = _Cell(value_822)
                                                                                    value_824 = _Vector([value_823], 1)
                                                                                    local_t2p_l254_9eb1c5a67d_824 = _roots.bind(_Cell(value_824))
                                                                                finally:
                                                                                    if _stmt_heap.tables:
                                                                                        _stmt_heap.work += 1
                                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                            _stmt_heap.collect()
                                                                                value_826 = _roots.keep(local_t2p_l254_9eb1c5a67d_824)
                                                                                value_827 = value_826
                                                                            value_828 = _Cell(value_827)
                                                                            _stmt_stack[-1].append(value_828)
                                                                            value_829 = _Cell("extractToDef")
                                                                            _stmt_stack[-1].append(value_829)
                                                                            value_830 = _Cell(True)
                                                                            _stmt_stack[-1].append(value_830)
                                                                            value_831 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_819, value_821, value_828, value_829, value_830)
                                                                            _stmt_stack[-1].append(value_831)
                                                                        with _roots.heap.statement_context:
                                                                            raise _Continue()
                                                                    else:
                                                                        pass
                                                        else:
                                                            pass
                                                    with _roots.heap.statement_context:
                                                        value_832 = local_t2p_l245_2dbae27358_679
                                                        value_833 = _Cell(value_832)
                                                        _stmt_stack[-1].append(value_833)
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                with _roots.heap.scope_context:
                                                                    with _roots.heap.statement_context:
                                                                        value_834 = local_t2p_l182_cadb927072_3.get()
                                                                        _stmt_stack[-1].append(value_834)
                                                                        value_835 = _Cell(value_834)
                                                                        _stmt_stack[-1].append(value_835)
                                                                        value_836 = _Cell("metadataRegistry")
                                                                        _stmt_stack[-1].append(value_836)
                                                                        value_837 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_835, value_836)
                                                                        _stmt_stack[-1].append(value_837)
                                                                        local_t2p_l255_f3b5395029_837 = value_837
                                                                        _roots.scopes[-1].append(local_t2p_l255_f3b5395029_837)
                                                                    with _roots.heap.statement_context:
                                                                        value_839 = local_t2p_l255_f3b5395029_837
                                                                        value_840 = _Cell(value_839)
                                                                        _stmt_stack[-1].append(value_840)
                                                                        value_841 = "get"
                                                                        value_842 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_841,))
                                                                        _stmt_stack[-1].append(value_842)
                                                                        value_843 = _Cell(value_842)
                                                                        _stmt_stack[-1].append(value_843)
                                                                        value_844 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_840, value_843)
                                                                        _stmt_stack[-1].append(value_844)
                                                                        local_t2p_l256_f6bd75e590_844 = value_844
                                                                        _roots.scopes[-1].append(local_t2p_l256_f6bd75e590_844)
                                                                    with _roots.heap.statement_context:
                                                                        value_846 = local_t2p_l255_f3b5395029_837
                                                                        value_847 = _Cell(value_846)
                                                                        _stmt_stack[-1].append(value_847)
                                                                        value_848 = local_t2p_l256_f6bd75e590_844
                                                                        value_849 = _Cell(value_848)
                                                                        _stmt_stack[-1].append(value_849)
                                                                        value_850 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_847, value_849)
                                                                        _stmt_stack[-1].append(value_850)
                                                                        local_t2p_l257_5f50f1db47_850 = value_850
                                                                        _roots.scopes[-1].append(local_t2p_l257_5f50f1db47_850)
                                                                    value_852 = local_t2p_l257_5f50f1db47_850
                                                                    value_853 = _Cell(value_852)
                                                                    _stmt_stack[-1].append(value_853)
                                                                    value_854 = local_t2p_l255_f3b5395029_837
                                                                    value_855 = _Cell(value_854)
                                                                    _stmt_stack[-1].append(value_855)
                                                                    value_856 = local_t2p_l256_f6bd75e590_844
                                                                    value_857 = _Cell(value_856)
                                                                    _stmt_stack[-1].append(value_857)
                                                                    with _roots.heap.scope_context:
                                                                        with _roots.heap.statement_context:
                                                                            value_858 = local_t2p_l243_ca8ea9adc4_671
                                                                            value_859 = _Cell(value_858)
                                                                            _stmt_stack[-1].append(value_859)
                                                                            value_860 = 0.0
                                                                            value_861 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_860,))
                                                                            _stmt_stack[-1].append(value_861)
                                                                            value_862 = _Cell(value_861)
                                                                            _stmt_stack[-1].append(value_862)
                                                                            value_863 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_859, value_862)
                                                                            _stmt_stack[-1].append(value_863)
                                                                            value_864 = _Cell(value_863)
                                                                            _stmt_stack[-1].append(value_864)
                                                                            value_865 = _roots.keep(_Vector([value_864], 1))
                                                                            local_t2p_l258_e93f55970c_865 = _roots.bind(_Cell(value_865))
                                                                        value_867 = _roots.keep(local_t2p_l258_e93f55970c_865)
                                                                        value_868 = value_867
                                                                    value_869 = _Cell(value_868)
                                                                    _stmt_stack[-1].append(value_869)
                                                                    value_870 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_853, value_855, value_857, value_869)
                                                                    _stmt_stack[-1].append(value_870)
                                                                    value_871 = value_870
                                                                local_t2p_l259_a965fa378c_871 = value_871
                                                                _roots.scopes[-1].append(local_t2p_l259_a965fa378c_871)
                                                            value_873 = local_t2p_l259_a965fa378c_871
                                                            value_874 = value_873.tag
                                                            value_875 = value_874 == 0
                                                            value_876 = value_875
                                                            if not value_875:
                                                                value_877 = local_t2p_l259_a965fa378c_871
                                                                value_878 = value_877.tag
                                                                value_879 = value_878 == 1
                                                                value_876 = value_879
                                                            if value_876:
                                                                value_881 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                                _stmt_stack[-1].append(value_881)
                                                                value_880 = value_881
                                                            else:
                                                                value_882 = local_t2p_l259_a965fa378c_871
                                                                value_883 = _Cell(value_882)
                                                                _stmt_stack[-1].append(value_883)
                                                                value_884 = _Cell("id")
                                                                _stmt_stack[-1].append(value_884)
                                                                value_885 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_883, value_884)
                                                                _stmt_stack[-1].append(value_885)
                                                                value_880 = value_885
                                                            value_886 = _roots.keep(value_880)
                                                        value_887 = _Cell(value_886)
                                                        _stmt_stack[-1].append(value_887)
                                                        value_888 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_833, value_887)
                                                    with _roots.heap.statement_context:
                                                        value_889 = local_t2p_l245_2dbae27358_679
                                                        value_890 = _Cell(value_889)
                                                        _stmt_stack[-1].append(value_890)
                                                        value_891 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_890)
                                                        _stmt_stack[-1].append(value_891)
                                                        value_892 = _Cell(value_891)
                                                        _stmt_stack[-1].append(value_892)
                                                        value_893 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_892)
                                                        if value_893:
                                                            with _roots.heap.statement_context:
                                                                value_894 = local_t2p_l187_a8ac76b31e_20.get()
                                                                _stmt_stack[-1].append(value_894)
                                                                value_895 = _Cell(value_894)
                                                                _stmt_stack[-1].append(value_895)
                                                                value_896 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_895)
                                                                _stmt_stack[-1].append(value_896)
                                                                value_897 = _Cell(value_896)
                                                                _stmt_stack[-1].append(value_897)
                                                                value_898 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                                _stmt_stack[-1].append(value_898)
                                                                value_899 = _Cell(value_898)
                                                                _stmt_stack[-1].append(value_899)
                                                                with _roots.heap.scope_context:
                                                                    try:
                                                                        value_900 = local_t2p_l243_ca8ea9adc4_671
                                                                        value_901 = _Cell(value_900)
                                                                        value_902 = _Vector([value_901], 1)
                                                                        local_t2p_l260_14554628c3_902 = _roots.bind(_Cell(value_902))
                                                                    finally:
                                                                        if _stmt_heap.tables:
                                                                            _stmt_heap.work += 1
                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                _stmt_heap.collect()
                                                                    value_904 = _roots.keep(local_t2p_l260_14554628c3_902)
                                                                    value_905 = value_904
                                                                value_906 = _Cell(value_905)
                                                                _stmt_stack[-1].append(value_906)
                                                                value_907 = _Cell("extractToDef")
                                                                _stmt_stack[-1].append(value_907)
                                                                value_908 = _Cell(True)
                                                                _stmt_stack[-1].append(value_908)
                                                                value_909 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_897, value_899, value_906, value_907, value_908)
                                                                _stmt_stack[-1].append(value_909)
                                                            with _roots.heap.statement_context:
                                                                raise _Continue()
                                                        else:
                                                            pass
                                                    with _roots.heap.statement_context:
                                                        value_910 = local_t2p_l244_a1c0e986e2_675
                                                        value_911 = _Cell(value_910)
                                                        _stmt_stack[-1].append(value_911)
                                                        value_912 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_911)
                                                        _stmt_stack[-1].append(value_912)
                                                        value_913 = _Cell(value_912)
                                                        _stmt_stack[-1].append(value_913)
                                                        value_914 = _Cell("cycle")
                                                        _stmt_stack[-1].append(value_914)
                                                        value_915 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_913, value_914)
                                                        _stmt_stack[-1].append(value_915)
                                                        value_916 = _Cell(value_915)
                                                        _stmt_stack[-1].append(value_916)
                                                        value_917 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_916)
                                                        if value_917:
                                                            with _roots.heap.statement_context:
                                                                value_918 = local_t2p_l187_a8ac76b31e_20.get()
                                                                _stmt_stack[-1].append(value_918)
                                                                value_919 = _Cell(value_918)
                                                                _stmt_stack[-1].append(value_919)
                                                                value_920 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_919)
                                                                _stmt_stack[-1].append(value_920)
                                                                value_921 = _Cell(value_920)
                                                                _stmt_stack[-1].append(value_921)
                                                                value_922 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                                _stmt_stack[-1].append(value_922)
                                                                value_923 = _Cell(value_922)
                                                                _stmt_stack[-1].append(value_923)
                                                                with _roots.heap.scope_context:
                                                                    try:
                                                                        value_924 = local_t2p_l243_ca8ea9adc4_671
                                                                        value_925 = _Cell(value_924)
                                                                        value_926 = _Vector([value_925], 1)
                                                                        local_t2p_l261_2cf8e99793_926 = _roots.bind(_Cell(value_926))
                                                                    finally:
                                                                        if _stmt_heap.tables:
                                                                            _stmt_heap.work += 1
                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                _stmt_heap.collect()
                                                                    value_928 = _roots.keep(local_t2p_l261_2cf8e99793_926)
                                                                    value_929 = value_928
                                                                value_930 = _Cell(value_929)
                                                                _stmt_stack[-1].append(value_930)
                                                                value_931 = _Cell("extractToDef")
                                                                _stmt_stack[-1].append(value_931)
                                                                value_932 = _Cell(True)
                                                                _stmt_stack[-1].append(value_932)
                                                                value_933 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_921, value_923, value_930, value_931, value_932)
                                                                _stmt_stack[-1].append(value_933)
                                                            with _roots.heap.statement_context:
                                                                raise _Continue()
                                                        else:
                                                            pass
                                                    with _roots.heap.statement_context:
                                                        value_934 = local_t2p_l244_a1c0e986e2_675
                                                        value_935 = _Cell(value_934)
                                                        _stmt_stack[-1].append(value_935)
                                                        value_936 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_935)
                                                        _stmt_stack[-1].append(value_936)
                                                        value_937 = _Cell(value_936)
                                                        _stmt_stack[-1].append(value_937)
                                                        value_938 = _Cell("count")
                                                        _stmt_stack[-1].append(value_938)
                                                        value_939 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_937, value_938)
                                                        _stmt_stack[-1].append(value_939)
                                                        value_940 = _Cell(value_939)
                                                        _stmt_stack[-1].append(value_940)
                                                        value_941 = 1.0
                                                        value_942 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_941,))
                                                        _stmt_stack[-1].append(value_942)
                                                        value_943 = _Cell(value_942)
                                                        _stmt_stack[-1].append(value_943)
                                                        value_944 = _Cell("Gt")
                                                        _stmt_stack[-1].append(value_944)
                                                        value_945 = unit_232313f05355.fn_t2p_rt_core_ts_jsRelational_367694____976b4adf7a(state, value_940, value_943, value_944)
                                                        value_946 = value_945
                                                        value_947 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_946,))
                                                        _stmt_stack[-1].append(value_947)
                                                        value_948 = _Cell(value_947)
                                                        _stmt_stack[-1].append(value_948)
                                                        value_949 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_948)
                                                        if value_949:
                                                            with _roots.heap.statement_context:
                                                                value_950 = local_t2p_l182_cadb927072_3.get()
                                                                _stmt_stack[-1].append(value_950)
                                                                value_951 = _Cell(value_950)
                                                                _stmt_stack[-1].append(value_951)
                                                                value_952 = _Cell("reused")
                                                                _stmt_stack[-1].append(value_952)
                                                                value_953 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_951, value_952)
                                                                _stmt_stack[-1].append(value_953)
                                                                value_954 = _Cell(value_953)
                                                                _stmt_stack[-1].append(value_954)
                                                                value_955 = "ref"
                                                                value_956 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_955,))
                                                                _stmt_stack[-1].append(value_956)
                                                                value_957 = _Cell(value_956)
                                                                _stmt_stack[-1].append(value_957)
                                                                value_958 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_954, value_957)
                                                                value_959 = value_958
                                                                value_960 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_959,))
                                                                _stmt_stack[-1].append(value_960)
                                                                value_961 = _Cell(value_960)
                                                                _stmt_stack[-1].append(value_961)
                                                                value_962 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_961)
                                                                if value_962:
                                                                    with _roots.heap.statement_context:
                                                                        value_963 = local_t2p_l187_a8ac76b31e_20.get()
                                                                        _stmt_stack[-1].append(value_963)
                                                                        value_964 = _Cell(value_963)
                                                                        _stmt_stack[-1].append(value_964)
                                                                        value_965 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_964)
                                                                        _stmt_stack[-1].append(value_965)
                                                                        value_966 = _Cell(value_965)
                                                                        _stmt_stack[-1].append(value_966)
                                                                        value_967 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                                        _stmt_stack[-1].append(value_967)
                                                                        value_968 = _Cell(value_967)
                                                                        _stmt_stack[-1].append(value_968)
                                                                        with _roots.heap.scope_context:
                                                                            try:
                                                                                value_969 = local_t2p_l243_ca8ea9adc4_671
                                                                                value_970 = _Cell(value_969)
                                                                                value_971 = _Vector([value_970], 1)
                                                                                local_t2p_l262_1a84a42345_971 = _roots.bind(_Cell(value_971))
                                                                            finally:
                                                                                if _stmt_heap.tables:
                                                                                    _stmt_heap.work += 1
                                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                        _stmt_heap.collect()
                                                                            value_973 = _roots.keep(local_t2p_l262_1a84a42345_971)
                                                                            value_974 = value_973
                                                                        value_975 = _Cell(value_974)
                                                                        _stmt_stack[-1].append(value_975)
                                                                        value_976 = _Cell("extractToDef")
                                                                        _stmt_stack[-1].append(value_976)
                                                                        value_977 = _Cell(True)
                                                                        _stmt_stack[-1].append(value_977)
                                                                        value_978 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_966, value_968, value_975, value_976, value_977)
                                                                        _stmt_stack[-1].append(value_978)
                                                                else:
                                                                    pass
                                                        else:
                                                            pass
                                            value_666()
                                        except _Continue:
                                            pass
                                        except _Break:
                                            break
                                        try:
                                            def value_979():
                                                nonlocal local_t2p_l242_b6edf2537f_659
                                                _stmt_stack.append([])
                                                try:
                                                    value_980 = local_t2p_l241_ea025e53d8_654.get()
                                                    _stmt_stack[-1].append(value_980)
                                                    value_981 = _Cell(value_980)
                                                    _stmt_stack[-1].append(value_981)
                                                    value_982 = local_t2p_l242_b6edf2537f_659
                                                    value_983 = value_982 + 1.0
                                                    value_984 = _Cell(value_983)
                                                    _stmt_stack[-1].append(value_984)
                                                    value_985 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_981, value_984)
                                                    local_t2p_l242_b6edf2537f_659 = value_985
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_979()
                                        except _Continue:
                                            continue
                                        except _Break:
                                            break
                            except _Thrown as value_662:
                                if value_662.type_key == "_exception_e18b50ad06c684":
                                    with _roots.heap.scope_context:
                                        local_t2p_l263_8a9df07565_985 = _roots.bind(_Cell(value_662.value))
                                        with _roots.heap.statement_context:
                                            value_987 = None
                                            try:
                                                try:
                                                    def value_989():
                                                        nonlocal local_t2p_l242_b6edf2537f_659
                                                        with _roots.heap.statement_context:
                                                            value_990 = local_t2p_l241_ea025e53d8_654.get()
                                                            _stmt_stack[-1].append(value_990)
                                                            value_991 = _Cell(value_990)
                                                            _stmt_stack[-1].append(value_991)
                                                            value_992 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForOfClose_285116____88fcd48c70(state, value_991)
                                                    value_989()
                                                except _Thrown as value_988:
                                                    if value_988.type_key == "_exception_e18b50ad06c684":
                                                        with _roots.heap.scope_context:
                                                            local_t2p_l264_f5e4a8caf5_992 = _roots.bind(_Cell(value_988.value))
                                                    else:
                                                        raise
                                            except BaseException as value_988:
                                                value_987 = value_988
                                            if not isinstance(value_987, (_Exit, _Abort)):
                                                try:
                                                    with _Unwinding(state, value_987):
                                                        pass
                                                except BaseException as value_988:
                                                    value_987 = value_988
                                            if value_987 is not None:
                                                raise value_987
                                        _stmt_stack.append([])
                                        try:
                                            value_994 = local_t2p_l263_8a9df07565_985.get()
                                            _stmt_stack[-1].append(value_994)
                                            raise _Thrown("_exception_e18b50ad06c684", value_994, True)
                                        except (_Return, _Thrown) as _stmt_error:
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
                        except BaseException as value_662:
                            value_661 = value_662
                        if not isinstance(value_661, (_Exit, _Abort)):
                            try:
                                with _Unwinding(state, value_661):
                                    _stmt_stack.append([])
                                    try:
                                        value_995 = local_t2p_l241_ea025e53d8_654.get()
                                        _stmt_stack[-1].append(value_995)
                                        value_996 = _Cell(value_995)
                                        _stmt_stack[-1].append(value_996)
                                        value_997 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForOfClose_285116____88fcd48c70(state, value_996)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                            except BaseException as value_662:
                                value_661 = value_662
                        if value_661 is not None:
                            raise value_661
            _stmt_stack.append([])
            try:
                value_998 = local_t2p_l182_cadb927072_3.get()
                _stmt_stack[-1].append(value_998)
                value_999 = _Cell(value_998)
                _stmt_stack[-1].append(value_999)
                value_1000 = _Cell("external")
                _stmt_stack[-1].append(value_1000)
                value_1001 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_999, value_1000)
                _stmt_stack[-1].append(value_1001)
                value_1002 = _Cell(value_1001)
                _stmt_stack[-1].append(value_1002)
                value_1003 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_1002)
                if value_1003:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_1004 = local_t2p_l182_cadb927072_3.get()
                                local_t2p_l265_b22032509d_1004 = value_1004
                                _roots.scopes[-1].append(local_t2p_l265_b22032509d_1004)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            try:
                                value_1006 = "sharedDefsExtractedFor"
                                value_1007 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1006,))
                                local_t2p_l266_fee92970db_1007 = value_1007
                                _roots.scopes[-1].append(local_t2p_l266_fee92970db_1007)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_1009 = local_t2p_l182_cadb927072_3.get()
                                    _stmt_stack[-1].append(value_1009)
                                    value_1010 = _Cell(value_1009)
                                    _stmt_stack[-1].append(value_1010)
                                    value_1011 = _Cell("external")
                                    _stmt_stack[-1].append(value_1011)
                                    value_1012 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1010, value_1011)
                                    _stmt_stack[-1].append(value_1012)
                                    local_t2p_l267_652bd99482_1012 = value_1012
                                    _roots.scopes[-1].append(local_t2p_l267_652bd99482_1012)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_1014 = local_t2p_l265_b22032509d_1004
                                    value_1015 = _Cell(value_1014)
                                    _stmt_stack[-1].append(value_1015)
                                    value_1016 = local_t2p_l266_fee92970db_1007
                                    value_1017 = _Cell(value_1016)
                                    _stmt_stack[-1].append(value_1017)
                                    value_1018 = local_t2p_l267_652bd99482_1012
                                    value_1019 = _Cell(value_1018)
                                    _stmt_stack[-1].append(value_1019)
                                    value_1020 = _Cell(True)
                                    _stmt_stack[-1].append(value_1020)
                                    value_1021 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_1015, value_1017, value_1019, value_1020)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_1022 = local_t2p_l267_652bd99482_1012
                                value_1023 = value_1022
                            value_1024 = _roots.keep(value_1023)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_1025 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_1025)
                raise _Return(value_1025)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_c25e049cb3 = False
def fn____npm_cache_packages_e149b34141797f1bdf_c25e049cb3(state, local_t2p_l910_a5cac83124_0, local_t2p_l911_219720eed0_1, local_t2p_l912_0f23a44815_2, local_t2p_l913_fad8ad5d81_3, local_t2p_l914_cc39e8f058_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_c25e049cb3"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_c25e049cb3, unit_c5fed1039dd5, unit_deb830e77966
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_c25e049cb3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_npm_zod.units.v4.core.to_json_schema_2660ebdc59.functions import part_6 as unit_deb830e77966
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_c25e049cb3 = True
    with state._heap.frame(state, (local_t2p_l910_a5cac83124_0, local_t2p_l911_219720eed0_1, local_t2p_l912_0f23a44815_2, local_t2p_l913_fad8ad5d81_3, local_t2p_l914_cc39e8f058_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l910_a5cac83124_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l914_cc39e8f058_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l911_219720eed0_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l912_0f23a44815_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l914_cc39e8f058_4.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(0.0)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_deb830e77966.fn____npm_cache_packages_e149b34141797f1bdf_9b3a6b2e85(state, value_7, value_9, value_11, value_13, value_18)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_fe50b77c82 = False
def fn____npm_cache_packages_e149b34141797f1bdf_fe50b77c82(state, local_t2p_l1061_5e89641294_0, local_t2p_l1062_6b4fc901c6_1, local_t2p_l1063_0832bcb60b_2, local_t2p_l1064_86bb99a3f7_3, local_t2p_l1065_b6437e2bdf_4, local_t2p_l1066_a9cef2f0ee_5):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_fe50b77c82"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_fe50b77c82, unit_c5fed1039dd5, unit_d33207cfb7ea
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_fe50b77c82:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_npm_zod.units.v4.core.to_json_schema_2660ebdc59.functions import part_b as unit_d33207cfb7ea
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_fe50b77c82 = True
    with state._heap.frame(state, (local_t2p_l1061_5e89641294_0, local_t2p_l1062_6b4fc901c6_1, local_t2p_l1063_0832bcb60b_2, local_t2p_l1064_86bb99a3f7_3, local_t2p_l1065_b6437e2bdf_4, local_t2p_l1066_a9cef2f0ee_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l1061_5e89641294_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l1062_6b4fc901c6_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l1066_a9cef2f0ee_5.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l1063_0832bcb60b_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l1064_86bb99a3f7_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l1066_a9cef2f0ee_5.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(0.0)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_18, value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_d33207cfb7ea.fn____npm_cache_packages_e149b34141797f1bdf_932184fd39(state, value_8, value_10, value_12, value_14, value_16, value_21)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_3f3ee3fc2e = False
def fn____npm_cache_packages_e149b34141797f1bdf_3f3ee3fc2e(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_3f3ee3fc2e"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_3f3ee3fc2e, unit_8bbb157562b1, unit_b4498f1e517c
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_3f3ee3fc2e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_npm_zod.units.v4.core.to_json_schema_2660ebdc59.functions import part_7 as unit_b4498f1e517c
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_3f3ee3fc2e = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_to_json_schema_js:18011")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell("finalize")
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(2.0)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("function finalize(ctx, schema) {\n    const root = ctx.seen.get(schema);\n    if (!root)\n        throw new Error(\"Unprocessed schema. This is a bug in Zod.\");\n    // flatten refs - inherit properties from parent schemas\n    const flattenRef = (zodSchema) => {\n        const seen = ctx.seen.get(zodSchema);\n        // already processed\n        if (seen.ref === null)\n            return;\n        const schema = seen.def ?? seen.schema;\n        const _cached = { ...schema };\n        const ref = seen.ref;\n        seen.ref = null; // prevent infinite recursion\n        if (ref) {\n            flattenRef(ref);\n            const refSeen = ctx.seen.get(ref);\n            const refSchema = refSeen.schema;\n            // merge referenced schema into current\n            if (refSchema.$ref && (ctx.target === \"draft-07\" || ctx.target === \"draft-04\" || ctx.target === \"openapi-3.0\")) {\n                // older drafts can't combine $ref with other properties\n                schema.allOf = schema.allOf ?? [];\n                schema.allOf.push(refSchema);\n            }\n            else {\n                assignProps(schema, refSchema);\n            }\n            // restore child's own properties (child wins)\n            assignProps(schema, _cached);\n            const isParentRef = zodSchema._zod.parent === ref;\n            // For parent chain, child is a refinement - remove parent-only properties\n            if (isParentRef) {\n                for (const key in schema) {\n                    if (key === \"$ref\" || key === \"allOf\")\n                        continue;\n                    if (!(key in _cached)) {\n                        delete schema[key];\n                    }\n                }\n            }\n            // When ref was extracted to $defs, remove properties that match the definition\n            if (refSchema.$ref && refSeen.def) {\n                for (const key in schema) {\n                    if (key === \"$ref\" || key === \"allOf\")\n                        continue;\n                    if (key in refSeen.def && JSON.stringify(schema[key]) === JSON.stringify(refSeen.def[key])) {\n                        delete schema[key];\n                    }\n                }\n            }\n        }\n        // If parent was extracted (has $ref), propagate $ref to this schema. This handles cases like: readonly().meta({id}).describe() where processor sets ref to innerType but parent should be referenced\n        const parent = zodSchema._zod.parent;\n        if (parent && parent !== ref) {\n            // Ensure parent is processed first so its def has inherited properties\n            flattenRef(parent);\n            const parentSeen = ctx.seen.get(parent);\n            if (parentSeen?.schema.$ref) {\n                schema.$ref = parentSeen.schema.$ref;\n                // De-duplicate with parent's definition\n                if (parentSeen.def) {\n                    for (const key in schema) {\n                        if (key === \"$ref\" || key === \"allOf\")\n                            continue;\n                        if (key in parentSeen.def && JSON.stringify(schema[key]) === JSON.stringify(parentSeen.def[key])) {\n                            delete schema[key];\n                        }\n                    }\n                }\n            }\n        }\n        // execute overrides\n        ctx.override({\n            zodSchema: zodSchema,\n            jsonSchema: schema,\n            path: seen.path ?? [],\n        });\n    };\n    // Flattening walks the whole map and clears each `ref` as it goes, so a second call over the same map is a no-op scan. Skip it outright once it has run for a registry conversion.\n    if (!ctx.external || ctx.sharedEmitDoneFor !== ctx.external) {\n        for (const entry of [...ctx.seen.entries()].reverse()) {\n            flattenRef(entry[0]);\n        }\n        if (ctx.target !== \"openapi-3.0\") {\n            for (const entry of ctx.seen.entries()) {\n                compactTypeUnion(entry[1].def ?? entry[1].schema);\n            }\n        }\n        for (const rewrite of ctx.deferred)\n            rewrite();\n        // After flattening, every member that was extracted is a `$ref`, so the fold sees the final shape. A schema that inherits an intersection — through `z.lazy`, or any `ref` chain — holds the same `allOf` array, so fold by array identity to catch every copy.\n        if (ctx.intersections.length) {\n            const carriers = new Map();\n            for (const seen of ctx.seen.values()) {\n                for (const json of [seen.schema, seen.def]) {\n                    const allOf = json?.allOf;\n                    if (!Array.isArray(allOf))\n                        continue;\n                    const existing = carriers.get(allOf);\n                    if (existing)\n                        existing.push(json);\n                    else\n                        carriers.set(allOf, [json]);\n                }\n            }\n            for (const allOf of ctx.intersections) {\n                for (const json of carriers.get(allOf) ?? [])\n                    foldIntersection(json);\n            }\n        }\n    }\n    const result = {};\n    if (ctx.target === \"draft-2020-12\") {\n        result.$schema = \"https://json-schema.org/draft/2020-12/schema\";\n    }\n    else if (ctx.target === \"draft-07\") {\n        result.$schema = \"http://json-schema.org/draft-07/schema#\";\n    }\n    else if (ctx.target === \"draft-04\") {\n        result.$schema = \"http://json-schema.org/draft-04/schema#\";\n    }\n    else if (ctx.target === \"openapi-3.0\") {\n        // OpenAPI 3.0 schema objects should not include a $schema property\n    }\n    else {\n        // Arbitrary string values are allowed but won't have a $schema property set\n    }\n    if (ctx.external?.uri) {\n        const id = ctx.external.registry.get(schema)?.id;\n        if (!id)\n            throw new Error(\"Schema is missing an `id` property\");\n        result.$id = ctx.external.uri(id);\n    }\n    // when the root was extracted into $defs, `root.schema` is the `$ref` wrapper and `root.def` is the body that now lives under $defs\n    assignProps(result, root.defId ? root.schema : (root.def ?? root.schema));\n    // The `id` in `.meta()` is a Zod-specific registration tag used to extract schemas into $defs — it is not user-facing JSON Schema metadata. Strip it from the output body where it would otherwise leak. The id is preserved implicitly via the $defs key (and via $ref paths).\n    const rootMetaId = ctx.metadataRegistry.get(schema)?.id;\n    if (rootMetaId !== undefined && result.id === rootMetaId)\n        delete result.id;\n    // build defs object. With `external`, `defs` is the shared object every schema writes into, so the same entries are reassigned on every call. Without it, `defs` is fresh per call and must be rebuilt.\n    const defs = ctx.external?.defs ?? {};\n    if (!ctx.external || ctx.sharedEmitDoneFor !== ctx.external) {\n        for (const entry of ctx.seen.entries()) {\n            const seen = entry[1];\n            if (seen.def && seen.defId) {\n                if (seen.def.id === seen.defId)\n                    delete seen.def.id;\n                assignProp(defs, seen.defId, seen.def);\n            }\n        }\n    }\n    if (ctx.external)\n        ctx.sharedEmitDoneFor = ctx.external;\n    // set definitions in result\n    if (ctx.external) {\n    }\n    else {\n        if (Object.keys(defs).length > 0) {\n            if (ctx.target === \"draft-2020-12\") {\n                result.$defs = defs;\n            }\n            else {\n                result.definitions = defs;\n            }\n        }\n    }\n    try {\n        // this \"finalizes\" this schema and ensures all cycles are removed each call to finalize() is functionally independent though the seen map is shared\n        const finalized = JSON.parse(JSON.stringify(result));\n        Object.defineProperty(finalized, \"~standard\", {\n            value: {\n                ...schema[\"~standard\"],\n                jsonSchema: {\n                    input: createStandardJSONSchemaMethod(schema, \"input\", ctx.processors),\n                    output: createStandardJSONSchemaMethod(schema, \"output\", ctx.processors),\n                },\n            },\n            enumerable: false,\n            writable: false,\n        });\n        return finalized;\n    }\n    catch (_err) {\n        throw new Error(\"Error converting schema to JSON.\");\n    }\n}")
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(True)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(True)
                _stmt_stack[-1].append(value_6)
                def value_7():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_b4498f1e517c.fn____npm_cache_packages_e149b34141797f1bdf_ffcf3a26fc(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_7()
                    return _Function(unit_b4498f1e517c.fn____npm_cache_packages_e149b34141797f1bdf_ffcf3a26fc, invoke, clone, state._function_code(unit_b4498f1e517c.fn____npm_cache_packages_e149b34141797f1bdf_ffcf3a26fc), (state, ))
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
