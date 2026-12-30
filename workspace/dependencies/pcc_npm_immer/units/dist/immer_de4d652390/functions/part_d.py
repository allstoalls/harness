# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_immer._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_immer import _values as _storage
_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_d6675240cb = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_d6675240cb(state, local_t2p_l130_57da4bd172_0, local_t2p_l131_8161343142_1, local_t2p_l132_5f21fb8a24_2, local_t2p_l133_93c8fd8dd5_3, local_t2p_l134_a802cd0be7_4, local_t2p_l135_096085a258_5):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_d6675240cb"
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_d6675240cb, unit_232313f05355, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_978244ecfe9e, unit_9efdf695ef3d, unit_a28d0c353178, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_d6675240cb:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_3 as unit_9efdf695ef3d
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_d6675240cb = True
    with state._heap.frame(state, (local_t2p_l130_57da4bd172_0, local_t2p_l131_8161343142_1, local_t2p_l132_5f21fb8a24_2, local_t2p_l133_93c8fd8dd5_3, local_t2p_l134_a802cd0be7_4, local_t2p_l135_096085a258_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = _Cell("t")
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(False)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_7, value_8)
                _stmt_stack[-1].append(value_9)
                local_t2p_l136_ae846fa7aa_9 = value_9
                _roots.scopes[-1].append(local_t2p_l136_ae846fa7aa_9)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_11 = local_t2p_l136_ae846fa7aa_9
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell("___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:3701")
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell("getArchtype")
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(1.0)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell("")
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(True)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(True)
                _stmt_stack[-1].append(value_18)
                def value_19():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_9efdf695ef3d.fn____npm_cache_packages_77ff974cddf37ce0f2_e584770701(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_19()
                    return _Function(unit_9efdf695ef3d.fn____npm_cache_packages_77ff974cddf37ce0f2_e584770701, invoke, clone, state._function_code(unit_9efdf695ef3d.fn____npm_cache_packages_77ff974cddf37ce0f2_e584770701), (state, ))
                value_20 = _roots.keep(value_19())
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_13, value_14, value_15, value_16, value_17, value_18, value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                with _roots.heap.scope_context:
                    try:
                        value_26 = local_t2p_l133_93c8fd8dd5_3.get()
                        value_27 = _Cell(value_26)
                        value_28 = _Vector([value_27], 1)
                        local_t2p_l137_81d478ef98_28 = _roots.bind(_Cell(value_28))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_30 = _roots.keep(local_t2p_l137_81d478ef98_28)
                    value_31 = value_30
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell("getArchtype")
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(True)
                _stmt_stack[-1].append(value_34)
                value_35 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_23, value_25, value_32, value_33, value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_12, value_36)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_38 = local_t2p_l136_ae846fa7aa_9
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = _Cell(value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = 2.0
                value_43 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_42,))
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_41, value_44)
                value_46 = value_45
                value_47 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_46,))
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_48)
                if value_49:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_50 = local_t2p_l133_93c8fd8dd5_3.get()
                                local_t2p_l138_ca7e7b6362_50 = value_50
                                _roots.scopes[-1].append(local_t2p_l138_ca7e7b6362_50)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_52 = local_t2p_l138_ca7e7b6362_50
                                value_53 = _Cell(value_52)
                                _stmt_stack[-1].append(value_53)
                                value_54 = "set"
                                value_55 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_54,))
                                _stmt_stack[-1].append(value_55)
                                value_56 = _Cell(value_55)
                                _stmt_stack[-1].append(value_56)
                                value_57 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_53, value_56)
                                _stmt_stack[-1].append(value_57)
                                local_t2p_l139_5521bc3a57_57 = value_57
                                _roots.scopes[-1].append(local_t2p_l139_5521bc3a57_57)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_59 = local_t2p_l138_ca7e7b6362_50
                                value_60 = _Cell(value_59)
                                _stmt_stack[-1].append(value_60)
                                value_61 = local_t2p_l139_5521bc3a57_57
                                value_62 = _Cell(value_61)
                                _stmt_stack[-1].append(value_62)
                                value_63 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_60, value_62)
                                _stmt_stack[-1].append(value_63)
                                local_t2p_l140_e536a2cffc_63 = value_63
                                _roots.scopes[-1].append(local_t2p_l140_e536a2cffc_63)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_65 = local_t2p_l140_e536a2cffc_63
                            value_66 = _Cell(value_65)
                            _stmt_stack[-1].append(value_66)
                            value_67 = local_t2p_l138_ca7e7b6362_50
                            value_68 = _Cell(value_67)
                            _stmt_stack[-1].append(value_68)
                            value_69 = local_t2p_l139_5521bc3a57_57
                            value_70 = _Cell(value_69)
                            _stmt_stack[-1].append(value_70)
                            with _roots.heap.scope_context:
                                try:
                                    value_71 = local_t2p_l134_a802cd0be7_4.get()
                                    value_72 = _Cell(value_71)
                                    value_73 = local_t2p_l135_096085a258_5.get()
                                    value_74 = _Cell(value_73)
                                    value_75 = _Vector([value_72, value_74], 2)
                                    local_t2p_l141_870182163f_75 = _roots.bind(_Cell(value_75))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_77 = _roots.keep(local_t2p_l141_870182163f_75)
                                value_78 = value_77
                            value_79 = _Cell(value_78)
                            _stmt_stack[-1].append(value_79)
                            value_80 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_66, value_68, value_70, value_79)
                            _stmt_stack[-1].append(value_80)
                            value_81 = value_80
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_82 = local_t2p_l136_ae846fa7aa_9
                        value_83 = _Cell(value_82)
                        _stmt_stack[-1].append(value_83)
                        value_84 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_83)
                        _stmt_stack[-1].append(value_84)
                        value_85 = _Cell(value_84)
                        _stmt_stack[-1].append(value_85)
                        value_86 = 3.0
                        value_87 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_86,))
                        _stmt_stack[-1].append(value_87)
                        value_88 = _Cell(value_87)
                        _stmt_stack[-1].append(value_88)
                        value_89 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_85, value_88)
                        value_90 = value_89
                        value_91 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_90,))
                        _stmt_stack[-1].append(value_91)
                        value_92 = _Cell(value_91)
                        _stmt_stack[-1].append(value_92)
                        value_93 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_92)
                        if value_93:
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    try:
                                        value_94 = local_t2p_l133_93c8fd8dd5_3.get()
                                        local_t2p_l142_7614050236_94 = value_94
                                        _roots.scopes[-1].append(local_t2p_l142_7614050236_94)
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    with _roots.heap.statement_context:
                                        value_96 = local_t2p_l142_7614050236_94
                                        value_97 = _Cell(value_96)
                                        _stmt_stack[-1].append(value_97)
                                        value_98 = "add"
                                        value_99 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_98,))
                                        _stmt_stack[-1].append(value_99)
                                        value_100 = _Cell(value_99)
                                        _stmt_stack[-1].append(value_100)
                                        value_101 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_97, value_100)
                                        _stmt_stack[-1].append(value_101)
                                        local_t2p_l143_6d81c35155_101 = value_101
                                        _roots.scopes[-1].append(local_t2p_l143_6d81c35155_101)
                                    with _roots.heap.statement_context:
                                        value_103 = local_t2p_l142_7614050236_94
                                        value_104 = _Cell(value_103)
                                        _stmt_stack[-1].append(value_104)
                                        value_105 = local_t2p_l143_6d81c35155_101
                                        value_106 = _Cell(value_105)
                                        _stmt_stack[-1].append(value_106)
                                        value_107 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_104, value_106)
                                        _stmt_stack[-1].append(value_107)
                                        local_t2p_l144_afba9a0f90_107 = value_107
                                        _roots.scopes[-1].append(local_t2p_l144_afba9a0f90_107)
                                    value_109 = local_t2p_l144_afba9a0f90_107
                                    value_110 = _Cell(value_109)
                                    _stmt_stack[-1].append(value_110)
                                    value_111 = local_t2p_l142_7614050236_94
                                    value_112 = _Cell(value_111)
                                    _stmt_stack[-1].append(value_112)
                                    value_113 = local_t2p_l143_6d81c35155_101
                                    value_114 = _Cell(value_113)
                                    _stmt_stack[-1].append(value_114)
                                    with _roots.heap.scope_context:
                                        try:
                                            value_115 = local_t2p_l135_096085a258_5.get()
                                            value_116 = _Cell(value_115)
                                            value_117 = _Vector([value_116], 1)
                                            local_t2p_l145_0cd52f4c23_117 = _roots.bind(_Cell(value_117))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_119 = _roots.keep(local_t2p_l145_0cd52f4c23_117)
                                        value_120 = value_119
                                    value_121 = _Cell(value_120)
                                    _stmt_stack[-1].append(value_121)
                                    value_122 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_110, value_112, value_114, value_121)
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
                        else:
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    try:
                                        value_124 = local_t2p_l133_93c8fd8dd5_3.get()
                                        local_t2p_l146_e0c98ecf34_124 = value_124
                                        _roots.scopes[-1].append(local_t2p_l146_e0c98ecf34_124)
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    try:
                                        value_126 = local_t2p_l134_a802cd0be7_4.get()
                                        local_t2p_l147_f90dc91665_126 = value_126
                                        _roots.scopes[-1].append(local_t2p_l147_f90dc91665_126)
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    with _roots.heap.scope_context:
                                        try:
                                            value_128 = local_t2p_l135_096085a258_5.get()
                                            local_t2p_l148_6d4368a803_128 = value_128
                                            _roots.scopes[-1].append(local_t2p_l148_6d4368a803_128)
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        with _roots.heap.statement_context:
                                            value_130 = local_t2p_l146_e0c98ecf34_124
                                            value_131 = _Cell(value_130)
                                            _stmt_stack[-1].append(value_131)
                                            value_132 = local_t2p_l147_f90dc91665_126
                                            value_133 = _Cell(value_132)
                                            _stmt_stack[-1].append(value_133)
                                            value_134 = local_t2p_l148_6d4368a803_128
                                            value_135 = _Cell(value_134)
                                            _stmt_stack[-1].append(value_135)
                                            value_136 = _Cell(True)
                                            _stmt_stack[-1].append(value_136)
                                            value_137 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_131, value_133, value_135, value_136)
                                        value_138 = local_t2p_l148_6d4368a803_128
                                        value_139 = value_138
                                    value_140 = _roots.keep(value_139)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
            except (_Return, _Thrown) as _stmt_error:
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
                value_141 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_141)
                return value_141
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_c4cc03e3d2 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_c4cc03e3d2(state, local_t2p_l263_8a9df07565_0, local_t2p_l264_f5e4a8caf5_1, local_t2p_l265_b22032509d_2):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_c4cc03e3d2"
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_c4cc03e3d2, unit_232313f05355, unit_8bbb157562b1, unit_c3722fe670d9, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_c4cc03e3d2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_7 as unit_c3722fe670d9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_c4cc03e3d2 = True
    with state._heap.frame(state, (local_t2p_l263_8a9df07565_0, local_t2p_l264_f5e4a8caf5_1, local_t2p_l265_b22032509d_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = _Cell("___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:1900")
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell("die")
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(1.0)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell("")
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(True)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(True)
                _stmt_stack[-1].append(value_9)
                def value_10():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_c3722fe670d9.fn____npm_cache_packages_77ff974cddf37ce0f2_59eb871365(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_10()
                    return _Function(unit_c3722fe670d9.fn____npm_cache_packages_77ff974cddf37ce0f2_59eb871365, invoke, clone, state._function_code(unit_c3722fe670d9.fn____npm_cache_packages_77ff974cddf37ce0f2_59eb871365), (state, ))
                value_11 = _roots.keep(value_10())
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_4, value_5, value_6, value_7, value_8, value_9, value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                with _roots.heap.scope_context:
                    try:
                        value_17 = 2.0
                        value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_17,))
                        value_19 = _Cell(value_18)
                        value_20 = _Vector([value_19], 1)
                        local_t2p_l266_fee92970db_20 = _roots.bind(_Cell(value_20))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_22 = _roots.keep(local_t2p_l266_fee92970db_20)
                    value_23 = value_22
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell("die")
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(True)
                _stmt_stack[-1].append(value_26)
                value_27 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_14, value_16, value_24, value_25, value_26)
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
            try:
                value_28 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_28)
                return value_28
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_6674d5c380 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_6674d5c380(state, local_t2p_l654_678a640f03_0, local_t2p_l655_353af15445_1, local_t2p_l656_cd98ff9fb5_2):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_6674d5c380"
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_6674d5c380, unit_232313f05355, unit_29c5323b51b8, unit_36bf0d881db7, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_76991e6ba1af, unit_8bbb157562b1, unit_a28d0c353178, unit_d3902b21be09, unit_d79bc5f7d0bd, unit_e12c1b0cf352, unit_e2be5241c219, unit_e3b8b841a18a, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_6674d5c380:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_6 as unit_29c5323b51b8
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_5 as unit_36bf0d881db7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_4 as unit_76991e6ba1af
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_0 as unit_d3902b21be09
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_a as unit_e12c1b0cf352
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_e as unit_e2be5241c219
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_8 as unit_e3b8b841a18a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_6674d5c380 = True
    with state._heap.frame(state, (local_t2p_l654_678a640f03_0, local_t2p_l655_353af15445_1, local_t2p_l656_cd98ff9fb5_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = _Cell("proxyMap_")
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(True)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_4, value_5)
                _stmt_stack[-1].append(value_6)
                local_t2p_l657_7d4f4a1a81_6 = value_6
                _roots.scopes[-1].append(local_t2p_l657_7d4f4a1a81_6)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l657_7d4f4a1a81_6
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_9, value_11)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_13 = _Cell("prepareMapCopy")
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(True)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_13, value_14)
                _stmt_stack[-1].append(value_15)
                local_t2p_l658_63d3135f75_15 = value_15
                _roots.scopes[-1].append(local_t2p_l658_63d3135f75_15)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_17 = local_t2p_l658_63d3135f75_15
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_18, value_20)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_22 = _Cell("proxySet_")
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(True)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_22, value_23)
                _stmt_stack[-1].append(value_24)
                local_t2p_l659_baca5b472a_24 = value_24
                _roots.scopes[-1].append(local_t2p_l659_baca5b472a_24)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_26 = local_t2p_l659_baca5b472a_24
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_27, value_29)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_31 = _Cell("prepareSetCopy")
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(True)
                _stmt_stack[-1].append(value_32)
                value_33 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_31, value_32)
                _stmt_stack[-1].append(value_33)
                local_t2p_l660_4f8a1c8e3f_33 = value_33
                _roots.scopes[-1].append(local_t2p_l660_4f8a1c8e3f_33)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_35 = local_t2p_l660_4f8a1c8e3f_33
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_36, value_38)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_40 = _Cell("assertUnrevoked")
                _stmt_stack[-1].append(value_40)
                value_41 = _Cell(True)
                _stmt_stack[-1].append(value_41)
                value_42 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_40, value_41)
                _stmt_stack[-1].append(value_42)
                local_t2p_l661_e945fede9b_42 = value_42
                _roots.scopes[-1].append(local_t2p_l661_e945fede9b_42)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_44 = local_t2p_l661_e945fede9b_42
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_46)
                value_47 = _Cell(value_46)
                _stmt_stack[-1].append(value_47)
                value_48 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_45, value_47)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_49 = _Cell("DraftMap")
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell(True)
                _stmt_stack[-1].append(value_50)
                value_51 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_49, value_50)
                _stmt_stack[-1].append(value_51)
                local_t2p_l662_a458eb8ed8_51 = value_51
                _roots.scopes[-1].append(local_t2p_l662_a458eb8ed8_51)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_53 = _Cell("DraftSet")
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell(True)
                _stmt_stack[-1].append(value_54)
                value_55 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_53, value_54)
                _stmt_stack[-1].append(value_55)
                local_t2p_l663_97fcd78a94_55 = value_55
                _roots.scopes[-1].append(local_t2p_l663_97fcd78a94_55)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_57 = local_t2p_l657_7d4f4a1a81_6
                value_58 = _Cell(value_57)
                _stmt_stack[-1].append(value_58)
                value_59 = _Cell("proxyMap_")
                _stmt_stack[-1].append(value_59)
                value_60 = _Cell(2.0)
                _stmt_stack[-1].append(value_60)
                value_61 = _Cell("")
                _stmt_stack[-1].append(value_61)
                value_62 = _Cell(True)
                _stmt_stack[-1].append(value_62)
                value_63 = _Cell(True)
                _stmt_stack[-1].append(value_63)
                value_64 = local_t2p_l662_a458eb8ed8_51
                value_65 = _Cell(value_64)
                _stmt_stack[-1].append(value_65)
                def value_66(capture0):
                    def invoke(argument1, argument2, argument3, argument4):
                        return unit_e3b8b841a18a.fn____npm_cache_packages_77ff974cddf37ce0f2_9d1aacd80f(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                    def clone():
                        value_67 = capture0.get()
                        value_68 = _Cell(value_67)
                        return value_66(value_68)
                    return _Function(unit_e3b8b841a18a.fn____npm_cache_packages_77ff974cddf37ce0f2_9d1aacd80f, invoke, clone, state._function_code(unit_e3b8b841a18a.fn____npm_cache_packages_77ff974cddf37ce0f2_9d1aacd80f), (state, capture0,))
                value_69 = _roots.keep(value_66(value_65))
                value_70 = _Cell(value_69)
                _stmt_stack[-1].append(value_70)
                value_71 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_59, value_60, value_61, value_62, value_63, value_70)
                _stmt_stack[-1].append(value_71)
                value_72 = _Cell(value_71)
                _stmt_stack[-1].append(value_72)
                value_73 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_58, value_72)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_74 = local_t2p_l658_63d3135f75_15
                value_75 = _Cell(value_74)
                _stmt_stack[-1].append(value_75)
                value_76 = _Cell("prepareMapCopy")
                _stmt_stack[-1].append(value_76)
                value_77 = _Cell(1.0)
                _stmt_stack[-1].append(value_77)
                value_78 = _Cell("")
                _stmt_stack[-1].append(value_78)
                value_79 = _Cell(True)
                _stmt_stack[-1].append(value_79)
                value_80 = _Cell(True)
                _stmt_stack[-1].append(value_80)
                def value_81():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_e2be5241c219.fn____npm_cache_packages_77ff974cddf37ce0f2_a4cb0ccb36(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_81()
                    return _Function(unit_e2be5241c219.fn____npm_cache_packages_77ff974cddf37ce0f2_a4cb0ccb36, invoke, clone, state._function_code(unit_e2be5241c219.fn____npm_cache_packages_77ff974cddf37ce0f2_a4cb0ccb36), (state, ))
                value_82 = _roots.keep(value_81())
                value_83 = _Cell(value_82)
                _stmt_stack[-1].append(value_83)
                value_84 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_76, value_77, value_78, value_79, value_80, value_83)
                _stmt_stack[-1].append(value_84)
                value_85 = _Cell(value_84)
                _stmt_stack[-1].append(value_85)
                value_86 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_75, value_85)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_87 = local_t2p_l659_baca5b472a_24
                value_88 = _Cell(value_87)
                _stmt_stack[-1].append(value_88)
                value_89 = _Cell("proxySet_")
                _stmt_stack[-1].append(value_89)
                value_90 = _Cell(2.0)
                _stmt_stack[-1].append(value_90)
                value_91 = _Cell("")
                _stmt_stack[-1].append(value_91)
                value_92 = _Cell(True)
                _stmt_stack[-1].append(value_92)
                value_93 = _Cell(True)
                _stmt_stack[-1].append(value_93)
                value_94 = local_t2p_l663_97fcd78a94_55
                value_95 = _Cell(value_94)
                _stmt_stack[-1].append(value_95)
                def value_96(capture0):
                    def invoke(argument1, argument2, argument3, argument4):
                        return unit_d3902b21be09.fn____npm_cache_packages_77ff974cddf37ce0f2_baf53e4f60(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                    def clone():
                        value_97 = capture0.get()
                        value_98 = _Cell(value_97)
                        return value_96(value_98)
                    return _Function(unit_d3902b21be09.fn____npm_cache_packages_77ff974cddf37ce0f2_baf53e4f60, invoke, clone, state._function_code(unit_d3902b21be09.fn____npm_cache_packages_77ff974cddf37ce0f2_baf53e4f60), (state, capture0,))
                value_99 = _roots.keep(value_96(value_95))
                value_100 = _Cell(value_99)
                _stmt_stack[-1].append(value_100)
                value_101 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_89, value_90, value_91, value_92, value_93, value_100)
                _stmt_stack[-1].append(value_101)
                value_102 = _Cell(value_101)
                _stmt_stack[-1].append(value_102)
                value_103 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_88, value_102)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_104 = local_t2p_l660_4f8a1c8e3f_33
                value_105 = _Cell(value_104)
                _stmt_stack[-1].append(value_105)
                value_106 = _Cell("prepareSetCopy")
                _stmt_stack[-1].append(value_106)
                value_107 = _Cell(1.0)
                _stmt_stack[-1].append(value_107)
                value_108 = _Cell("")
                _stmt_stack[-1].append(value_108)
                value_109 = _Cell(True)
                _stmt_stack[-1].append(value_109)
                value_110 = _Cell(True)
                _stmt_stack[-1].append(value_110)
                def value_111():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_29c5323b51b8.fn____npm_cache_packages_77ff974cddf37ce0f2_3f7556be42(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_111()
                    return _Function(unit_29c5323b51b8.fn____npm_cache_packages_77ff974cddf37ce0f2_3f7556be42, invoke, clone, state._function_code(unit_29c5323b51b8.fn____npm_cache_packages_77ff974cddf37ce0f2_3f7556be42), (state, ))
                value_112 = _roots.keep(value_111())
                value_113 = _Cell(value_112)
                _stmt_stack[-1].append(value_113)
                value_114 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_106, value_107, value_108, value_109, value_110, value_113)
                _stmt_stack[-1].append(value_114)
                value_115 = _Cell(value_114)
                _stmt_stack[-1].append(value_115)
                value_116 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_105, value_115)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_117 = local_t2p_l661_e945fede9b_42
                value_118 = _Cell(value_117)
                _stmt_stack[-1].append(value_118)
                value_119 = _Cell("assertUnrevoked")
                _stmt_stack[-1].append(value_119)
                value_120 = _Cell(1.0)
                _stmt_stack[-1].append(value_120)
                value_121 = _Cell("")
                _stmt_stack[-1].append(value_121)
                value_122 = _Cell(True)
                _stmt_stack[-1].append(value_122)
                value_123 = _Cell(True)
                _stmt_stack[-1].append(value_123)
                def value_124():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_76991e6ba1af.fn____npm_cache_packages_77ff974cddf37ce0f2_2ab9d91695(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_124()
                    return _Function(unit_76991e6ba1af.fn____npm_cache_packages_77ff974cddf37ce0f2_2ab9d91695, invoke, clone, state._function_code(unit_76991e6ba1af.fn____npm_cache_packages_77ff974cddf37ce0f2_2ab9d91695), (state, ))
                value_125 = _roots.keep(value_124())
                value_126 = _Cell(value_125)
                _stmt_stack[-1].append(value_126)
                value_127 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_119, value_120, value_121, value_122, value_123, value_126)
                _stmt_stack[-1].append(value_127)
                value_128 = _Cell(value_127)
                _stmt_stack[-1].append(value_128)
                value_129 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_118, value_128)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_130 = local_t2p_l662_a458eb8ed8_51
                value_131 = _Cell(value_130)
                _stmt_stack[-1].append(value_131)
                value_132 = local_t2p_l658_63d3135f75_15
                value_133 = _Cell(value_132)
                _stmt_stack[-1].append(value_133)
                value_134 = local_t2p_l661_e945fede9b_42
                value_135 = _Cell(value_134)
                _stmt_stack[-1].append(value_135)
                value_136 = fn____npm_cache_packages_77ff974cddf37ce0f2_335b9f88b5(state, value_133, value_135)
                _stmt_stack[-1].append(value_136)
                value_137 = _Cell(value_136)
                _stmt_stack[-1].append(value_137)
                value_138 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_131, value_137)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_139 = local_t2p_l663_97fcd78a94_55
                value_140 = _Cell(value_139)
                _stmt_stack[-1].append(value_140)
                value_141 = local_t2p_l660_4f8a1c8e3f_33
                value_142 = _Cell(value_141)
                _stmt_stack[-1].append(value_142)
                value_143 = local_t2p_l661_e945fede9b_42
                value_144 = _Cell(value_143)
                _stmt_stack[-1].append(value_144)
                value_145 = unit_36bf0d881db7.fn____npm_cache_packages_77ff974cddf37ce0f2_5a432db50c(state, value_142, value_144)
                _stmt_stack[-1].append(value_145)
                value_146 = _Cell(value_145)
                _stmt_stack[-1].append(value_146)
                value_147 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_140, value_146)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_148 = _Cell("___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:6783")
                _stmt_stack[-1].append(value_148)
                value_149 = _Cell("loadPlugin")
                _stmt_stack[-1].append(value_149)
                value_150 = _Cell(2.0)
                _stmt_stack[-1].append(value_150)
                value_151 = _Cell("")
                _stmt_stack[-1].append(value_151)
                value_152 = _Cell(True)
                _stmt_stack[-1].append(value_152)
                value_153 = _Cell(True)
                _stmt_stack[-1].append(value_153)
                def value_154():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_e12c1b0cf352.fn____npm_cache_packages_77ff974cddf37ce0f2_84cae6f95b(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_154()
                    return _Function(unit_e12c1b0cf352.fn____npm_cache_packages_77ff974cddf37ce0f2_84cae6f95b, invoke, clone, state._function_code(unit_e12c1b0cf352.fn____npm_cache_packages_77ff974cddf37ce0f2_84cae6f95b), (state, ))
                value_155 = _roots.keep(value_154())
                value_156 = _Cell(value_155)
                _stmt_stack[-1].append(value_156)
                value_157 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_148, value_149, value_150, value_151, value_152, value_153, value_156)
                _stmt_stack[-1].append(value_157)
                value_158 = _Cell(value_157)
                _stmt_stack[-1].append(value_158)
                value_159 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_159)
                value_160 = _Cell(value_159)
                _stmt_stack[-1].append(value_160)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_161 = "MapSet"
                        value_162 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_161,))
                        _stmt_stack[-1].append(value_162)
                        value_163 = _Cell(value_162)
                        _stmt_stack[-1].append(value_163)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_164 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                _stmt_stack[-1].append(value_164)
                                local_t2p_l664_0e5f0726fa_164 = value_164
                                _roots.scopes[-1].append(local_t2p_l664_0e5f0726fa_164)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_166 = local_t2p_l664_0e5f0726fa_164
                                value_167 = _Cell(value_166)
                                _stmt_stack[-1].append(value_167)
                                value_168 = _Cell("proxyMap_")
                                _stmt_stack[-1].append(value_168)
                                value_169 = local_t2p_l657_7d4f4a1a81_6
                                value_170 = _Cell(value_169)
                                _stmt_stack[-1].append(value_170)
                                value_171 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_170)
                                _stmt_stack[-1].append(value_171)
                                value_172 = _Cell(value_171)
                                _stmt_stack[-1].append(value_172)
                                value_173 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_167, value_168, value_172)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_174 = local_t2p_l664_0e5f0726fa_164
                                value_175 = _Cell(value_174)
                                _stmt_stack[-1].append(value_175)
                                value_176 = _Cell("proxySet_")
                                _stmt_stack[-1].append(value_176)
                                value_177 = local_t2p_l659_baca5b472a_24
                                value_178 = _Cell(value_177)
                                _stmt_stack[-1].append(value_178)
                                value_179 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_178)
                                _stmt_stack[-1].append(value_179)
                                value_180 = _Cell(value_179)
                                _stmt_stack[-1].append(value_180)
                                value_181 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_175, value_176, value_180)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_182 = local_t2p_l664_0e5f0726fa_164
                            value_183 = value_182
                        value_184 = _Cell(value_183)
                        _stmt_stack[-1].append(value_184)
                        value_185 = _roots.keep(_Vector([value_163, value_184], 2))
                        local_t2p_l665_f03452befc_185 = _roots.bind(_Cell(value_185))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_187 = _roots.keep(local_t2p_l665_f03452befc_185)
                    value_188 = value_187
                value_189 = _Cell(value_188)
                _stmt_stack[-1].append(value_189)
                value_190 = _Cell("loadPlugin")
                _stmt_stack[-1].append(value_190)
                value_191 = _Cell(True)
                _stmt_stack[-1].append(value_191)
                value_192 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_158, value_160, value_189, value_190, value_191)
                _stmt_stack[-1].append(value_192)
            except (_Return, _Thrown) as _stmt_error:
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
                value_193 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_193)
                return value_193
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_a612aa5442 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_a612aa5442(state, local_t2p_l764_cc48d4c60a_0, local_t2p_l765_375e29e749_1, local_t2p_l766_b9767ceb6a_2, local_t2p_l767_4e0b331f2b_3):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_a612aa5442"
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_a612aa5442, unit_609a8d483fcd, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_a612aa5442:
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_c as unit_609a8d483fcd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_a612aa5442 = True
    with state._heap.frame(state, (local_t2p_l764_cc48d4c60a_0, local_t2p_l765_375e29e749_1, local_t2p_l766_b9767ceb6a_2, local_t2p_l767_4e0b331f2b_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l767_4e0b331f2b_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l764_cc48d4c60a_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l765_375e29e749_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l766_b9767ceb6a_2.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l767_4e0b331f2b_3.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(0.0)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_14, value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_609a8d483fcd.fn____npm_cache_packages_77ff974cddf37ce0f2_91dd9c2b38(state, value_6, value_8, value_10, value_12, value_17)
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

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_e13e12332e = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_e13e12332e(state, local_t2p_l801_04995216b3_0, local_t2p_l802_ff0ab0d4d6_1, local_t2p_l803_d977491218_2, local_t2p_l804_35ac0914a3_3, local_t2p_l805_7b21692dbc_4, local_t2p_l806_16615175a1_5):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_e13e12332e"
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_e13e12332e, unit_232313f05355, unit_ac73ed8aef22, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_e13e12332e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_e13e12332e = True
    with state._heap.frame(state, (local_t2p_l801_04995216b3_0, local_t2p_l802_ff0ab0d4d6_1, local_t2p_l803_d977491218_2, local_t2p_l804_35ac0914a3_3, local_t2p_l805_7b21692dbc_4, local_t2p_l806_16615175a1_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l802_ff0ab0d4d6_1.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_11 = local_t2p_l806_16615175a1_5.get()
                        _stmt_stack[-1].append(value_11)
                        value_12 = _Cell(value_11)
                        _stmt_stack[-1].append(value_12)
                        value_13 = local_t2p_l801_04995216b3_0.get()
                        _stmt_stack[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = local_t2p_l806_16615175a1_5.get()
                        _stmt_stack[-1].append(value_15)
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_14, value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = local_t2p_l801_04995216b3_0.get()
                        _stmt_stack[-1].append(value_19)
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = _roots.keep(_Vector([value_12, value_18, value_20], 3))
                        local_t2p_l807_11a7516021_21 = _roots.bind(_Cell(value_21))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_23 = _roots.keep(local_t2p_l807_11a7516021_21)
                    value_24 = value_23
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell("iter")
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(True)
                _stmt_stack[-1].append(value_27)
                value_28 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_8, value_10, value_25, value_26, value_27)
                _stmt_stack[-1].append(value_28)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_17354b0594 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_17354b0594(state, local_t2p_l865_9958778c42_0, local_t2p_l866_cb98f1d38d_1, local_t2p_l867_d5f4830ac0_2, local_t2p_l868_2819ecb2dc_3):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_17354b0594"
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_17354b0594, unit_c5fed1039dd5, unit_e2be5241c219
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_17354b0594:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_e as unit_e2be5241c219
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_17354b0594 = True
    with state._heap.frame(state, (local_t2p_l865_9958778c42_0, local_t2p_l866_cb98f1d38d_1, local_t2p_l867_d5f4830ac0_2, local_t2p_l868_2819ecb2dc_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l866_cb98f1d38d_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l868_2819ecb2dc_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l865_9958778c42_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l868_2819ecb2dc_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l868_2819ecb2dc_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_e2be5241c219.fn____npm_cache_packages_77ff974cddf37ce0f2_aac2773671(state, value_6, value_8, value_10, value_15, value_20)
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

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_c66d031a40 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_c66d031a40(state, local_t2p_l899_4fde799f57_0, local_t2p_l900_89fe1ccc52_1, local_t2p_l901_5009d65922_2, local_t2p_l902_a41dcfb6d4_3, local_t2p_l903_d57d2019b6_4, local_t2p_l904_e7b9d7ae21_5, local_t2p_l905_9650a0a178_6, local_t2p_l906_90092b2cc7_7):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_c66d031a40"
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_c66d031a40, unit_c5fed1039dd5, unit_f240a93cc29d
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_c66d031a40:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_2 as unit_f240a93cc29d
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_c66d031a40 = True
    with state._heap.frame(state, (local_t2p_l899_4fde799f57_0, local_t2p_l900_89fe1ccc52_1, local_t2p_l901_5009d65922_2, local_t2p_l902_a41dcfb6d4_3, local_t2p_l903_d57d2019b6_4, local_t2p_l904_e7b9d7ae21_5, local_t2p_l905_9650a0a178_6, local_t2p_l906_90092b2cc7_7,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l899_4fde799f57_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l900_89fe1ccc52_1.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l901_5009d65922_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l902_a41dcfb6d4_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l906_90092b2cc7_7.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l903_d57d2019b6_4.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l904_e7b9d7ae21_5.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = local_t2p_l906_90092b2cc7_7.get()
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(0.0)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_24, value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = local_t2p_l906_90092b2cc7_7.get()
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(1.0)
                _stmt_stack[-1].append(value_30)
                value_31 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_29, value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = unit_f240a93cc29d.fn____npm_cache_packages_77ff974cddf37ce0f2_ce4eee361b(state, value_10, value_12, value_14, value_16, value_18, value_20, value_22, value_27, value_32)
                _stmt_stack[-1].append(value_33)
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
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_db4b19a90d = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_db4b19a90d(state, local_t2p_l1187_2a81d63ded_0, local_t2p_l1188_6e0034f751_1, local_t2p_l1189_3bb59b895a_2, local_t2p_l1190_7168b3a1f4_3, local_t2p_l1191_f17017950f_4, local_t2p_l1192_c7aab0fa79_5, local_t2p_l1193_dbd913d0dd_6):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_db4b19a90d"
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_db4b19a90d, unit_014911dcc996, unit_232313f05355, unit_8bbb157562b1, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_c3722fe670d9, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_db4b19a90d:
        from pcc_npm_immer.units.dist import immer_de4d652390 as unit_014911dcc996
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_7 as unit_c3722fe670d9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_db4b19a90d = True
    with state._heap.frame(state, (local_t2p_l1187_2a81d63ded_0, local_t2p_l1188_6e0034f751_1, local_t2p_l1189_3bb59b895a_2, local_t2p_l1190_7168b3a1f4_3, local_t2p_l1191_f17017950f_4, local_t2p_l1192_c7aab0fa79_5, local_t2p_l1193_dbd913d0dd_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_8 = state.global____npm_cache_packages_77ff974cddf37ce0f2_c16c6dda3f.get()
                        _stmt_stack[-1].append(value_8)
                        value_9 = _Cell(value_8)
                        _stmt_stack[-1].append(value_9)
                        value_10 = _Cell("NODE_ENV")
                        _stmt_stack[-1].append(value_10)
                        value_11 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_9, value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = _Cell(value_11)
                        _stmt_stack[-1].append(value_12)
                        value_13 = "production"
                        value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_13,))
                        _stmt_stack[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_12, value_15)
                        value_17 = not (value_16)
                        value_18 = value_17
                        value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_18,))
                        _stmt_stack[-1].append(value_19)
                        local_t2p_l1194_eb8a6869ea_19 = _roots.bind(_Cell(value_19))
                    except (_Return, _Thrown) as _stmt_error:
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
                                value_21 = True
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            if not value_21:
                                break
                            try:
                                _stmt_stack.append([])
                                try:
                                    value_22 = local_t2p_l1194_eb8a6869ea_19.get()
                                    _stmt_stack[-1].append(value_22)
                                    value_23 = _Cell(value_22)
                                    _stmt_stack[-1].append(value_23)
                                    value_24 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_23)
                                    if value_24:
                                        def value_25():
                                            _stmt_stack.append([])
                                            try:
                                                value_26 = local_t2p_l1192_c7aab0fa79_5.get()
                                                _stmt_stack[-1].append(value_26)
                                                value_27 = _Cell(value_26)
                                                _stmt_stack[-1].append(value_27)
                                                value_28 = "length"
                                                value_29 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_28,))
                                                _stmt_stack[-1].append(value_29)
                                                value_30 = _Cell(value_29)
                                                _stmt_stack[-1].append(value_30)
                                                value_31 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_27, value_30)
                                                value_32 = not (value_31)
                                                value_33 = value_32
                                                value_34 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_33,))
                                                _stmt_stack[-1].append(value_34)
                                                local_t2p_l1194_eb8a6869ea_19.value = value_34
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_25()
                                    else:
                                        def value_35():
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
                                        value_35()
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_36 = local_t2p_l1194_eb8a6869ea_19.get()
                                    _stmt_stack[-1].append(value_36)
                                    value_37 = _Cell(value_36)
                                    _stmt_stack[-1].append(value_37)
                                    value_38 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_37)
                                    if value_38:
                                        def value_39():
                                            with _roots.heap.statement_context:
                                                value_40 = _Cell("isNaN")
                                                _stmt_stack[-1].append(value_40)
                                                value_41 = _Cell(True)
                                                _stmt_stack[-1].append(value_41)
                                                value_42 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_40, value_41)
                                                _stmt_stack[-1].append(value_42)
                                                value_43 = _Cell(value_42)
                                                _stmt_stack[-1].append(value_43)
                                                value_44 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                _stmt_stack[-1].append(value_44)
                                                value_45 = _Cell(value_44)
                                                _stmt_stack[-1].append(value_45)
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_46 = _Cell("parseInt")
                                                        _stmt_stack[-1].append(value_46)
                                                        value_47 = _Cell(True)
                                                        _stmt_stack[-1].append(value_47)
                                                        value_48 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_46, value_47)
                                                        _stmt_stack[-1].append(value_48)
                                                        value_49 = _Cell(value_48)
                                                        _stmt_stack[-1].append(value_49)
                                                        value_50 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                        _stmt_stack[-1].append(value_50)
                                                        value_51 = _Cell(value_50)
                                                        _stmt_stack[-1].append(value_51)
                                                        with _roots.heap.scope_context:
                                                            try:
                                                                value_52 = local_t2p_l1192_c7aab0fa79_5.get()
                                                                value_53 = _Cell(value_52)
                                                                value_54 = _Vector([value_53], 1)
                                                                local_t2p_l1195_3eea0226e0_54 = _roots.bind(_Cell(value_54))
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            value_56 = _roots.keep(local_t2p_l1195_3eea0226e0_54)
                                                            value_57 = value_56
                                                        value_58 = _Cell(value_57)
                                                        _stmt_stack[-1].append(value_58)
                                                        value_59 = _Cell("parseInt")
                                                        _stmt_stack[-1].append(value_59)
                                                        value_60 = _Cell(True)
                                                        _stmt_stack[-1].append(value_60)
                                                        value_61 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_49, value_51, value_58, value_59, value_60)
                                                        _stmt_stack[-1].append(value_61)
                                                        value_62 = _Cell(value_61)
                                                        _stmt_stack[-1].append(value_62)
                                                        value_63 = _roots.keep(_Vector([value_62], 1))
                                                        local_t2p_l1196_a0afc2fcaa_63 = _roots.bind(_Cell(value_63))
                                                    value_65 = _roots.keep(local_t2p_l1196_a0afc2fcaa_63)
                                                    value_66 = value_65
                                                value_67 = _Cell(value_66)
                                                _stmt_stack[-1].append(value_67)
                                                value_68 = _Cell("isNaN")
                                                _stmt_stack[-1].append(value_68)
                                                value_69 = _Cell(True)
                                                _stmt_stack[-1].append(value_69)
                                                value_70 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_43, value_45, value_67, value_68, value_69)
                                                _stmt_stack[-1].append(value_70)
                                                local_t2p_l1194_eb8a6869ea_19.value = value_70
                                        value_39()
                                    else:
                                        def value_71():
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
                                        value_71()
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
                    value_72 = local_t2p_l1194_eb8a6869ea_19.get()
                    _stmt_stack[-1].append(value_72)
                    value_73 = value_72
                value_74 = _Cell(value_73)
                _stmt_stack[-1].append(value_74)
                value_75 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_74)
                if value_75:
                    _stmt_stack.append([])
                    try:
                        value_76 = _Cell("___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:1900")
                        _stmt_stack[-1].append(value_76)
                        value_77 = _Cell("die")
                        _stmt_stack[-1].append(value_77)
                        value_78 = _Cell(1.0)
                        _stmt_stack[-1].append(value_78)
                        value_79 = _Cell("")
                        _stmt_stack[-1].append(value_79)
                        value_80 = _Cell(True)
                        _stmt_stack[-1].append(value_80)
                        value_81 = _Cell(True)
                        _stmt_stack[-1].append(value_81)
                        def value_82():
                            def invoke(argument0, argument1, argument2, argument3):
                                return unit_c3722fe670d9.fn____npm_cache_packages_77ff974cddf37ce0f2_59eb871365(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                            def clone():
                                return value_82()
                            return _Function(unit_c3722fe670d9.fn____npm_cache_packages_77ff974cddf37ce0f2_59eb871365, invoke, clone, state._function_code(unit_c3722fe670d9.fn____npm_cache_packages_77ff974cddf37ce0f2_59eb871365), (state, ))
                        value_83 = _roots.keep(value_82())
                        value_84 = _Cell(value_83)
                        _stmt_stack[-1].append(value_84)
                        value_85 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_76, value_77, value_78, value_79, value_80, value_81, value_84)
                        _stmt_stack[-1].append(value_85)
                        value_86 = _Cell(value_85)
                        _stmt_stack[-1].append(value_86)
                        value_87 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_87)
                        value_88 = _Cell(value_87)
                        _stmt_stack[-1].append(value_88)
                        with _roots.heap.scope_context:
                            try:
                                value_89 = 14.0
                                value_90 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_89,))
                                value_91 = _Cell(value_90)
                                value_92 = _Vector([value_91], 1)
                                local_t2p_l1197_7d28133d04_92 = _roots.bind(_Cell(value_92))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_94 = _roots.keep(local_t2p_l1197_7d28133d04_92)
                            value_95 = value_94
                        value_96 = _Cell(value_95)
                        _stmt_stack[-1].append(value_96)
                        value_97 = _Cell("die")
                        _stmt_stack[-1].append(value_97)
                        value_98 = _Cell(True)
                        _stmt_stack[-1].append(value_98)
                        value_99 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_86, value_88, value_96, value_97, value_98)
                        _stmt_stack[-1].append(value_99)
                    except (_Return, _Thrown) as _stmt_error:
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
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_100 = state.global____npm_cache_packages_77ff974cddf37ce0f2_e85b3a9bbe.get()
                        _stmt_stack[-1].append(value_100)
                        value_101 = _Cell(value_100)
                        _stmt_stack[-1].append(value_101)
                        value_102 = _Cell("objectTraps")
                        _stmt_stack[-1].append(value_102)
                        value_103 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_101, value_102)
                        _stmt_stack[-1].append(value_103)
                        value_104 = _Cell(value_103)
                        _stmt_stack[-1].append(value_104)
                        value_105 = _Cell("set")
                        _stmt_stack[-1].append(value_105)
                        value_106 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_104, value_105)
                        _stmt_stack[-1].append(value_106)
                        local_t2p_l1198_5d4ea10ee2_106 = value_106
                        _roots.scopes[-1].append(local_t2p_l1198_5d4ea10ee2_106)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_108 = local_t2p_l1198_5d4ea10ee2_106
                        value_109 = _Cell(value_108)
                        _stmt_stack[-1].append(value_109)
                        value_110 = "call"
                        value_111 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_110,))
                        _stmt_stack[-1].append(value_111)
                        value_112 = _Cell(value_111)
                        _stmt_stack[-1].append(value_112)
                        value_113 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_109, value_112)
                        _stmt_stack[-1].append(value_113)
                        local_t2p_l1199_490996e109_113 = value_113
                        _roots.scopes[-1].append(local_t2p_l1199_490996e109_113)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_115 = local_t2p_l1198_5d4ea10ee2_106
                        value_116 = _Cell(value_115)
                        _stmt_stack[-1].append(value_116)
                        value_117 = local_t2p_l1199_490996e109_113
                        value_118 = _Cell(value_117)
                        _stmt_stack[-1].append(value_118)
                        value_119 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_116, value_118)
                        _stmt_stack[-1].append(value_119)
                        local_t2p_l1200_450631a926_119 = value_119
                        _roots.scopes[-1].append(local_t2p_l1200_450631a926_119)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_121 = local_t2p_l1200_450631a926_119
                    value_122 = _Cell(value_121)
                    _stmt_stack[-1].append(value_122)
                    value_123 = local_t2p_l1198_5d4ea10ee2_106
                    value_124 = _Cell(value_123)
                    _stmt_stack[-1].append(value_124)
                    value_125 = local_t2p_l1199_490996e109_113
                    value_126 = _Cell(value_125)
                    _stmt_stack[-1].append(value_126)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_127 = local_t2p_l1190_7168b3a1f4_3.get()
                            _stmt_stack[-1].append(value_127)
                            value_128 = _Cell(value_127)
                            _stmt_stack[-1].append(value_128)
                            value_129 = local_t2p_l1191_f17017950f_4.get()
                            _stmt_stack[-1].append(value_129)
                            value_130 = _Cell(value_129)
                            _stmt_stack[-1].append(value_130)
                            value_131 = 0.0
                            value_132 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_131,))
                            _stmt_stack[-1].append(value_132)
                            value_133 = _Cell(value_132)
                            _stmt_stack[-1].append(value_133)
                            value_134 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_130, value_133)
                            _stmt_stack[-1].append(value_134)
                            value_135 = _Cell(value_134)
                            _stmt_stack[-1].append(value_135)
                            value_136 = local_t2p_l1192_c7aab0fa79_5.get()
                            _stmt_stack[-1].append(value_136)
                            value_137 = _Cell(value_136)
                            _stmt_stack[-1].append(value_137)
                            value_138 = local_t2p_l1193_dbd913d0dd_6.get()
                            _stmt_stack[-1].append(value_138)
                            value_139 = _Cell(value_138)
                            _stmt_stack[-1].append(value_139)
                            value_140 = local_t2p_l1191_f17017950f_4.get()
                            _stmt_stack[-1].append(value_140)
                            value_141 = _Cell(value_140)
                            _stmt_stack[-1].append(value_141)
                            value_142 = 0.0
                            value_143 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_142,))
                            _stmt_stack[-1].append(value_143)
                            value_144 = _Cell(value_143)
                            _stmt_stack[-1].append(value_144)
                            value_145 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_141, value_144)
                            _stmt_stack[-1].append(value_145)
                            value_146 = _Cell(value_145)
                            _stmt_stack[-1].append(value_146)
                            value_147 = _roots.keep(_Vector([value_128, value_135, value_137, value_139, value_146], 5))
                            local_t2p_l1201_bfcf2f5176_147 = _roots.bind(_Cell(value_147))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_149 = _roots.keep(local_t2p_l1201_bfcf2f5176_147)
                        value_150 = value_149
                    value_151 = _Cell(value_150)
                    _stmt_stack[-1].append(value_151)
                    value_152 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_122, value_124, value_126, value_151)
                    _stmt_stack[-1].append(value_152)
                    value_153 = value_152
                _roots.operands[0].append(value_153)
                return value_153
            except (_Return, _Thrown) as _stmt_error:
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
                value_154 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_154)
                return value_154
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_7de31e3807 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_7de31e3807(state, local_t2p_l2504_d6031db121_0, local_t2p_l2505_1c3aa28386_1, local_t2p_l2506_34ed1a4d15_2, local_t2p_l2507_bb95c5d350_3, local_t2p_l2508_dd3d0ef52f_4, local_t2p_l2509_1ef07e09bb_5):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_7de31e3807"
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_7de31e3807, unit_3d0c4d3b503e, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_7de31e3807:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_7de31e3807 = True
    with state._heap.frame(state, (local_t2p_l2504_d6031db121_0, local_t2p_l2505_1c3aa28386_1, local_t2p_l2506_34ed1a4d15_2, local_t2p_l2507_bb95c5d350_3, local_t2p_l2508_dd3d0ef52f_4, local_t2p_l2509_1ef07e09bb_5,)) as _roots:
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
                local_t2p_l2510_bf52f78d02_9 = value_9
                _roots.scopes[-1].append(local_t2p_l2510_bf52f78d02_9)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                local_t2p_l2511_967afc32c6_13 = value_13
                _roots.scopes[-1].append(local_t2p_l2511_967afc32c6_13)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_15 = local_t2p_l2510_bf52f78d02_9
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_17 = local_t2p_l2506_34ed1a4d15_2.get()
                        _stmt_stack[-1].append(value_17)
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_18)
                        _stmt_stack[-1].append(value_19)
                        local_t2p_l2512_7a89aa214d_19 = value_19
                        _roots.scopes[-1].append(local_t2p_l2512_7a89aa214d_19)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_21 = local_t2p_l2512_7a89aa214d_19
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = "next"
                        value_24 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_23,))
                        _stmt_stack[-1].append(value_24)
                        value_25 = _Cell(value_24)
                        _stmt_stack[-1].append(value_25)
                        value_26 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_22, value_25)
                        _stmt_stack[-1].append(value_26)
                        local_t2p_l2513_fb6ed2aafc_26 = value_26
                        _roots.scopes[-1].append(local_t2p_l2513_fb6ed2aafc_26)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_28 = local_t2p_l2512_7a89aa214d_19
                        value_29 = _Cell(value_28)
                        _stmt_stack[-1].append(value_29)
                        value_30 = local_t2p_l2513_fb6ed2aafc_26
                        value_31 = _Cell(value_30)
                        _stmt_stack[-1].append(value_31)
                        value_32 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_29, value_31)
                        _stmt_stack[-1].append(value_32)
                        local_t2p_l2514_d404c8bb22_32 = value_32
                        _roots.scopes[-1].append(local_t2p_l2514_d404c8bb22_32)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_34 = local_t2p_l2514_d404c8bb22_32
                    value_35 = _Cell(value_34)
                    _stmt_stack[-1].append(value_35)
                    value_36 = local_t2p_l2512_7a89aa214d_19
                    value_37 = _Cell(value_36)
                    _stmt_stack[-1].append(value_37)
                    value_38 = local_t2p_l2513_fb6ed2aafc_26
                    value_39 = _Cell(value_38)
                    _stmt_stack[-1].append(value_39)
                    with _roots.heap.scope_context:
                        try:
                            value_40 = _Vector([], 0)
                            local_t2p_l2515_c880718888_40 = _roots.bind(_Cell(value_40))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_42 = _roots.keep(local_t2p_l2515_c880718888_40)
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
                value_49 = local_t2p_l2510_bf52f78d02_9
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
                        value_57 = local_t2p_l2510_bf52f78d02_9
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
                value_60 = local_t2p_l2511_967afc32c6_13
                value_61 = _Cell(value_60)
                _stmt_stack[-1].append(value_61)
                with _roots.heap.scope_context:
                    try:
                        value_62 = local_t2p_l2505_1c3aa28386_1.get()
                        local_t2p_l2516_1a41a36510_62 = value_62
                        _roots.scopes[-1].append(local_t2p_l2516_1a41a36510_62)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_64 = local_t2p_l2516_1a41a36510_62
                        value_65 = _Cell(value_64)
                        _stmt_stack[-1].append(value_65)
                        value_66 = "get"
                        value_67 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_66,))
                        _stmt_stack[-1].append(value_67)
                        value_68 = _Cell(value_67)
                        _stmt_stack[-1].append(value_68)
                        value_69 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_65, value_68)
                        _stmt_stack[-1].append(value_69)
                        local_t2p_l2517_e2a291c2ea_69 = value_69
                        _roots.scopes[-1].append(local_t2p_l2517_e2a291c2ea_69)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_71 = local_t2p_l2516_1a41a36510_62
                        value_72 = _Cell(value_71)
                        _stmt_stack[-1].append(value_72)
                        value_73 = local_t2p_l2517_e2a291c2ea_69
                        value_74 = _Cell(value_73)
                        _stmt_stack[-1].append(value_74)
                        value_75 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_72, value_74)
                        _stmt_stack[-1].append(value_75)
                        local_t2p_l2518_949e473cf3_75 = value_75
                        _roots.scopes[-1].append(local_t2p_l2518_949e473cf3_75)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_77 = local_t2p_l2518_949e473cf3_75
                    value_78 = _Cell(value_77)
                    _stmt_stack[-1].append(value_78)
                    value_79 = local_t2p_l2516_1a41a36510_62
                    value_80 = _Cell(value_79)
                    _stmt_stack[-1].append(value_80)
                    value_81 = local_t2p_l2517_e2a291c2ea_69
                    value_82 = _Cell(value_81)
                    _stmt_stack[-1].append(value_82)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_83 = local_t2p_l2510_bf52f78d02_9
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
                            local_t2p_l2519_b42d282cda_90 = _roots.bind(_Cell(value_90))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_92 = _roots.keep(local_t2p_l2519_b42d282cda_90)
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
                        local_t2p_l2520_16dbdfcc6a_99 = value_99
                        _roots.scopes[-1].append(local_t2p_l2520_16dbdfcc6a_99)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_101 = local_t2p_l2520_16dbdfcc6a_99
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
                        value_108 = local_t2p_l2520_16dbdfcc6a_99
                        value_109 = _Cell(value_108)
                        _stmt_stack[-1].append(value_109)
                        value_110 = _Cell("value")
                        _stmt_stack[-1].append(value_110)
                        value_111 = local_t2p_l2511_967afc32c6_13
                        value_112 = _Cell(value_111)
                        _stmt_stack[-1].append(value_112)
                        value_113 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_112)
                        _stmt_stack[-1].append(value_113)
                        value_114 = _Cell(value_113)
                        _stmt_stack[-1].append(value_114)
                        value_115 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_109, value_110, value_114)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_116 = local_t2p_l2520_16dbdfcc6a_99
                    value_117 = value_116
                _roots.operands[0].append(value_117)
                return value_117
            except (_Return, _Thrown) as _stmt_error:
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
                value_118 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_118)
                return value_118
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_c924e2d87f = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_c924e2d87f(state, local_t2p_l2539_daa7cef0fa_0, local_t2p_l2540_b2f77fab54_1, local_t2p_l2541_83c3150047_2, local_t2p_l2542_315eb7567c_3, local_t2p_l2543_a58e259603_4, local_t2p_l2544_88d7b321d3_5):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_c924e2d87f"
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_c924e2d87f, unit_36bf0d881db7
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_c924e2d87f:
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_5 as unit_36bf0d881db7
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_c924e2d87f = True
    with state._heap.frame(state, (local_t2p_l2539_daa7cef0fa_0, local_t2p_l2540_b2f77fab54_1, local_t2p_l2541_83c3150047_2, local_t2p_l2542_315eb7567c_3, local_t2p_l2543_a58e259603_4, local_t2p_l2544_88d7b321d3_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l2539_daa7cef0fa_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l2540_b2f77fab54_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l2541_83c3150047_2.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l2543_a58e259603_4.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l2542_315eb7567c_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_36bf0d881db7.fn____npm_cache_packages_77ff974cddf37ce0f2_1d6223a55c(state, value_8, value_10, value_12, value_14, value_16)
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

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_e26b3a5d79 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_e26b3a5d79(state, local_t2p_l2554_6908a723ec_0, local_t2p_l2555_01ba3e12d7_1, local_t2p_l2556_2afbeb431a_2, local_t2p_l2557_445ce459ce_3, local_t2p_l2558_a8d147778b_4, local_t2p_l2559_02f5992d46_5):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_e26b3a5d79"
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_e26b3a5d79, unit_e2be5241c219
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_e26b3a5d79:
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_e as unit_e2be5241c219
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_e26b3a5d79 = True
    with state._heap.frame(state, (local_t2p_l2554_6908a723ec_0, local_t2p_l2555_01ba3e12d7_1, local_t2p_l2556_2afbeb431a_2, local_t2p_l2557_445ce459ce_3, local_t2p_l2558_a8d147778b_4, local_t2p_l2559_02f5992d46_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l2554_6908a723ec_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l2555_01ba3e12d7_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l2559_02f5992d46_5.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l2556_2afbeb431a_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l2557_445ce459ce_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_e2be5241c219.fn____npm_cache_packages_77ff974cddf37ce0f2_342a4daa08(state, value_8, value_10, value_12, value_14, value_16)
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

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_45db421095 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_45db421095(state, local_t2p_l2578_5d88f8a45d_0, local_t2p_l2579_b61526281f_1, local_t2p_l2580_19b44a1460_2, local_t2p_l2581_f154437e68_3, local_t2p_l2582_efe31122bf_4, local_t2p_l2583_dabd083a48_5, local_t2p_l2584_b154e8de5a_6):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_45db421095"
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_45db421095, unit_36bf0d881db7
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_45db421095:
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_5 as unit_36bf0d881db7
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_45db421095 = True
    with state._heap.frame(state, (local_t2p_l2578_5d88f8a45d_0, local_t2p_l2579_b61526281f_1, local_t2p_l2580_19b44a1460_2, local_t2p_l2581_f154437e68_3, local_t2p_l2582_efe31122bf_4, local_t2p_l2583_dabd083a48_5, local_t2p_l2584_b154e8de5a_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l2578_5d88f8a45d_0.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l2579_b61526281f_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l2580_19b44a1460_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l2584_b154e8de5a_6.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l2581_f154437e68_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l2582_efe31122bf_4.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_36bf0d881db7.fn____npm_cache_packages_77ff974cddf37ce0f2_20e569e08b(state, value_9, value_11, value_13, value_15, value_17, value_19)
                _stmt_stack[-1].append(value_20)
                _roots.operands[0].append(value_20)
                return value_20
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_335b9f88b5 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_335b9f88b5(state, local_t2p_l2638_aeecc47dc1_0, local_t2p_l2639_5ac30c922b_1):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_335b9f88b5"
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_335b9f88b5, unit_014911dcc996, unit_232313f05355, unit_29c5323b51b8, unit_36bf0d881db7, unit_76991e6ba1af, unit_7b3fe7ddb961, unit_92e2750ee2ae, unit_96befe66df6e, unit_9cf40e83cb9a, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_de913ad79b15, unit_e2be5241c219, unit_e3b8b841a18a, unit_f240a93cc29d, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_335b9f88b5:
        from pcc_npm_immer.units.dist import immer_de4d652390 as unit_014911dcc996
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_6 as unit_29c5323b51b8
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_5 as unit_36bf0d881db7
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_4 as unit_76991e6ba1af
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_b as unit_92e2750ee2ae
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_9 as unit_96befe66df6e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_1 as unit_de913ad79b15
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_e as unit_e2be5241c219
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_8 as unit_e3b8b841a18a
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_2 as unit_f240a93cc29d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_335b9f88b5 = True
    with state._heap.frame(state, (local_t2p_l2638_aeecc47dc1_0, local_t2p_l2639_5ac30c922b_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_3 = _Cell("DraftMap")
                        _stmt_stack[-1].append(value_3)
                        value_4 = _Cell(False)
                        _stmt_stack[-1].append(value_4)
                        value_5 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_3, value_4)
                        _stmt_stack[-1].append(value_5)
                        local_t2p_l2640_114ba95d4a_5 = value_5
                        _roots.scopes[-1].append(local_t2p_l2640_114ba95d4a_5)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_7 = _Cell("Map")
                        _stmt_stack[-1].append(value_7)
                        value_8 = _Cell(True)
                        _stmt_stack[-1].append(value_8)
                        value_9 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_7, value_8)
                        _stmt_stack[-1].append(value_9)
                        local_t2p_l2641_2af6a898cf_9 = value_9
                        _roots.scopes[-1].append(local_t2p_l2641_2af6a898cf_9)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_11 = _Cell("DraftMap")
                        _stmt_stack[-1].append(value_11)
                        value_12 = local_t2p_l2640_114ba95d4a_5
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = local_t2p_l2638_aeecc47dc1_0.get()
                        _stmt_stack[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = local_t2p_l2639_5ac30c922b_1.get()
                        _stmt_stack[-1].append(value_16)
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = local_t2p_l2641_2af6a898cf_9
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        def value_20(capture0, capture1, capture2, capture3):
                            def invoke(argument4, argument5, argument6):
                                return unit_e3b8b841a18a.fn____npm_cache_packages_77ff974cddf37ce0f2_96707b2c2b(state, capture0, capture1, capture2, capture3, _Cell(argument4), _Cell(argument5), _Cell(argument6))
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
                            return _Function(unit_e3b8b841a18a.fn____npm_cache_packages_77ff974cddf37ce0f2_96707b2c2b, invoke, clone, state._function_code(unit_e3b8b841a18a.fn____npm_cache_packages_77ff974cddf37ce0f2_96707b2c2b), (state, capture0, capture1, capture2, capture3,))
                        value_30 = _roots.keep(value_20(value_13, value_15, value_17, value_19))
                        value_31 = _Cell(value_30)
                        _stmt_stack[-1].append(value_31)
                        value_32 = local_t2p_l2641_2af6a898cf_9
                        value_33 = _Cell(value_32)
                        _stmt_stack[-1].append(value_33)
                        value_34 = unit_232313f05355.fn_t2p_rt_core_ts_jsSourceDerivedClassNew_8_8d0564f393(state, value_11, value_31, value_33)
                        _stmt_stack[-1].append(value_34)
                        local_t2p_l2642_8807389f7f_34 = value_34
                        _roots.scopes[-1].append(local_t2p_l2642_8807389f7f_34)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_36 = local_t2p_l2642_8807389f7f_34
                        value_37 = _Cell(value_36)
                        _stmt_stack[-1].append(value_37)
                        value_38 = _Cell("prototype")
                        _stmt_stack[-1].append(value_38)
                        value_39 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_37, value_38)
                        _stmt_stack[-1].append(value_39)
                        local_t2p_l2643_b630276fe1_39 = value_39
                        _roots.scopes[-1].append(local_t2p_l2643_b630276fe1_39)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_41 = local_t2p_l2643_b630276fe1_39
                        value_42 = _Cell(value_41)
                        _stmt_stack[-1].append(value_42)
                        value_43 = _Cell("size")
                        _stmt_stack[-1].append(value_43)
                        value_44 = _Cell("")
                        _stmt_stack[-1].append(value_44)
                        value_45 = local_t2p_l2640_114ba95d4a_5
                        value_46 = _Cell(value_45)
                        _stmt_stack[-1].append(value_46)
                        value_47 = local_t2p_l2638_aeecc47dc1_0.get()
                        _stmt_stack[-1].append(value_47)
                        value_48 = _Cell(value_47)
                        _stmt_stack[-1].append(value_48)
                        value_49 = local_t2p_l2639_5ac30c922b_1.get()
                        _stmt_stack[-1].append(value_49)
                        value_50 = _Cell(value_49)
                        _stmt_stack[-1].append(value_50)
                        value_51 = local_t2p_l2641_2af6a898cf_9
                        value_52 = _Cell(value_51)
                        _stmt_stack[-1].append(value_52)
                        def value_53(capture0, capture1, capture2, capture3):
                            def invoke(argument4, argument5):
                                return unit_36bf0d881db7.fn____npm_cache_packages_77ff974cddf37ce0f2_f501cc94db(state, capture0, capture1, capture2, capture3, _Cell(argument4), _Cell(argument5))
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
                            return _Function(unit_36bf0d881db7.fn____npm_cache_packages_77ff974cddf37ce0f2_f501cc94db, invoke, clone, state._function_code(unit_36bf0d881db7.fn____npm_cache_packages_77ff974cddf37ce0f2_f501cc94db), (state, capture0, capture1, capture2, capture3,))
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
                        value_71 = local_t2p_l2643_b630276fe1_39
                        value_72 = _Cell(value_71)
                        _stmt_stack[-1].append(value_72)
                        value_73 = _Cell("has")
                        _stmt_stack[-1].append(value_73)
                        value_74 = _Cell("has")
                        _stmt_stack[-1].append(value_74)
                        value_75 = _Cell(1.0)
                        _stmt_stack[-1].append(value_75)
                        value_76 = local_t2p_l2640_114ba95d4a_5
                        value_77 = _Cell(value_76)
                        _stmt_stack[-1].append(value_77)
                        value_78 = local_t2p_l2638_aeecc47dc1_0.get()
                        _stmt_stack[-1].append(value_78)
                        value_79 = _Cell(value_78)
                        _stmt_stack[-1].append(value_79)
                        value_80 = local_t2p_l2639_5ac30c922b_1.get()
                        _stmt_stack[-1].append(value_80)
                        value_81 = _Cell(value_80)
                        _stmt_stack[-1].append(value_81)
                        value_82 = local_t2p_l2641_2af6a898cf_9
                        value_83 = _Cell(value_82)
                        _stmt_stack[-1].append(value_83)
                        def value_84(capture0, capture1, capture2, capture3):
                            def invoke(argument4, argument5):
                                return unit_29c5323b51b8.fn____npm_cache_packages_77ff974cddf37ce0f2_5822796871(state, capture0, capture1, capture2, capture3, _Cell(argument4), _Cell(argument5))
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
                            return _Function(unit_29c5323b51b8.fn____npm_cache_packages_77ff974cddf37ce0f2_5822796871, invoke, clone, state._function_code(unit_29c5323b51b8.fn____npm_cache_packages_77ff974cddf37ce0f2_5822796871), (state, capture0, capture1, capture2, capture3,))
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
                        value_99 = local_t2p_l2643_b630276fe1_39
                        value_100 = _Cell(value_99)
                        _stmt_stack[-1].append(value_100)
                        value_101 = _Cell("set")
                        _stmt_stack[-1].append(value_101)
                        value_102 = _Cell("set")
                        _stmt_stack[-1].append(value_102)
                        value_103 = _Cell(2.0)
                        _stmt_stack[-1].append(value_103)
                        value_104 = local_t2p_l2640_114ba95d4a_5
                        value_105 = _Cell(value_104)
                        _stmt_stack[-1].append(value_105)
                        value_106 = local_t2p_l2638_aeecc47dc1_0.get()
                        _stmt_stack[-1].append(value_106)
                        value_107 = _Cell(value_106)
                        _stmt_stack[-1].append(value_107)
                        value_108 = local_t2p_l2639_5ac30c922b_1.get()
                        _stmt_stack[-1].append(value_108)
                        value_109 = _Cell(value_108)
                        _stmt_stack[-1].append(value_109)
                        value_110 = local_t2p_l2641_2af6a898cf_9
                        value_111 = _Cell(value_110)
                        _stmt_stack[-1].append(value_111)
                        def value_112(capture0, capture1, capture2, capture3):
                            def invoke(argument4, argument5):
                                return unit_de913ad79b15.fn____npm_cache_packages_77ff974cddf37ce0f2_a27711929e(state, capture0, capture1, capture2, capture3, _Cell(argument4), _Cell(argument5))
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
                            return _Function(unit_de913ad79b15.fn____npm_cache_packages_77ff974cddf37ce0f2_a27711929e, invoke, clone, state._function_code(unit_de913ad79b15.fn____npm_cache_packages_77ff974cddf37ce0f2_a27711929e), (state, capture0, capture1, capture2, capture3,))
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
                        value_127 = local_t2p_l2643_b630276fe1_39
                        value_128 = _Cell(value_127)
                        _stmt_stack[-1].append(value_128)
                        value_129 = _Cell("delete")
                        _stmt_stack[-1].append(value_129)
                        value_130 = _Cell("delete")
                        _stmt_stack[-1].append(value_130)
                        value_131 = _Cell(1.0)
                        _stmt_stack[-1].append(value_131)
                        value_132 = local_t2p_l2640_114ba95d4a_5
                        value_133 = _Cell(value_132)
                        _stmt_stack[-1].append(value_133)
                        value_134 = local_t2p_l2638_aeecc47dc1_0.get()
                        _stmt_stack[-1].append(value_134)
                        value_135 = _Cell(value_134)
                        _stmt_stack[-1].append(value_135)
                        value_136 = local_t2p_l2639_5ac30c922b_1.get()
                        _stmt_stack[-1].append(value_136)
                        value_137 = _Cell(value_136)
                        _stmt_stack[-1].append(value_137)
                        value_138 = local_t2p_l2641_2af6a898cf_9
                        value_139 = _Cell(value_138)
                        _stmt_stack[-1].append(value_139)
                        def value_140(capture0, capture1, capture2, capture3):
                            def invoke(argument4, argument5):
                                return unit_76991e6ba1af.fn____npm_cache_packages_77ff974cddf37ce0f2_b862c3f6a4(state, capture0, capture1, capture2, capture3, _Cell(argument4), _Cell(argument5))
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
                            return _Function(unit_76991e6ba1af.fn____npm_cache_packages_77ff974cddf37ce0f2_b862c3f6a4, invoke, clone, state._function_code(unit_76991e6ba1af.fn____npm_cache_packages_77ff974cddf37ce0f2_b862c3f6a4), (state, capture0, capture1, capture2, capture3,))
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
                        value_155 = local_t2p_l2643_b630276fe1_39
                        value_156 = _Cell(value_155)
                        _stmt_stack[-1].append(value_156)
                        value_157 = _Cell("clear")
                        _stmt_stack[-1].append(value_157)
                        value_158 = _Cell("clear")
                        _stmt_stack[-1].append(value_158)
                        value_159 = _Cell(0.0)
                        _stmt_stack[-1].append(value_159)
                        value_160 = local_t2p_l2640_114ba95d4a_5
                        value_161 = _Cell(value_160)
                        _stmt_stack[-1].append(value_161)
                        value_162 = local_t2p_l2638_aeecc47dc1_0.get()
                        _stmt_stack[-1].append(value_162)
                        value_163 = _Cell(value_162)
                        _stmt_stack[-1].append(value_163)
                        value_164 = local_t2p_l2639_5ac30c922b_1.get()
                        _stmt_stack[-1].append(value_164)
                        value_165 = _Cell(value_164)
                        _stmt_stack[-1].append(value_165)
                        value_166 = local_t2p_l2641_2af6a898cf_9
                        value_167 = _Cell(value_166)
                        _stmt_stack[-1].append(value_167)
                        def value_168(capture0, capture1, capture2, capture3):
                            def invoke(argument4, argument5):
                                return unit_92e2750ee2ae.fn____npm_cache_packages_77ff974cddf37ce0f2_7be9dd88f3(state, capture0, capture1, capture2, capture3, _Cell(argument4), _Cell(argument5))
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
                            return _Function(unit_92e2750ee2ae.fn____npm_cache_packages_77ff974cddf37ce0f2_7be9dd88f3, invoke, clone, state._function_code(unit_92e2750ee2ae.fn____npm_cache_packages_77ff974cddf37ce0f2_7be9dd88f3), (state, capture0, capture1, capture2, capture3,))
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
                        value_183 = local_t2p_l2643_b630276fe1_39
                        value_184 = _Cell(value_183)
                        _stmt_stack[-1].append(value_184)
                        value_185 = _Cell("forEach")
                        _stmt_stack[-1].append(value_185)
                        value_186 = _Cell("forEach")
                        _stmt_stack[-1].append(value_186)
                        value_187 = _Cell(2.0)
                        _stmt_stack[-1].append(value_187)
                        value_188 = local_t2p_l2640_114ba95d4a_5
                        value_189 = _Cell(value_188)
                        _stmt_stack[-1].append(value_189)
                        value_190 = local_t2p_l2638_aeecc47dc1_0.get()
                        _stmt_stack[-1].append(value_190)
                        value_191 = _Cell(value_190)
                        _stmt_stack[-1].append(value_191)
                        value_192 = local_t2p_l2639_5ac30c922b_1.get()
                        _stmt_stack[-1].append(value_192)
                        value_193 = _Cell(value_192)
                        _stmt_stack[-1].append(value_193)
                        value_194 = local_t2p_l2641_2af6a898cf_9
                        value_195 = _Cell(value_194)
                        _stmt_stack[-1].append(value_195)
                        def value_196(capture0, capture1, capture2, capture3):
                            def invoke(argument4, argument5):
                                return unit_f240a93cc29d.fn____npm_cache_packages_77ff974cddf37ce0f2_c8c342ccbd(state, capture0, capture1, capture2, capture3, _Cell(argument4), _Cell(argument5))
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
                            return _Function(unit_f240a93cc29d.fn____npm_cache_packages_77ff974cddf37ce0f2_c8c342ccbd, invoke, clone, state._function_code(unit_f240a93cc29d.fn____npm_cache_packages_77ff974cddf37ce0f2_c8c342ccbd), (state, capture0, capture1, capture2, capture3,))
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
                        value_211 = local_t2p_l2643_b630276fe1_39
                        value_212 = _Cell(value_211)
                        _stmt_stack[-1].append(value_212)
                        value_213 = _Cell("get")
                        _stmt_stack[-1].append(value_213)
                        value_214 = _Cell("get")
                        _stmt_stack[-1].append(value_214)
                        value_215 = _Cell(1.0)
                        _stmt_stack[-1].append(value_215)
                        value_216 = local_t2p_l2640_114ba95d4a_5
                        value_217 = _Cell(value_216)
                        _stmt_stack[-1].append(value_217)
                        value_218 = local_t2p_l2638_aeecc47dc1_0.get()
                        _stmt_stack[-1].append(value_218)
                        value_219 = _Cell(value_218)
                        _stmt_stack[-1].append(value_219)
                        value_220 = local_t2p_l2639_5ac30c922b_1.get()
                        _stmt_stack[-1].append(value_220)
                        value_221 = _Cell(value_220)
                        _stmt_stack[-1].append(value_221)
                        value_222 = local_t2p_l2641_2af6a898cf_9
                        value_223 = _Cell(value_222)
                        _stmt_stack[-1].append(value_223)
                        def value_224(capture0, capture1, capture2, capture3):
                            def invoke(argument4, argument5):
                                return unit_e2be5241c219.fn____npm_cache_packages_77ff974cddf37ce0f2_ed817f73ee(state, capture0, capture1, capture2, capture3, _Cell(argument4), _Cell(argument5))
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
                            return _Function(unit_e2be5241c219.fn____npm_cache_packages_77ff974cddf37ce0f2_ed817f73ee, invoke, clone, state._function_code(unit_e2be5241c219.fn____npm_cache_packages_77ff974cddf37ce0f2_ed817f73ee), (state, capture0, capture1, capture2, capture3,))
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
                        value_239 = local_t2p_l2643_b630276fe1_39
                        value_240 = _Cell(value_239)
                        _stmt_stack[-1].append(value_240)
                        value_241 = _Cell("keys")
                        _stmt_stack[-1].append(value_241)
                        value_242 = _Cell("keys")
                        _stmt_stack[-1].append(value_242)
                        value_243 = _Cell(0.0)
                        _stmt_stack[-1].append(value_243)
                        value_244 = local_t2p_l2640_114ba95d4a_5
                        value_245 = _Cell(value_244)
                        _stmt_stack[-1].append(value_245)
                        value_246 = local_t2p_l2638_aeecc47dc1_0.get()
                        _stmt_stack[-1].append(value_246)
                        value_247 = _Cell(value_246)
                        _stmt_stack[-1].append(value_247)
                        value_248 = local_t2p_l2639_5ac30c922b_1.get()
                        _stmt_stack[-1].append(value_248)
                        value_249 = _Cell(value_248)
                        _stmt_stack[-1].append(value_249)
                        value_250 = local_t2p_l2641_2af6a898cf_9
                        value_251 = _Cell(value_250)
                        _stmt_stack[-1].append(value_251)
                        def value_252(capture0, capture1, capture2, capture3):
                            def invoke(argument4, argument5):
                                return unit_76991e6ba1af.fn____npm_cache_packages_77ff974cddf37ce0f2_4f2c0f2cf1(state, capture0, capture1, capture2, capture3, _Cell(argument4), _Cell(argument5))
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
                            return _Function(unit_76991e6ba1af.fn____npm_cache_packages_77ff974cddf37ce0f2_4f2c0f2cf1, invoke, clone, state._function_code(unit_76991e6ba1af.fn____npm_cache_packages_77ff974cddf37ce0f2_4f2c0f2cf1), (state, capture0, capture1, capture2, capture3,))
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
                        value_267 = local_t2p_l2643_b630276fe1_39
                        value_268 = _Cell(value_267)
                        _stmt_stack[-1].append(value_268)
                        value_269 = _Cell("values")
                        _stmt_stack[-1].append(value_269)
                        value_270 = _Cell("values")
                        _stmt_stack[-1].append(value_270)
                        value_271 = _Cell(0.0)
                        _stmt_stack[-1].append(value_271)
                        value_272 = local_t2p_l2640_114ba95d4a_5
                        value_273 = _Cell(value_272)
                        _stmt_stack[-1].append(value_273)
                        value_274 = local_t2p_l2638_aeecc47dc1_0.get()
                        _stmt_stack[-1].append(value_274)
                        value_275 = _Cell(value_274)
                        _stmt_stack[-1].append(value_275)
                        value_276 = local_t2p_l2639_5ac30c922b_1.get()
                        _stmt_stack[-1].append(value_276)
                        value_277 = _Cell(value_276)
                        _stmt_stack[-1].append(value_277)
                        value_278 = local_t2p_l2641_2af6a898cf_9
                        value_279 = _Cell(value_278)
                        _stmt_stack[-1].append(value_279)
                        def value_280(capture0, capture1, capture2, capture3):
                            def invoke(argument4, argument5):
                                return fn____npm_cache_packages_77ff974cddf37ce0f2_c924e2d87f(state, capture0, capture1, capture2, capture3, _Cell(argument4), _Cell(argument5))
                            def clone():
                                value_281 = capture0.get()
                                value_282 = _Cell(value_281)
                                value_283 = capture1.get()
                                value_284 = _Cell(value_283)
                                value_285 = capture2.get()
                                value_286 = _Cell(value_285)
                                value_287 = capture3.get()
                                value_288 = _storage._copy_e18b50ad06c684(value_287, True)
                                value_289 = _Cell(value_288)
                                return value_280(value_282, value_284, value_286, value_289)
                            return _Function(fn____npm_cache_packages_77ff974cddf37ce0f2_c924e2d87f, invoke, clone, state._function_code(fn____npm_cache_packages_77ff974cddf37ce0f2_c924e2d87f), (state, capture0, capture1, capture2, capture3,))
                        value_290 = _roots.keep(value_280(value_273, value_275, value_277, value_279))
                        value_291 = _Cell(value_290)
                        _stmt_stack[-1].append(value_291)
                        value_292 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSourceFunction_68759____8ca61ef335(state, value_270, value_271, value_291)
                        _stmt_stack[-1].append(value_292)
                        value_293 = _Cell(value_292)
                        _stmt_stack[-1].append(value_293)
                        value_294 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDefineMethod_36903____1b90d9c41b(state, value_268, value_269, value_293)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_295 = local_t2p_l2643_b630276fe1_39
                        value_296 = _Cell(value_295)
                        _stmt_stack[-1].append(value_296)
                        value_297 = _Cell("entries")
                        _stmt_stack[-1].append(value_297)
                        value_298 = _Cell("entries")
                        _stmt_stack[-1].append(value_298)
                        value_299 = _Cell(0.0)
                        _stmt_stack[-1].append(value_299)
                        value_300 = local_t2p_l2640_114ba95d4a_5
                        value_301 = _Cell(value_300)
                        _stmt_stack[-1].append(value_301)
                        value_302 = local_t2p_l2638_aeecc47dc1_0.get()
                        _stmt_stack[-1].append(value_302)
                        value_303 = _Cell(value_302)
                        _stmt_stack[-1].append(value_303)
                        value_304 = local_t2p_l2639_5ac30c922b_1.get()
                        _stmt_stack[-1].append(value_304)
                        value_305 = _Cell(value_304)
                        _stmt_stack[-1].append(value_305)
                        value_306 = local_t2p_l2641_2af6a898cf_9
                        value_307 = _Cell(value_306)
                        _stmt_stack[-1].append(value_307)
                        def value_308(capture0, capture1, capture2, capture3):
                            def invoke(argument4, argument5):
                                return unit_92e2750ee2ae.fn____npm_cache_packages_77ff974cddf37ce0f2_984fcd168c(state, capture0, capture1, capture2, capture3, _Cell(argument4), _Cell(argument5))
                            def clone():
                                value_309 = capture0.get()
                                value_310 = _Cell(value_309)
                                value_311 = capture1.get()
                                value_312 = _Cell(value_311)
                                value_313 = capture2.get()
                                value_314 = _Cell(value_313)
                                value_315 = capture3.get()
                                value_316 = _storage._copy_e18b50ad06c684(value_315, True)
                                value_317 = _Cell(value_316)
                                return value_308(value_310, value_312, value_314, value_317)
                            return _Function(unit_92e2750ee2ae.fn____npm_cache_packages_77ff974cddf37ce0f2_984fcd168c, invoke, clone, state._function_code(unit_92e2750ee2ae.fn____npm_cache_packages_77ff974cddf37ce0f2_984fcd168c), (state, capture0, capture1, capture2, capture3,))
                        value_318 = _roots.keep(value_308(value_301, value_303, value_305, value_307))
                        value_319 = _Cell(value_318)
                        _stmt_stack[-1].append(value_319)
                        value_320 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSourceFunction_68759____8ca61ef335(state, value_298, value_299, value_319)
                        _stmt_stack[-1].append(value_320)
                        value_321 = _Cell(value_320)
                        _stmt_stack[-1].append(value_321)
                        value_322 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDefineMethod_36903____1b90d9c41b(state, value_296, value_297, value_321)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_323 = local_t2p_l2643_b630276fe1_39
                        value_324 = _Cell(value_323)
                        _stmt_stack[-1].append(value_324)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_325 = state.global____npm_cache_packages_77ff974cddf37ce0f2_978b8cd868.get()
                                _stmt_stack[-1].append(value_325)
                                value_326 = _Cell(value_325)
                                _stmt_stack[-1].append(value_326)
                                value_327 = _Cell("DRAFT_STATE")
                                _stmt_stack[-1].append(value_327)
                                value_328 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_326, value_327)
                                _stmt_stack[-1].append(value_328)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_329 = _Cell("Symbol")
                            _stmt_stack[-1].append(value_329)
                            value_330 = _Cell(True)
                            _stmt_stack[-1].append(value_330)
                            value_331 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_329, value_330)
                            _stmt_stack[-1].append(value_331)
                            value_332 = _Cell(value_331)
                            _stmt_stack[-1].append(value_332)
                            value_333 = _Cell("iterator")
                            _stmt_stack[-1].append(value_333)
                            value_334 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_332, value_333)
                            _stmt_stack[-1].append(value_334)
                            value_335 = value_334
                        value_336 = _Cell(value_335)
                        _stmt_stack[-1].append(value_336)
                        value_337 = unit_232313f05355.fn_t2p_rt_core_ts_jsToOwnKey_125877____571d12850b(state, value_336)
                        _stmt_stack[-1].append(value_337)
                        value_338 = _Cell(value_337)
                        _stmt_stack[-1].append(value_338)
                        value_339 = _Cell("")
                        _stmt_stack[-1].append(value_339)
                        value_340 = _Cell(0.0)
                        _stmt_stack[-1].append(value_340)
                        value_341 = local_t2p_l2640_114ba95d4a_5
                        value_342 = _Cell(value_341)
                        _stmt_stack[-1].append(value_342)
                        value_343 = local_t2p_l2638_aeecc47dc1_0.get()
                        _stmt_stack[-1].append(value_343)
                        value_344 = _Cell(value_343)
                        _stmt_stack[-1].append(value_344)
                        value_345 = local_t2p_l2639_5ac30c922b_1.get()
                        _stmt_stack[-1].append(value_345)
                        value_346 = _Cell(value_345)
                        _stmt_stack[-1].append(value_346)
                        value_347 = local_t2p_l2641_2af6a898cf_9
                        value_348 = _Cell(value_347)
                        _stmt_stack[-1].append(value_348)
                        def value_349(capture0, capture1, capture2, capture3):
                            def invoke(argument4, argument5):
                                return unit_96befe66df6e.fn____npm_cache_packages_77ff974cddf37ce0f2_f3ed0471ca(state, capture0, capture1, capture2, capture3, _Cell(argument4), _Cell(argument5))
                            def clone():
                                value_350 = capture0.get()
                                value_351 = _Cell(value_350)
                                value_352 = capture1.get()
                                value_353 = _Cell(value_352)
                                value_354 = capture2.get()
                                value_355 = _Cell(value_354)
                                value_356 = capture3.get()
                                value_357 = _storage._copy_e18b50ad06c684(value_356, True)
                                value_358 = _Cell(value_357)
                                return value_349(value_351, value_353, value_355, value_358)
                            return _Function(unit_96befe66df6e.fn____npm_cache_packages_77ff974cddf37ce0f2_f3ed0471ca, invoke, clone, state._function_code(unit_96befe66df6e.fn____npm_cache_packages_77ff974cddf37ce0f2_f3ed0471ca), (state, capture0, capture1, capture2, capture3,))
                        value_359 = _roots.keep(value_349(value_342, value_344, value_346, value_348))
                        value_360 = _Cell(value_359)
                        _stmt_stack[-1].append(value_360)
                        value_361 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSourceFunction_68759____8ca61ef335(state, value_339, value_340, value_360)
                        _stmt_stack[-1].append(value_361)
                        value_362 = _Cell(value_361)
                        _stmt_stack[-1].append(value_362)
                        value_363 = _Cell("method")
                        _stmt_stack[-1].append(value_363)
                        value_364 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDefineComputedClassMeth_14109cd3e9(state, value_324, value_338, value_362, value_363)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_365 = local_t2p_l2640_114ba95d4a_5
                        value_366 = _Cell(value_365)
                        _stmt_stack[-1].append(value_366)
                        value_367 = local_t2p_l2642_8807389f7f_34
                        value_368 = _Cell(value_367)
                        _stmt_stack[-1].append(value_368)
                        value_369 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_366, value_368)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_370 = local_t2p_l2642_8807389f7f_34
                    value_371 = value_370
                _roots.operands[0].append(value_371)
                return value_371
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_6d7cabe4b4 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_6d7cabe4b4(state):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_6d7cabe4b4"
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_6d7cabe4b4, unit_8bbb157562b1, unit_e12c1b0cf352
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_6d7cabe4b4:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_a as unit_e12c1b0cf352
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_6d7cabe4b4 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:5906")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell("freeze")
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
                        return unit_e12c1b0cf352.fn____npm_cache_packages_77ff974cddf37ce0f2_1e61680eef(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_7()
                    return _Function(unit_e12c1b0cf352.fn____npm_cache_packages_77ff974cddf37ce0f2_1e61680eef, invoke, clone, state._function_code(unit_e12c1b0cf352.fn____npm_cache_packages_77ff974cddf37ce0f2_1e61680eef), (state, ))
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

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_e6c0e29a8c = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_e6c0e29a8c(state):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_e6c0e29a8c"
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_e6c0e29a8c, unit_8bbb157562b1, unit_de913ad79b15
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_e6c0e29a8c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_1 as unit_de913ad79b15
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_e6c0e29a8c = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:3295")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell("original")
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
                        return unit_de913ad79b15.fn____npm_cache_packages_77ff974cddf37ce0f2_3186939696(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_7()
                    return _Function(unit_de913ad79b15.fn____npm_cache_packages_77ff974cddf37ce0f2_3186939696, invoke, clone, state._function_code(unit_de913ad79b15.fn____npm_cache_packages_77ff974cddf37ce0f2_3186939696), (state, ))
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

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_7103466cc8 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_7103466cc8(state):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_7103466cc8"
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_7103466cc8, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_7103466cc8:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_7103466cc8 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("objectTraps")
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
