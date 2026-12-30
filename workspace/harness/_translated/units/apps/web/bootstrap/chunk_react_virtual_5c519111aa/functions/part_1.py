# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_chunk_react_virtual_mjs_t2p_call_563____4c95d73f8e = False
def fn_chunk_react_virtual_mjs_t2p_call_563____4c95d73f8e(state, local_t2p_l46_1d7e83e9bb_0, local_t2p_l47_e24738c294_1, local_t2p_l48_6e13c3f6c3_2, local_t2p_l49_dfa465f779_3, local_t2p_l50_a93244f920_4, local_t2p_l51_495981ac44_5, local_t2p_l52_4223434bf1_6, _by_value=False):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_call_563____4c95d73f8e"
    if not _by_value:
        local_t2p_l46_1d7e83e9bb_0 = local_t2p_l46_1d7e83e9bb_0._value if not local_t2p_l46_1d7e83e9bb_0._state else local_t2p_l46_1d7e83e9bb_0.get()
        local_t2p_l47_e24738c294_1 = local_t2p_l47_e24738c294_1._value if not local_t2p_l47_e24738c294_1._state else local_t2p_l47_e24738c294_1.get()
        local_t2p_l48_6e13c3f6c3_2 = local_t2p_l48_6e13c3f6c3_2._value if not local_t2p_l48_6e13c3f6c3_2._state else local_t2p_l48_6e13c3f6c3_2.get()
        local_t2p_l49_dfa465f779_3 = local_t2p_l49_dfa465f779_3._value if not local_t2p_l49_dfa465f779_3._state else local_t2p_l49_dfa465f779_3.get()
        local_t2p_l50_a93244f920_4 = local_t2p_l50_a93244f920_4._value if not local_t2p_l50_a93244f920_4._state else local_t2p_l50_a93244f920_4.get()
        local_t2p_l51_495981ac44_5 = local_t2p_l51_495981ac44_5._value if not local_t2p_l51_495981ac44_5._state else local_t2p_l51_495981ac44_5.get()
        local_t2p_l52_4223434bf1_6 = local_t2p_l52_4223434bf1_6._value if not local_t2p_l52_4223434bf1_6._state else local_t2p_l52_4223434bf1_6.get()
    global _linked_fn_chunk_react_virtual_mjs_t2p_call_563____4c95d73f8e, unit_51fda80c043a, unit_e42c445a551a
    if not _linked_fn_chunk_react_virtual_mjs_t2p_call_563____4c95d73f8e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_b as unit_e42c445a551a
        _linked_fn_chunk_react_virtual_mjs_t2p_call_563____4c95d73f8e = True
    try:
        value_8 = local_t2p_l46_1d7e83e9bb_0
        value_9 = local_t2p_l47_e24738c294_1
        value_10 = local_t2p_l48_6e13c3f6c3_2
        value_11 = local_t2p_l52_4223434bf1_6
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l49_dfa465f779_3
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l50_a93244f920_4
        value_16 = _Cell(value_15)
        value_17 = local_t2p_l51_495981ac44_5
        value_18 = _Cell(value_17)
        value_19 = local_t2p_l52_4223434bf1_6
        value_20 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_19, 0.0, True)
        value_21 = local_t2p_l52_4223434bf1_6
        value_22 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_21, 1.0, True)
        value_23 = local_t2p_l52_4223434bf1_6
        value_24 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_23, 2.0, True)
        value_25 = unit_e42c445a551a.fn_chunk_react_virtual_mjs_t2p_fn_563____91b09a7395(state, value_8, value_9, value_10, value_12, value_14, value_16, value_18, value_20, value_22, value_24, True)
        return value_25
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_virtual_mjs_t2p_call_33063___a81f4aeb3d = False
def fn_chunk_react_virtual_mjs_t2p_call_33063___a81f4aeb3d(state, local_t2p_l313_f74b5ddcdd_0, local_t2p_l314_1c638b37ab_1, local_t2p_l315_124c45f2b1_2, local_t2p_l316_152145f1e3_3, local_t2p_l317_421895d534_4, _by_value=False):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_call_33063___a81f4aeb3d"
    if not _by_value:
        local_t2p_l313_f74b5ddcdd_0 = local_t2p_l313_f74b5ddcdd_0._value if not local_t2p_l313_f74b5ddcdd_0._state else local_t2p_l313_f74b5ddcdd_0.get()
        local_t2p_l314_1c638b37ab_1 = local_t2p_l314_1c638b37ab_1._value if not local_t2p_l314_1c638b37ab_1._state else local_t2p_l314_1c638b37ab_1.get()
        local_t2p_l315_124c45f2b1_2 = local_t2p_l315_124c45f2b1_2._value if not local_t2p_l315_124c45f2b1_2._state else local_t2p_l315_124c45f2b1_2.get()
        local_t2p_l317_421895d534_4 = local_t2p_l317_421895d534_4._value if not local_t2p_l317_421895d534_4._state else local_t2p_l317_421895d534_4.get()
    global _linked_fn_chunk_react_virtual_mjs_t2p_call_33063___a81f4aeb3d, unit_51fda80c043a, unit_8ce6fe68a7a5
    if not _linked_fn_chunk_react_virtual_mjs_t2p_call_33063___a81f4aeb3d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_8 as unit_8ce6fe68a7a5
        _linked_fn_chunk_react_virtual_mjs_t2p_call_33063___a81f4aeb3d = True
    try:
        value_6 = local_t2p_l313_f74b5ddcdd_0
        value_7 = local_t2p_l317_421895d534_4
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l314_1c638b37ab_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l315_124c45f2b1_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l317_421895d534_4
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 0.0, True)
        value_15 = unit_8ce6fe68a7a5.fn_chunk_react_virtual_mjs_t2p_fn_33063____5435268a3a(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_virtual_mjs_t2p_fn_34107____447dc803ea = False
def fn_chunk_react_virtual_mjs_t2p_fn_34107____447dc803ea(state, local_t2p_l367_14d9630820_0, local_t2p_l368_362cc58a57_1, local_t2p_l369_94f30f14f9_2, local_t2p_l370_2b87c65c33_3, local_t2p_l371_6ecd3c440e_4, local_t2p_l372_e9c71ca793_5, local_t2p_l373_fd1ef3ff75_6, local_t2p_l374_9ec5c4477e_7, local_t2p_l375_d66d67585e_8, local_t2p_l376_fb16f85676_9, local_t2p_l377_3c3776ac74_10, _by_value=False):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_fn_34107____447dc803ea"
    if not _by_value:
        local_t2p_l367_14d9630820_0 = local_t2p_l367_14d9630820_0._value if not local_t2p_l367_14d9630820_0._state else local_t2p_l367_14d9630820_0.get()
        local_t2p_l368_362cc58a57_1 = local_t2p_l368_362cc58a57_1._value if not local_t2p_l368_362cc58a57_1._state else local_t2p_l368_362cc58a57_1.get()
        local_t2p_l369_94f30f14f9_2 = local_t2p_l369_94f30f14f9_2._value if not local_t2p_l369_94f30f14f9_2._state else local_t2p_l369_94f30f14f9_2.get()
        local_t2p_l370_2b87c65c33_3 = local_t2p_l370_2b87c65c33_3._value if not local_t2p_l370_2b87c65c33_3._state else local_t2p_l370_2b87c65c33_3.get()
        local_t2p_l371_6ecd3c440e_4 = local_t2p_l371_6ecd3c440e_4._value if not local_t2p_l371_6ecd3c440e_4._state else local_t2p_l371_6ecd3c440e_4.get()
        local_t2p_l372_e9c71ca793_5 = local_t2p_l372_e9c71ca793_5._value if not local_t2p_l372_e9c71ca793_5._state else local_t2p_l372_e9c71ca793_5.get()
        local_t2p_l376_fb16f85676_9 = local_t2p_l376_fb16f85676_9._value if not local_t2p_l376_fb16f85676_9._state else local_t2p_l376_fb16f85676_9.get()
        local_t2p_l377_3c3776ac74_10 = local_t2p_l377_3c3776ac74_10._value if not local_t2p_l377_3c3776ac74_10._state else local_t2p_l377_3c3776ac74_10.get()
    global _linked_fn_chunk_react_virtual_mjs_t2p_fn_34107____447dc803ea, unit_232313f05355, unit_4d89f1d7a209, unit_51fda80c043a, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn_chunk_react_virtual_mjs_t2p_fn_34107____447dc803ea:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_chunk_react_virtual_mjs_t2p_fn_34107____447dc803ea = True
    try:
        value_12 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "_a", True, True)
        local_t2p_l378_4cbf8bf8ea_12 = value_12
        value_14 = local_t2p_l378_4cbf8bf8ea_12
        value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_16 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_14, value_15, True)
        value_17 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "state", False, True)
        local_t2p_l379_bc5cb47596_17 = value_17
        value_19 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "shouldRerender", True, True)
        local_t2p_l380_2a14d53fa9_19 = value_19
        value_21 = local_t2p_l379_bc5cb47596_17
        value_22 = local_t2p_l371_6ecd3c440e_4
        value_23 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_22, True)
        value_24 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_23, "current", True)
        value_25 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_21, value_24, True)
        value_26 = local_t2p_l380_2a14d53fa9_19
        value_27 = True
        value_28 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_27,))
        value_29 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_26, value_28, True)
        value_30 = local_t2p_l379_bc5cb47596_17
        value_31 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_30, True)
        value_32 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_31, "enabled", True)
        value_33 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_32, True)
        if value_33:
            value_34 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "range", False, True)
            local_t2p_l381_1f63369ed3_34 = value_34
            value_36 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "prev", False, True)
            local_t2p_l382_eec980ca0d_36 = value_36
            value_38 = local_t2p_l372_e9c71ca793_5
            value_39 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_38, True)
            value_40 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_41 = local_t2p_l376_fb16f85676_9
            value_42 = _Cell(value_41)
            value_43 = _Vector([value_42], 1)
            local_t2p_l383_c3ad26a57c_43 = _Cell(value_43)
            value_45 = local_t2p_l383_c3ad26a57c_43
            value_46 = value_45
            value_47 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_39, value_40, value_46, "applyDirectStyles", True, True)
            value_48 = local_t2p_l381_1f63369ed3_34
            value_49 = local_t2p_l376_fb16f85676_9
            value_50 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_49, "range", True)
            value_51 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_48, value_50, True)
            value_52 = local_t2p_l382_eec980ca0d_36
            value_53 = local_t2p_l379_bc5cb47596_17
            value_54 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_53, True)
            value_55 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_54, "prevRange", True)
            value_56 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_52, value_55, True)
            value_57 = local_t2p_l382_eec980ca0d_36
            value_58 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_57, True)
            value_59 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_58, True)
            value_60 = not (value_59)
            value_61 = value_60
            value_62 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_61,))
            local_t2p_l384_0b8bfe78f7_62 = _Cell(value_62)
            while True:
                value_64 = True
                if not value_64:
                    break
                try:
                    value_65 = local_t2p_l384_0b8bfe78f7_62._value if not local_t2p_l384_0b8bfe78f7_62._state else local_t2p_l384_0b8bfe78f7_62.get()
                    value_66 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_65, True)
                    value_67 = not (value_66)
                    if value_67:
                        def value_68():
                            nonlocal local_t2p_l367_14d9630820_0, local_t2p_l368_362cc58a57_1, local_t2p_l369_94f30f14f9_2, local_t2p_l370_2b87c65c33_3, local_t2p_l371_6ecd3c440e_4, local_t2p_l372_e9c71ca793_5, local_t2p_l376_fb16f85676_9, local_t2p_l377_3c3776ac74_10
                            value_69 = local_t2p_l382_eec980ca0d_36
                            value_70 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_69, True)
                            value_71 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_70, "isScrolling", True)
                            value_72 = local_t2p_l376_fb16f85676_9
                            value_73 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_72, "isScrolling", True)
                            value_74 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_71, value_73, True)
                            value_75 = not (value_74)
                            value_76 = value_75
                            value_77 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_76,))
                            local_t2p_l384_0b8bfe78f7_62._value = value_77
                            local_t2p_l384_0b8bfe78f7_62._state = 0
                        value_68()
                    else:
                        def value_78():
                            nonlocal local_t2p_l367_14d9630820_0, local_t2p_l368_362cc58a57_1, local_t2p_l369_94f30f14f9_2, local_t2p_l370_2b87c65c33_3, local_t2p_l371_6ecd3c440e_4, local_t2p_l372_e9c71ca793_5, local_t2p_l376_fb16f85676_9, local_t2p_l377_3c3776ac74_10
                            raise _Break()
                        value_78()
                    value_79 = local_t2p_l384_0b8bfe78f7_62._value if not local_t2p_l384_0b8bfe78f7_62._state else local_t2p_l384_0b8bfe78f7_62.get()
                    value_80 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_79, True)
                    value_81 = not (value_80)
                    if value_81:
                        def value_82():
                            nonlocal local_t2p_l367_14d9630820_0, local_t2p_l368_362cc58a57_1, local_t2p_l369_94f30f14f9_2, local_t2p_l370_2b87c65c33_3, local_t2p_l371_6ecd3c440e_4, local_t2p_l372_e9c71ca793_5, local_t2p_l376_fb16f85676_9, local_t2p_l377_3c3776ac74_10
                            value_83 = local_t2p_l382_eec980ca0d_36
                            value_84 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_83, True)
                            value_85 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_84, "startIndex", True)
                            value_86 = local_t2p_l381_1f63369ed3_34
                            value_87 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_86, True)
                            value_88 = _Cell(value_87)
                            value_89 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                            value_90 = _Cell(value_89)
                            value_91 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsLooseEqual_118140____381cfa57de(state, value_88, value_90)
                            value_92 = value_91
                            value_93 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_92,))
                            value_94 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_93, True)
                            if value_94:
                                value_96 = 0.0
                                value_97 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_96,))
                                value_98 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                value_99 = value_98
                                value_95 = value_99
                            else:
                                value_100 = local_t2p_l381_1f63369ed3_34
                                value_101 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_100, True)
                                value_102 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_101, "startIndex", True)
                                value_95 = value_102
                            value_103 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_85, value_95, True)
                            value_104 = not (value_103)
                            value_105 = value_104
                            value_106 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_105,))
                            local_t2p_l384_0b8bfe78f7_62._value = value_106
                            local_t2p_l384_0b8bfe78f7_62._state = 0
                        value_82()
                    else:
                        def value_107():
                            nonlocal local_t2p_l367_14d9630820_0, local_t2p_l368_362cc58a57_1, local_t2p_l369_94f30f14f9_2, local_t2p_l370_2b87c65c33_3, local_t2p_l371_6ecd3c440e_4, local_t2p_l372_e9c71ca793_5, local_t2p_l376_fb16f85676_9, local_t2p_l377_3c3776ac74_10
                            raise _Break()
                        value_107()
                    value_108 = local_t2p_l384_0b8bfe78f7_62._value if not local_t2p_l384_0b8bfe78f7_62._state else local_t2p_l384_0b8bfe78f7_62.get()
                    value_109 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_108, True)
                    value_110 = not (value_109)
                    if value_110:
                        def value_111():
                            nonlocal local_t2p_l367_14d9630820_0, local_t2p_l368_362cc58a57_1, local_t2p_l369_94f30f14f9_2, local_t2p_l370_2b87c65c33_3, local_t2p_l371_6ecd3c440e_4, local_t2p_l372_e9c71ca793_5, local_t2p_l376_fb16f85676_9, local_t2p_l377_3c3776ac74_10
                            value_112 = local_t2p_l382_eec980ca0d_36
                            value_113 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_112, True)
                            value_114 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_113, "endIndex", True)
                            value_115 = local_t2p_l381_1f63369ed3_34
                            value_116 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_115, True)
                            value_117 = _Cell(value_116)
                            value_118 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                            value_119 = _Cell(value_118)
                            value_120 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsLooseEqual_118140____381cfa57de(state, value_117, value_119)
                            value_121 = value_120
                            value_122 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_121,))
                            value_123 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_122, True)
                            if value_123:
                                value_125 = 0.0
                                value_126 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_125,))
                                value_127 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                value_128 = value_127
                                value_124 = value_128
                            else:
                                value_129 = local_t2p_l381_1f63369ed3_34
                                value_130 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_129, True)
                                value_131 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_130, "endIndex", True)
                                value_124 = value_131
                            value_132 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_114, value_124, True)
                            value_133 = not (value_132)
                            value_134 = value_133
                            value_135 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_134,))
                            local_t2p_l384_0b8bfe78f7_62._value = value_135
                            local_t2p_l384_0b8bfe78f7_62._state = 0
                        value_111()
                    else:
                        def value_136():
                            nonlocal local_t2p_l367_14d9630820_0, local_t2p_l368_362cc58a57_1, local_t2p_l369_94f30f14f9_2, local_t2p_l370_2b87c65c33_3, local_t2p_l371_6ecd3c440e_4, local_t2p_l372_e9c71ca793_5, local_t2p_l376_fb16f85676_9, local_t2p_l377_3c3776ac74_10
                            raise _Break()
                        value_136()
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
            value_137 = local_t2p_l384_0b8bfe78f7_62._value if not local_t2p_l384_0b8bfe78f7_62._state else local_t2p_l384_0b8bfe78f7_62.get()
            value_138 = value_137
            local_t2p_l385_56d5c46ce1_138 = value_138
            value_140 = local_t2p_l380_2a14d53fa9_19
            value_141 = local_t2p_l385_56d5c46ce1_138
            value_142 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_140, value_141, True)
            value_143 = local_t2p_l385_56d5c46ce1_138
            value_144 = value_143
            value_145 = value_144
            value_146 = local_t2p_l380_2a14d53fa9_19
            value_147 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_146, True)
            value_148 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_147, True)
            if value_148:
                value_149 = local_t2p_l379_bc5cb47596_17
                value_150 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_149, True)
                local_t2p_l386_24bcf44e94_150 = value_150
                value_152 = "prevRange"
                value_153 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_152,))
                local_t2p_l387_4172b1a838_153 = value_153
                value_155 = local_t2p_l381_1f63369ed3_34
                value_156 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_155, True)
                value_157 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_156, True)
                if value_157:
                    value_159 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
                    local_t2p_l388_6f31287587_159 = value_159
                    value_161 = local_t2p_l388_6f31287587_159
                    value_162 = local_t2p_l381_1f63369ed3_34
                    value_163 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_162, True)
                    value_164 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_163, "startIndex", True)
                    value_165 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_161, "startIndex", value_164, True)
                    value_166 = local_t2p_l388_6f31287587_159
                    value_167 = local_t2p_l381_1f63369ed3_34
                    value_168 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_167, True)
                    value_169 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_168, "endIndex", True)
                    value_170 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_166, "endIndex", value_169, True)
                    value_171 = local_t2p_l388_6f31287587_159
                    value_172 = local_t2p_l376_fb16f85676_9
                    value_173 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_172, "isScrolling", True)
                    value_174 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_171, "isScrolling", value_173, True)
                    value_175 = local_t2p_l388_6f31287587_159
                    value_176 = value_175
                    value_158 = value_176
                else:
                    value_177 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                    value_158 = value_177
                local_t2p_l389_3da7494dc8_177 = value_158
                value_179 = local_t2p_l386_24bcf44e94_150
                value_180 = local_t2p_l387_4172b1a838_153
                value_181 = local_t2p_l389_3da7494dc8_177
                value_182 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_179, value_180, value_181, True, True)
                value_183 = local_t2p_l389_3da7494dc8_177
                value_184 = value_183
                value_185 = value_184
            else:
                pass
        else:
            pass
        value_186 = local_t2p_l380_2a14d53fa9_19
        value_187 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_186, True)
        value_188 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_187, True)
        if value_188:
            value_189 = local_t2p_l368_362cc58a57_1
            local_t2p_l390_a7b6cdc305_189 = value_189
            value_191 = local_t2p_l390_a7b6cdc305_189
            value_192 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_191, True)
            if value_192:
                value_194 = local_t2p_l377_3c3776ac74_10
                value_193 = value_194
            else:
                value_195 = local_t2p_l390_a7b6cdc305_189
                value_193 = value_195
            value_196 = value_193
            value_197 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_196, True)
            if value_197:
                value_198 = 0.0
                value_199 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_198,))
                value_200 = local_t2p_l367_14d9630820_0
                value_201 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_200, True)
                value_202 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_201, "flushSync", True)
                value_203 = value_202
                value_204 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                value_205 = local_t2p_l370_2b87c65c33_3
                value_206 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_205, True)
                value_207 = _Cell(value_206)
                value_208 = _Vector([value_207], 1)
                local_t2p_l391_0a6d4143c5_208 = _Cell(value_208)
                value_210 = local_t2p_l391_0a6d4143c5_208
                value_211 = value_210
                value_212 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_203, value_204, value_211, "", False, True)
            else:
                value_213 = local_t2p_l370_2b87c65c33_3
                value_214 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_213, True)
                value_215 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                value_216 = _Vector([], 0)
                local_t2p_l392_0156687b58_216 = _Cell(value_216)
                value_218 = local_t2p_l392_0156687b58_216
                value_219 = value_218
                value_220 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_214, value_215, value_219, "rerender", True, True)
        else:
            pass
        value_221 = local_t2p_l369_94f30f14f9_2
        value_222 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_221, "onChange", True)
        local_t2p_l393_684f42a4bb_222 = value_222
        value_224 = local_t2p_l378_4cbf8bf8ea_12
        value_225 = local_t2p_l393_684f42a4bb_222
        value_226 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_224, value_225, True)
        value_227 = local_t2p_l393_684f42a4bb_222
        value_228 = value_227
        value_229 = value_228
        value_230 = _Cell(value_229)
        value_231 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
        value_232 = _Cell(value_231)
        value_233 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsLooseEqual_118140____381cfa57de(state, value_230, value_232)
        value_234 = value_233
        value_235 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_234,))
        local_t2p_l394_ee865972b1_235 = value_235
        value_237 = local_t2p_l394_ee865972b1_235
        value_238 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_237, True)
        if value_238:
            value_240 = local_t2p_l394_ee865972b1_235
            value_239 = value_240
        else:
            value_241 = local_t2p_l378_4cbf8bf8ea_12
            value_242 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_241, True)
            local_t2p_l395_a63f6b0a08_242 = value_242
            value_244 = local_t2p_l395_a63f6b0a08_242
            value_245 = "call"
            value_246 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_245,))
            value_247 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_244, value_246, True)
            local_t2p_l396_9ca710b6bd_247 = value_247
            value_249 = local_t2p_l395_a63f6b0a08_242
            value_250 = local_t2p_l396_9ca710b6bd_247
            value_251 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_249, value_250, True)
            local_t2p_l397_42544d1d8d_251 = value_251
            value_253 = local_t2p_l397_42544d1d8d_251
            value_254 = local_t2p_l395_a63f6b0a08_242
            value_255 = local_t2p_l396_9ca710b6bd_247
            value_256 = local_t2p_l369_94f30f14f9_2
            value_257 = _Cell(value_256)
            value_258 = local_t2p_l376_fb16f85676_9
            value_259 = _Cell(value_258)
            value_260 = local_t2p_l377_3c3776ac74_10
            value_261 = _Cell(value_260)
            value_262 = _Vector([value_257, value_259, value_261], 3)
            local_t2p_l398_6356d2a8f4_262 = _Cell(value_262)
            value_264 = local_t2p_l398_6356d2a8f4_262
            value_265 = value_264
            value_266 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_253, value_254, value_255, value_265, True)
            value_267 = value_266
            value_239 = value_267
        value_268 = value_239
        value_269 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_269
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_virtual_mjs_t2p_fn_34862____0a6cf72b87 = False
def fn_chunk_react_virtual_mjs_t2p_fn_34862____0a6cf72b87(state, local_t2p_l409_9f61996219_0, local_t2p_l410_988862de5b_1, local_t2p_l411_d1da75cbbd_2, local_t2p_l412_d6f2a82f83_3, local_t2p_l413_db0194291d_4, local_t2p_l414_2e85eb511f_5, _by_value=False):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_fn_34862____0a6cf72b87"
    if not _by_value:
        local_t2p_l409_9f61996219_0 = local_t2p_l409_9f61996219_0._value if not local_t2p_l409_9f61996219_0._state else local_t2p_l409_9f61996219_0.get()
        local_t2p_l410_988862de5b_1 = local_t2p_l410_988862de5b_1._value if not local_t2p_l410_988862de5b_1._state else local_t2p_l410_988862de5b_1.get()
        local_t2p_l414_2e85eb511f_5 = local_t2p_l414_2e85eb511f_5._value if not local_t2p_l414_2e85eb511f_5._state else local_t2p_l414_2e85eb511f_5.get()
    global _linked_fn_chunk_react_virtual_mjs_t2p_fn_34862____0a6cf72b87, unit_4d89f1d7a209, unit_51fda80c043a, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn_chunk_react_virtual_mjs_t2p_fn_34862____0a6cf72b87:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_chunk_react_virtual_mjs_t2p_fn_34862____0a6cf72b87 = True
    try:
        value_7 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "state", False, True)
        local_t2p_l415_301f0c8f2d_7 = value_7
        value_9 = local_t2p_l415_301f0c8f2d_7
        value_10 = local_t2p_l409_9f61996219_0
        value_11 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_10, True)
        value_12 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_11, "current", True)
        value_13 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_9, value_12, True)
        value_14 = local_t2p_l415_301f0c8f2d_7
        value_15 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_14, True)
        local_t2p_l416_80449e707c_15 = value_15
        value_17 = "container"
        value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_17,))
        local_t2p_l417_d86c330bbb_18 = value_18
        value_20 = local_t2p_l414_2e85eb511f_5
        local_t2p_l418_86f5d81ddc_20 = value_20
        value_22 = local_t2p_l416_80449e707c_15
        value_23 = local_t2p_l417_d86c330bbb_18
        value_24 = local_t2p_l418_86f5d81ddc_20
        value_25 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_22, value_23, value_24, True, True)
        value_26 = local_t2p_l418_86f5d81ddc_20
        value_27 = value_26
        value_28 = value_27
        value_29 = local_t2p_l415_301f0c8f2d_7
        value_30 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_29, True)
        local_t2p_l419_2e543eb58d_30 = value_30
        value_32 = "lastSize"
        value_33 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_32,))
        local_t2p_l420_2323411c5e_33 = value_33
        value_35 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
        local_t2p_l421_8683cd7679_35 = value_35
        value_37 = local_t2p_l419_2e543eb58d_30
        value_38 = local_t2p_l420_2323411c5e_33
        value_39 = local_t2p_l421_8683cd7679_35
        value_40 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_37, value_38, value_39, True, True)
        value_41 = local_t2p_l421_8683cd7679_35
        value_42 = value_41
        value_43 = value_42
        value_44 = local_t2p_l414_2e85eb511f_5
        local_t2p_l422_e0d8907585_44 = value_44
        value_46 = local_t2p_l422_e0d8907585_44
        value_47 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_46, True)
        if value_47:
            value_49 = local_t2p_l415_301f0c8f2d_7
            value_50 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_49, True)
            value_51 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_50, "enabled", True)
            value_48 = value_51
        else:
            value_52 = local_t2p_l422_e0d8907585_44
            value_48 = value_52
        value_53 = value_48
        value_54 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_53, True)
        if value_54:
            value_55 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "total", False, True)
            local_t2p_l423_fc274b76e1_55 = value_55
            value_57 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "axis", False, True)
            local_t2p_l424_7b20a309d4_57 = value_57
            value_59 = local_t2p_l423_fc274b76e1_55
            value_60 = local_t2p_l410_988862de5b_1
            value_61 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_60, True)
            local_t2p_l425_ecf64a3b95_61 = value_61
            value_63 = local_t2p_l425_ecf64a3b95_61
            value_64 = "getTotalSize"
            value_65 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_64,))
            value_66 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_63, value_65, True)
            local_t2p_l426_7af04a8f4d_66 = value_66
            value_68 = local_t2p_l425_ecf64a3b95_61
            value_69 = local_t2p_l426_7af04a8f4d_66
            value_70 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_68, value_69, True)
            local_t2p_l427_7597dba74e_70 = value_70
            value_72 = local_t2p_l427_7597dba74e_70
            value_73 = local_t2p_l425_ecf64a3b95_61
            value_74 = local_t2p_l426_7af04a8f4d_66
            value_75 = _Vector([], 0)
            local_t2p_l428_bb839307d8_75 = _Cell(value_75)
            value_77 = local_t2p_l428_bb839307d8_75
            value_78 = value_77
            value_79 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_72, value_73, value_74, value_78, True)
            value_80 = value_79
            value_81 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_59, value_80, True)
            value_82 = local_t2p_l415_301f0c8f2d_7
            value_83 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_82, True)
            local_t2p_l429_566fb868c4_83 = value_83
            value_85 = "lastSize"
            value_86 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_85,))
            local_t2p_l430_688a88d892_86 = value_86
            value_88 = local_t2p_l423_fc274b76e1_55
            value_89 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_88, True)
            local_t2p_l431_a3c7a6ae7b_89 = value_89
            value_91 = local_t2p_l429_566fb868c4_83
            value_92 = local_t2p_l430_688a88d892_86
            value_93 = local_t2p_l431_a3c7a6ae7b_89
            value_94 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_91, value_92, value_93, True, True)
            value_95 = local_t2p_l431_a3c7a6ae7b_89
            value_96 = value_95
            value_97 = value_96
            value_98 = local_t2p_l424_7b20a309d4_57
            value_99 = local_t2p_l410_988862de5b_1
            value_100 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_99, True)
            value_101 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_100, "options", True)
            value_102 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_101, "horizontal", True)
            value_103 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_102, True)
            if value_103:
                value_105 = "width"
                value_106 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_105,))
                value_104 = value_106
            else:
                value_107 = "height"
                value_108 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_107,))
                value_104 = value_108
            value_109 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_98, value_104, True)
            value_110 = local_t2p_l414_2e85eb511f_5
            value_111 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_110, "style", True)
            local_t2p_l432_a407c87dff_111 = value_111
            value_113 = local_t2p_l424_7b20a309d4_57
            value_114 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_113, True)
            local_t2p_l433_9754cc4ce1_114 = value_114
            value_116 = ""
            value_117 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_116,))
            value_118 = local_t2p_l423_fc274b76e1_55
            value_119 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_118, True)
            value_120 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_119, True)
            value_121 = "px"
            value_122 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_121,))
            value_123 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_120, value_122, True)
            value_124 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_117, value_123, True)
            local_t2p_l434_82ee72bd7a_124 = value_124
            value_126 = local_t2p_l432_a407c87dff_111
            value_127 = local_t2p_l433_9754cc4ce1_114
            value_128 = local_t2p_l434_82ee72bd7a_124
            value_129 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_126, value_127, value_128, True, True)
            value_130 = local_t2p_l434_82ee72bd7a_124
            value_131 = value_130
            value_132 = value_131
        else:
            pass
        value_133 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_133
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_virtual_mjs_t2p_fn_32637____22d4bb7d8a = False
def fn_chunk_react_virtual_mjs_t2p_fn_32637____22d4bb7d8a(state, local_t2p_l502_99e128b1e4_0, local_t2p_l503_ed16e6bea3_1, local_t2p_l504_6040cb87d3_2, local_t2p_l505_c54c4e8bce_3, local_t2p_l506_edb8dfdf9f_4, local_t2p_l507_974132fc1e_5, local_t2p_l508_c00033ee7a_6, local_t2p_l509_30ff9f5cf5_7, local_t2p_l510_f728cb540b_8, _by_value=False):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_fn_32637____22d4bb7d8a"
    if not _by_value:
        local_t2p_l502_99e128b1e4_0 = local_t2p_l502_99e128b1e4_0._value if not local_t2p_l502_99e128b1e4_0._state else local_t2p_l502_99e128b1e4_0.get()
        local_t2p_l503_ed16e6bea3_1 = local_t2p_l503_ed16e6bea3_1._value if not local_t2p_l503_ed16e6bea3_1._state else local_t2p_l503_ed16e6bea3_1.get()
        local_t2p_l504_6040cb87d3_2 = local_t2p_l504_6040cb87d3_2._value if not local_t2p_l504_6040cb87d3_2._state else local_t2p_l504_6040cb87d3_2.get()
        local_t2p_l505_c54c4e8bce_3 = local_t2p_l505_c54c4e8bce_3._value if not local_t2p_l505_c54c4e8bce_3._state else local_t2p_l505_c54c4e8bce_3.get()
        local_t2p_l510_f728cb540b_8 = local_t2p_l510_f728cb540b_8._value if not local_t2p_l510_f728cb540b_8._state else local_t2p_l510_f728cb540b_8.get()
    global _linked_fn_chunk_react_virtual_mjs_t2p_fn_32637____22d4bb7d8a, unit_232313f05355, unit_30ef3e2726d9, unit_3d0c4d3b503e, unit_4029e073410b, unit_408a44ecdc23, unit_4d89f1d7a209, unit_4e31027b0653, unit_51fda80c043a, unit_73e301235121, unit_7b3fe7ddb961, unit_8e3a9c397fa9, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_aeda36f2ade4, unit_d79bc5f7d0bd, unit_de618a50001c, unit_f27a6b9cd6f7, unit_fa6768f26563
    if not _linked_fn_chunk_react_virtual_mjs_t2p_fn_32637____22d4bb7d8a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_9 as unit_30ef3e2726d9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_f as unit_4029e073410b
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_4 as unit_408a44ecdc23
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_d as unit_4e31027b0653
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_6 as unit_8e3a9c397fa9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_3 as unit_aeda36f2ade4
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_chunk_react_virtual_mjs_t2p_fn_32637____22d4bb7d8a = True
    try:
        value_10 = local_t2p_l510_f728cb540b_8
        value_11 = unit_73e301235121.fn_t2p_rt_core_ts_jsDestructurable_400083___7dbb4cf19b(state, value_10, True)
        local_t2p_l511_fda375da5f_11 = value_11
        value_13 = local_t2p_l511_fda375da5f_11
        value_14 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_13, "useFlushSync", True)
        local_t2p_l512_06d1e42187_14 = value_14
        value_16 = local_t2p_l512_06d1e42187_14
        value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_18 = _storage._equal_e18b50ad06c684(value_16, value_17)
        if value_18:
            value_20 = True
            value_21 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_20,))
            value_19 = value_21
        else:
            value_22 = local_t2p_l512_06d1e42187_14
            value_19 = value_22
        value_23 = value_19
        local_t2p_l513_e75f8ec5d5_23 = value_23
        value_25 = local_t2p_l511_fda375da5f_11
        value_26 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_25, "directDomUpdates", True)
        local_t2p_l514_a1b60fd3d9_26 = value_26
        value_28 = local_t2p_l514_a1b60fd3d9_26
        value_29 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_30 = _storage._equal_e18b50ad06c684(value_28, value_29)
        if value_30:
            value_32 = False
            value_33 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_32,))
            value_31 = value_33
        else:
            value_34 = local_t2p_l514_a1b60fd3d9_26
            value_31 = value_34
        value_35 = value_31
        local_t2p_l515_5a7553e71f_35 = value_35
        value_37 = local_t2p_l511_fda375da5f_11
        value_38 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_37, "directDomUpdatesMode", True)
        local_t2p_l516_ae30b01bc5_38 = value_38
        value_40 = local_t2p_l516_ae30b01bc5_38
        value_41 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_42 = _storage._equal_e18b50ad06c684(value_40, value_41)
        if value_42:
            value_44 = "transform"
            value_45 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_44,))
            value_43 = value_45
        else:
            value_46 = local_t2p_l516_ae30b01bc5_38
            value_43 = value_46
        value_47 = value_43
        local_t2p_l517_0d317d136f_47 = value_47
        value_49 = local_t2p_l511_fda375da5f_11
        value_50 = "directDomUpdatesMode"
        value_51 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_50,))
        value_52 = _Cell(value_51)
        value_53 = "directDomUpdates"
        value_54 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_53,))
        value_55 = _Cell(value_54)
        value_56 = "useFlushSync"
        value_57 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_56,))
        value_58 = _Cell(value_57)
        value_59 = _Vector([value_52, value_55, value_58], 3)
        local_t2p_l518_0660c091ee_59 = _Cell(value_59)
        value_61 = local_t2p_l518_0660c091ee_59
        value_62 = value_61
        value_63 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsObjectRest_403809____235554c5cf(state, value_49, value_62, True)
        local_t2p_l519_8cffd8b1b1_63 = value_63
        value_65 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "rerender", False, True)
        local_t2p_l520_24a0ed1c81_65 = value_65
        value_67 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "directRef", False, True)
        local_t2p_l521_fb7dbd9e24_67 = value_67
        value_69 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "applyContainerSize", False, True)
        local_t2p_l522_60f1e343f3_69 = value_69
        value_71 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "applyDirectStyles", False, True)
        local_t2p_l523_dc52ff6926_71 = value_71
        value_73 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "resolvedOptions", False, True)
        local_t2p_l524_fe15ee999e_73 = value_73
        value_75 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "instance", False, True)
        local_t2p_l525_a3d70e171d_75 = value_75
        value_77 = local_t2p_l520_24a0ed1c81_65
        value_78 = local_t2p_l502_99e128b1e4_0
        value_79 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_78, True)
        local_t2p_l526_573d1a5220_79 = value_79
        value_81 = local_t2p_l526_573d1a5220_79
        value_82 = "useReducer"
        value_83 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_82,))
        value_84 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_81, value_83, True)
        local_t2p_l527_e0c5459c24_84 = value_84
        value_86 = local_t2p_l526_573d1a5220_79
        value_87 = local_t2p_l527_e0c5459c24_84
        value_88 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_86, value_87, True)
        local_t2p_l528_c499f3437c_88 = value_88
        value_90 = local_t2p_l528_c499f3437c_88
        value_91 = local_t2p_l526_573d1a5220_79
        value_92 = local_t2p_l527_e0c5459c24_84
        def value_93():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_30ef3e2726d9.fn_chunk_react_virtual_mjs_t2p_call_32785___21f6c0f0ba(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_93()
            return _Function(unit_30ef3e2726d9.fn_chunk_react_virtual_mjs_t2p_call_32785___21f6c0f0ba, invoke, clone, state._function_code(unit_30ef3e2726d9.fn_chunk_react_virtual_mjs_t2p_call_32785___21f6c0f0ba), (state, ))
        value_94 = value_93()
        value_95 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 1.0, "x=>x+1", False, True, value_94, True)
        value_96 = _Cell(value_95)
        value_97 = 0.0
        value_98 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_97,))
        value_99 = _Cell(value_98)
        value_100 = _Vector([value_96, value_99], 2)
        local_t2p_l529_e1ecbfe862_100 = _Cell(value_100)
        value_102 = local_t2p_l529_e1ecbfe862_100
        value_103 = value_102
        value_104 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_90, value_91, value_92, value_103, True)
        value_105 = value_104
        value_106 = 1.0
        value_107 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_106,))
        value_108 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_105, value_107, True)
        value_109 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_77, value_108, True)
        value_110 = local_t2p_l521_fb7dbd9e24_67
        value_111 = local_t2p_l502_99e128b1e4_0
        value_112 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_111, True)
        local_t2p_l530_ba9203539e_112 = value_112
        value_114 = local_t2p_l530_ba9203539e_112
        value_115 = "useRef"
        value_116 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_115,))
        value_117 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_114, value_116, True)
        local_t2p_l531_fc838e851f_117 = value_117
        value_119 = local_t2p_l530_ba9203539e_112
        value_120 = local_t2p_l531_fc838e851f_117
        value_121 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_119, value_120, True)
        local_t2p_l532_691e756ac2_121 = value_121
        value_123 = local_t2p_l532_691e756ac2_121
        value_124 = local_t2p_l530_ba9203539e_112
        value_125 = local_t2p_l531_fc838e851f_117
        value_126 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l533_ecda6dd5e5_126 = value_126
        value_128 = local_t2p_l533_ecda6dd5e5_126
        value_129 = local_t2p_l515_5a7553e71f_35
        value_130 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_128, "enabled", value_129, True)
        value_131 = local_t2p_l533_ecda6dd5e5_126
        value_132 = local_t2p_l517_0d317d136f_47
        value_133 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_131, "mode", value_132, True)
        value_134 = local_t2p_l533_ecda6dd5e5_126
        value_135 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
        value_136 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_134, "container", value_135, True)
        value_137 = local_t2p_l533_ecda6dd5e5_126
        value_138 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
        value_139 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_137, "lastSize", value_138, True)
        value_140 = local_t2p_l533_ecda6dd5e5_126
        value_141 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "WeakMap", True, True)
        value_142 = _Vector([], 0)
        local_t2p_l534_4bfc2a95c8_142 = _Cell(value_142)
        value_144 = local_t2p_l534_4bfc2a95c8_142
        value_145 = value_144
        value_146 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_141, value_145, True)
        value_147 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_140, "lastPositions", value_146, True)
        value_148 = local_t2p_l533_ecda6dd5e5_126
        value_149 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
        value_150 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_148, "prevRange", value_149, True)
        value_151 = local_t2p_l533_ecda6dd5e5_126
        value_152 = value_151
        value_153 = _Cell(value_152)
        value_154 = _Vector([value_153], 1)
        local_t2p_l535_ce7ac7303c_154 = _Cell(value_154)
        value_156 = local_t2p_l535_ce7ac7303c_154
        value_157 = value_156
        value_158 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_123, value_124, value_125, value_157, True)
        value_159 = value_158
        value_160 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_110, value_159, True)
        value_161 = local_t2p_l521_fb7dbd9e24_67
        value_162 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_161, True)
        value_163 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_162, "current", True)
        local_t2p_l536_9efe786c56_163 = value_163
        value_165 = "enabled"
        value_166 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_165,))
        local_t2p_l537_b6bbef3564_166 = value_166
        value_168 = local_t2p_l515_5a7553e71f_35
        local_t2p_l538_5b7157ca52_168 = value_168
        value_170 = local_t2p_l536_9efe786c56_163
        value_171 = local_t2p_l537_b6bbef3564_166
        value_172 = local_t2p_l538_5b7157ca52_168
        value_173 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_170, value_171, value_172, True, True)
        value_174 = local_t2p_l538_5b7157ca52_168
        value_175 = value_174
        value_176 = value_175
        value_177 = local_t2p_l521_fb7dbd9e24_67
        value_178 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_177, True)
        value_179 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_178, "current", True)
        local_t2p_l539_8d81df9e6d_179 = value_179
        value_181 = "mode"
        value_182 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_181,))
        local_t2p_l540_bee0969299_182 = value_182
        value_184 = local_t2p_l517_0d317d136f_47
        local_t2p_l541_21c83f85b0_184 = value_184
        value_186 = local_t2p_l539_8d81df9e6d_179
        value_187 = local_t2p_l540_bee0969299_182
        value_188 = local_t2p_l541_21c83f85b0_184
        value_189 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_186, value_187, value_188, True, True)
        value_190 = local_t2p_l541_21c83f85b0_184
        value_191 = value_190
        value_192 = value_191
        value_193 = local_t2p_l522_60f1e343f3_69
        value_194 = local_t2p_l521_fb7dbd9e24_67
        value_195 = _Cell(value_194)
        def value_196(capture0):
            def invoke(argument1, argument2, argument3, argument4):
                return fn_chunk_react_virtual_mjs_t2p_call_33063___a81f4aeb3d(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
            def clone():
                value_197 = capture0._value if not capture0._state else capture0.get()
                value_198 = _Cell(value_197)
                return value_196(value_198)
            return _Function(fn_chunk_react_virtual_mjs_t2p_call_33063___a81f4aeb3d, invoke, clone, state._function_code(fn_chunk_react_virtual_mjs_t2p_call_33063___a81f4aeb3d), (state, capture0,))
        value_199 = value_196(value_195)
        value_200 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "applyContainerSize", 1.0, "instance2=>{const state=directRef.current;if(!state.enabled||!state.container)return;const totalSize=instance2.getTotalSize();if(totalSize!==state.lastSize){state.lastSize=totalSize;const sizeAxis=instance2.options.horizontal?`width`:`height`;state.container.style[sizeAxis]=`${totalSize}px`}}", False, True, value_199, True)
        value_201 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_193, value_200, True)
        value_202 = local_t2p_l523_dc52ff6926_71
        value_203 = local_t2p_l521_fb7dbd9e24_67
        value_204 = _Cell(value_203)
        value_205 = local_t2p_l522_60f1e343f3_69
        value_206 = _Cell(value_205)
        def value_207(capture0, capture1):
            def invoke(argument2, argument3, argument4, argument5):
                return unit_aeda36f2ade4.fn_chunk_react_virtual_mjs_t2p_call_33381___8bdec6ea5b(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
            def clone():
                value_208 = capture0._value if not capture0._state else capture0.get()
                value_209 = _Cell(value_208)
                value_210 = capture1._value if not capture1._state else capture1.get()
                value_211 = _Cell(value_210)
                return value_207(value_209, value_211)
            return _Function(unit_aeda36f2ade4.fn_chunk_react_virtual_mjs_t2p_call_33381___8bdec6ea5b, invoke, clone, state._function_code(unit_aeda36f2ade4.fn_chunk_react_virtual_mjs_t2p_call_33381___8bdec6ea5b), (state, capture0, capture1,))
        value_212 = value_207(value_204, value_206)
        value_213 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "applyDirectStyles", 1.0, "instance2=>{const state=directRef.current;if(!state.enabled||!state.container)return;applyContainerSize(instance2);const horizontal=!!instance2.options.horizontal;const useTransform=state.mode===`transform`;const posAxis=horizontal?`left`:`top`;const scrollMargin=instance2.options.scrollMargin;const items=instance2.getVirtualItems();for(const item of items){const next=item.start-scrollMargin;const el=instance2.elementsCache.get(item.key);if(!el)continue;if(state.lastPositions.get(el)===next)continue;state.lastPositions.set(el,next);if(useTransform)el.style.transform=horizontal?`translate3d(${next}px, 0, 0)`:`translate3d(0, ${next}px, 0)`;else el.style[posAxis]=`${next}px`}}", False, True, value_212, True)
        value_214 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_202, value_213, True)
        value_215 = local_t2p_l524_fe15ee999e_73
        value_216 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l542_38d677de85_216 = value_216
        value_218 = local_t2p_l542_38d677de85_216
        value_219 = local_t2p_l519_8cffd8b1b1_63
        value_220 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsCopyDataProperties_3963_61de14c367(state, value_218, value_219, True)
        value_221 = local_t2p_l542_38d677de85_216
        value_222 = local_t2p_l503_ed16e6bea3_1
        value_223 = _Cell(value_222)
        value_224 = local_t2p_l513_e75f8ec5d5_23
        value_225 = _Cell(value_224)
        value_226 = local_t2p_l519_8cffd8b1b1_63
        value_227 = _Cell(value_226)
        value_228 = local_t2p_l520_24a0ed1c81_65
        value_229 = _Cell(value_228)
        value_230 = local_t2p_l521_fb7dbd9e24_67
        value_231 = _Cell(value_230)
        value_232 = local_t2p_l523_dc52ff6926_71
        value_233 = _Cell(value_232)
        def value_234(capture0, capture1, capture2, capture3, capture4, capture5):
            def invoke(argument6, argument7, argument8, argument9):
                return unit_8e3a9c397fa9.fn_chunk_react_virtual_mjs_t2p_call_34107___77438a9d1d(state, capture0, capture1, capture2, capture3, capture4, capture5, _Cell(argument6), _Cell(argument7), _Cell(argument8), _Cell(argument9))
            def clone():
                value_235 = capture0._value if not capture0._state else capture0.get()
                value_236 = _Cell(value_235)
                value_237 = capture1._value if not capture1._state else capture1.get()
                value_238 = _storage._copy_e18b50ad06c684(value_237, True)
                value_239 = _Cell(value_238)
                value_240 = capture2._value if not capture2._state else capture2.get()
                value_241 = _storage._copy_e18b50ad06c684(value_240, True)
                value_242 = _Cell(value_241)
                value_243 = capture3._value if not capture3._state else capture3.get()
                value_244 = _Cell(value_243)
                value_245 = capture4._value if not capture4._state else capture4.get()
                value_246 = _Cell(value_245)
                value_247 = capture5._value if not capture5._state else capture5.get()
                value_248 = _Cell(value_247)
                return value_234(value_236, value_239, value_242, value_244, value_246, value_248)
            return _Function(unit_8e3a9c397fa9.fn_chunk_react_virtual_mjs_t2p_call_34107___77438a9d1d, invoke, clone, state._function_code(unit_8e3a9c397fa9.fn_chunk_react_virtual_mjs_t2p_call_34107___77438a9d1d), (state, capture0, capture1, capture2, capture3, capture4, capture5,))
        value_249 = value_234(value_223, value_225, value_227, value_229, value_231, value_233)
        value_250 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "onChange", 2.0, "(instance2,sync)=>{var _a;const state=directRef.current;let shouldRerender=true;if(state.enabled){applyDirectStyles(instance2);const range=instance2.range;const prev=state.prevRange;shouldRerender=!prev||prev.isScrolling!==instance2.isScrolling||prev.startIndex!==(range==null?void 0:range.startIndex)||prev.endIndex!==(range==null?void 0:range.endIndex);if(shouldRerender)state.prevRange=range?{startIndex:range.startIndex,endIndex:range.endIndex,isScrolling:instance2.isScrolling}:null}if(shouldRerender)if(useFlushSync&&sync)(0,react_dom.flushSync)(rerender);else rerender();(_a=options.onChange)==null||_a.call(options,instance2,sync)}", False, True, value_249, True)
        value_251 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_221, "onChange", value_250, True)
        value_252 = local_t2p_l542_38d677de85_216
        value_253 = value_252
        value_254 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_215, value_253, True)
        value_255 = local_t2p_l502_99e128b1e4_0
        value_256 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_255, True)
        local_t2p_l543_2f6cc98940_256 = value_256
        value_258 = local_t2p_l543_2f6cc98940_256
        value_259 = "useState"
        value_260 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_259,))
        value_261 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_258, value_260, True)
        local_t2p_l544_4bfd037262_261 = value_261
        value_263 = local_t2p_l543_2f6cc98940_256
        value_264 = local_t2p_l544_4bfd037262_261
        value_265 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_263, value_264, True)
        local_t2p_l545_923cc8f8e1_265 = value_265
        value_267 = local_t2p_l545_923cc8f8e1_265
        value_268 = local_t2p_l543_2f6cc98940_256
        value_269 = local_t2p_l544_4bfd037262_261
        value_270 = local_t2p_l504_6040cb87d3_2
        value_271 = _Cell(value_270)
        value_272 = local_t2p_l521_fb7dbd9e24_67
        value_273 = _Cell(value_272)
        value_274 = local_t2p_l524_fe15ee999e_73
        value_275 = _Cell(value_274)
        def value_276(capture0, capture1, capture2):
            def invoke(argument3, argument4, argument5, argument6):
                return unit_4029e073410b.fn_chunk_react_virtual_mjs_t2p_call_34779___c00af248b1(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4), _Cell(argument5), _Cell(argument6))
            def clone():
                value_277 = capture0._value if not capture0._state else capture0.get()
                value_278 = _Cell(value_277)
                value_279 = capture1._value if not capture1._state else capture1.get()
                value_280 = _Cell(value_279)
                value_281 = capture2._value if not capture2._state else capture2.get()
                value_282 = _Cell(value_281)
                return value_276(value_278, value_280, value_282)
            return _Function(unit_4029e073410b.fn_chunk_react_virtual_mjs_t2p_call_34779___c00af248b1, invoke, clone, state._function_code(unit_4029e073410b.fn_chunk_react_virtual_mjs_t2p_call_34779___c00af248b1), (state, capture0, capture1, capture2,))
        value_283 = value_276(value_271, value_273, value_275)
        value_284 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 0.0, "()=>{const v=new Virtualizer(resolvedOptions);return Object.assign(v,{containerRef:node=>{const state=directRef.current;state.container=node;state.lastSize=null;if(node&&state.enabled){const total=v.getTotalSize();state.lastSize=total;const axis=v.options.horizontal?`width`:`height`;node.style[axis]=`${total}px`}}})}", False, True, value_283, True)
        value_285 = _Cell(value_284)
        value_286 = _Vector([value_285], 1)
        local_t2p_l546_a6850d7b55_286 = _Cell(value_286)
        value_288 = local_t2p_l546_a6850d7b55_286
        value_289 = value_288
        value_290 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_267, value_268, value_269, value_289, True)
        value_291 = value_290
        value_292 = unit_de618a50001c.fn_t2p_rt_core_ts_jsArrayOf_401150____0f13aff472(state, value_291, True)
        local_t2p_l547_9596fa1b52_292 = value_292
        value_294 = local_t2p_l525_a3d70e171d_75
        local_t2p_l548_ea772ff224_294 = _Cell(None, False)
        value_296 = None
        try:
            try:
                value_298 = local_t2p_l547_9596fa1b52_292
                value_299 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsDestructureGet_401980___579aabc087(state, value_298, 0.0, True)
                local_t2p_l548_ea772ff224_294._value = value_299
                local_t2p_l548_ea772ff224_294._state = 0
            except _Thrown as value_297:
                if value_297.type_key == "_exception_e18b50ad06c684":
                    local_t2p_l549_ee579b0f4e_299 = _Cell(value_297.value)
                    value_301 = None
                    try:
                        try:
                            def value_303():
                                nonlocal local_t2p_l502_99e128b1e4_0, local_t2p_l503_ed16e6bea3_1, local_t2p_l504_6040cb87d3_2, local_t2p_l505_c54c4e8bce_3, local_t2p_l510_f728cb540b_8
                                value_304 = None
                                try:
                                    try:
                                        value_306 = local_t2p_l547_9596fa1b52_292
                                        value_307 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDestructureClose_403239_28bf4dc6de(state, value_306, True)
                                    except _Thrown as value_305:
                                        if value_305.type_key == "_exception_e18b50ad06c684":
                                            local_t2p_l550_f2642d36b1_307 = _Cell(value_305.value)
                                        else:
                                            raise
                                except BaseException as value_305:
                                    value_304 = value_305
                                if not isinstance(value_304, (_Exit, _Abort)):
                                    try:
                                        with _Unwinding(state, value_304):
                                            pass
                                    except BaseException as value_305:
                                        value_304 = value_305
                                if value_304 is not None:
                                    raise value_304
                            value_303()
                        except _Thrown as value_302:
                            if value_302.type_key == "_exception_e18b50ad06c684":
                                local_t2p_l551_4aa9d21e64_308 = _Cell(value_302.value)
                            else:
                                raise
                    except BaseException as value_302:
                        value_301 = value_302
                    if not isinstance(value_301, (_Exit, _Abort)):
                        try:
                            with _Unwinding(state, value_301):
                                pass
                        except BaseException as value_302:
                            value_301 = value_302
                    if value_301 is not None:
                        raise value_301
                    value_310 = local_t2p_l549_ee579b0f4e_299._value if not local_t2p_l549_ee579b0f4e_299._state else local_t2p_l549_ee579b0f4e_299.get()
                    raise _Thrown("_exception_e18b50ad06c684", value_310, True)
                else:
                    raise
        except BaseException as value_297:
            value_296 = value_297
        if not isinstance(value_296, (_Exit, _Abort)):
            try:
                with _Unwinding(state, value_296):
                    pass
            except BaseException as value_297:
                value_296 = value_297
        if value_296 is not None:
            raise value_296
        value_311 = local_t2p_l548_ea772ff224_294._value if not local_t2p_l548_ea772ff224_294._state else local_t2p_l548_ea772ff224_294.get()
        value_312 = value_311
        value_313 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_294, value_312, True)
        value_314 = local_t2p_l547_9596fa1b52_292
        value_315 = unit_73e301235121.fn_t2p_rt_core_ts_jsDestructureFinish_40290_ccf01f8cd9(state, value_314, 1.0, True)
        value_316 = local_t2p_l525_a3d70e171d_75
        value_317 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_316, True)
        local_t2p_l552_26016538c9_317 = value_317
        value_319 = local_t2p_l552_26016538c9_317
        value_320 = "setOptions"
        value_321 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_320,))
        value_322 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_319, value_321, True)
        local_t2p_l553_2a47907632_322 = value_322
        value_324 = local_t2p_l552_26016538c9_317
        value_325 = local_t2p_l553_2a47907632_322
        value_326 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_324, value_325, True)
        local_t2p_l554_0f472eb6b2_326 = value_326
        value_328 = local_t2p_l554_0f472eb6b2_326
        value_329 = local_t2p_l552_26016538c9_317
        value_330 = local_t2p_l553_2a47907632_322
        value_331 = local_t2p_l524_fe15ee999e_73
        value_332 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_331, True)
        value_333 = _Cell(value_332)
        value_334 = _Vector([value_333], 1)
        local_t2p_l555_dfdcbc3755_334 = _Cell(value_334)
        value_336 = local_t2p_l555_dfdcbc3755_334
        value_337 = value_336
        value_338 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_328, value_329, value_330, value_337, True)
        value_339 = value_338
        value_340 = local_t2p_l505_c54c4e8bce_3
        value_341 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_340, True)
        value_342 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_343 = local_t2p_l525_a3d70e171d_75
        value_344 = _Cell(value_343)
        def value_345(capture0):
            def invoke(argument1, argument2, argument3, argument4):
                return unit_4e31027b0653.fn_chunk_react_virtual_mjs_t2p_call_35162___c2fe29fba8(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
            def clone():
                value_346 = capture0._value if not capture0._state else capture0.get()
                value_347 = _Cell(value_346)
                return value_345(value_347)
            return _Function(unit_4e31027b0653.fn_chunk_react_virtual_mjs_t2p_call_35162___c2fe29fba8, invoke, clone, state._function_code(unit_4e31027b0653.fn_chunk_react_virtual_mjs_t2p_call_35162___c2fe29fba8), (state, capture0,))
        value_348 = value_345(value_344)
        value_349 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 0.0, "()=>{return instance._didMount()}", False, True, value_348, True)
        value_350 = _Cell(value_349)
        value_351 = _Vector([], 0)
        local_t2p_l556_15b400df29_351 = _Cell(value_351)
        value_353 = local_t2p_l556_15b400df29_351
        value_354 = value_353
        value_355 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_354, True)
        value_356 = _Cell(value_355)
        value_357 = _Vector([value_350, value_356], 2)
        local_t2p_l557_e2803761bd_357 = _Cell(value_357)
        value_359 = local_t2p_l557_e2803761bd_357
        value_360 = value_359
        value_361 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_341, value_342, value_360, "useIsomorphicLayoutEffect", True, True)
        value_362 = local_t2p_l505_c54c4e8bce_3
        value_363 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_362, True)
        value_364 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_365 = local_t2p_l522_60f1e343f3_69
        value_366 = _Cell(value_365)
        value_367 = local_t2p_l525_a3d70e171d_75
        value_368 = _Cell(value_367)
        def value_369(capture0, capture1):
            def invoke(argument2, argument3, argument4, argument5):
                return unit_4e31027b0653.fn_chunk_react_virtual_mjs_t2p_call_35226___20a6b30194(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
            def clone():
                value_370 = capture0._value if not capture0._state else capture0.get()
                value_371 = _Cell(value_370)
                value_372 = capture1._value if not capture1._state else capture1.get()
                value_373 = _Cell(value_372)
                return value_369(value_371, value_373)
            return _Function(unit_4e31027b0653.fn_chunk_react_virtual_mjs_t2p_call_35226___20a6b30194, invoke, clone, state._function_code(unit_4e31027b0653.fn_chunk_react_virtual_mjs_t2p_call_35226___20a6b30194), (state, capture0, capture1,))
        value_374 = value_369(value_366, value_368)
        value_375 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 0.0, "()=>{applyContainerSize(instance);return instance._willUpdate()}", False, True, value_374, True)
        value_376 = _Cell(value_375)
        value_377 = _Vector([value_376], 1)
        local_t2p_l558_a50ee4c0e6_377 = _Cell(value_377)
        value_379 = local_t2p_l558_a50ee4c0e6_377
        value_380 = value_379
        value_381 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_363, value_364, value_380, "useIsomorphicLayoutEffect", True, True)
        value_382 = local_t2p_l505_c54c4e8bce_3
        value_383 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_382, True)
        value_384 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_385 = local_t2p_l523_dc52ff6926_71
        value_386 = _Cell(value_385)
        value_387 = local_t2p_l525_a3d70e171d_75
        value_388 = _Cell(value_387)
        def value_389(capture0, capture1):
            def invoke(argument2, argument3, argument4, argument5):
                return unit_408a44ecdc23.fn_chunk_react_virtual_mjs_t2p_call_35318___7755b074dc(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
            def clone():
                value_390 = capture0._value if not capture0._state else capture0.get()
                value_391 = _Cell(value_390)
                value_392 = capture1._value if not capture1._state else capture1.get()
                value_393 = _Cell(value_392)
                return value_389(value_391, value_393)
            return _Function(unit_408a44ecdc23.fn_chunk_react_virtual_mjs_t2p_call_35318___7755b074dc, invoke, clone, state._function_code(unit_408a44ecdc23.fn_chunk_react_virtual_mjs_t2p_call_35318___7755b074dc), (state, capture0, capture1,))
        value_394 = value_389(value_386, value_388)
        value_395 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 0.0, "()=>{applyDirectStyles(instance)}", False, True, value_394, True)
        value_396 = _Cell(value_395)
        value_397 = _Vector([value_396], 1)
        local_t2p_l559_2c535902bc_397 = _Cell(value_397)
        value_399 = local_t2p_l559_2c535902bc_397
        value_400 = value_399
        value_401 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_383, value_384, value_400, "useIsomorphicLayoutEffect", True, True)
        value_402 = local_t2p_l525_a3d70e171d_75
        value_403 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_402, True)
        raise _Return(value_403)
        value_404 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        raise _Return(value_404)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_virtual_mjs_t2p_fn_2927____fb9f8def13 = False
def fn_chunk_react_virtual_mjs_t2p_fn_2927____fb9f8def13(state, local_t2p_l804_35ac0914a3_0, local_t2p_l805_7b21692dbc_1, local_t2p_l806_16615175a1_2):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_fn_2927____fb9f8def13"
    global _linked_fn_chunk_react_virtual_mjs_t2p_fn_2927____fb9f8def13, unit_d79bc5f7d0bd
    if not _linked_fn_chunk_react_virtual_mjs_t2p_fn_2927____fb9f8def13:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_chunk_react_virtual_mjs_t2p_fn_2927____fb9f8def13 = True
    _leaf_result = None
    value_4 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
    _leaf_result = value_4
    return _leaf_result

_linked_fn_chunk_react_virtual_mjs_t2p_fn_3001____64fe9067b1 = False
def fn_chunk_react_virtual_mjs_t2p_fn_3001____64fe9067b1(state, local_t2p_l811_dbc73851c1_0, local_t2p_l812_8be75d12a9_1, local_t2p_l813_c80be2be52_2, local_t2p_l814_96e50a172b_3, local_t2p_l815_2b5c5f8886_4, local_t2p_l816_7a38bb7514_5, local_t2p_l817_3c945fe32a_6, _by_value=False):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_fn_3001____64fe9067b1"
    if not _by_value:
        local_t2p_l811_dbc73851c1_0 = local_t2p_l811_dbc73851c1_0._value if not local_t2p_l811_dbc73851c1_0._state else local_t2p_l811_dbc73851c1_0.get()
        local_t2p_l812_8be75d12a9_1 = local_t2p_l812_8be75d12a9_1._value if not local_t2p_l812_8be75d12a9_1._state else local_t2p_l812_8be75d12a9_1.get()
        local_t2p_l813_c80be2be52_2 = local_t2p_l813_c80be2be52_2._value if not local_t2p_l813_c80be2be52_2._state else local_t2p_l813_c80be2be52_2.get()
        local_t2p_l814_96e50a172b_3 = local_t2p_l814_96e50a172b_3._value if not local_t2p_l814_96e50a172b_3._state else local_t2p_l814_96e50a172b_3.get()
    global _linked_fn_chunk_react_virtual_mjs_t2p_fn_3001____64fe9067b1, unit_232313f05355, unit_3d0c4d3b503e, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn_chunk_react_virtual_mjs_t2p_fn_3001____64fe9067b1:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_chunk_react_virtual_mjs_t2p_fn_3001____64fe9067b1 = True
    try:
        value_8 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "entry", False, True)
        local_t2p_l818_9c61db4393_8 = value_8
        value_10 = local_t2p_l818_9c61db4393_8
        value_11 = local_t2p_l814_96e50a172b_3
        value_12 = 0.0
        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_12,))
        value_14 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_11, value_13, True)
        value_15 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_10, value_14, True)
        value_16 = local_t2p_l818_9c61db4393_8
        value_17 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_16, True)
        value_18 = _Cell(value_17)
        value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
        value_20 = _Cell(value_19)
        value_21 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsLooseEqual_118140____381cfa57de(state, value_18, value_20)
        value_22 = value_21
        value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_22,))
        value_24 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_23, True)
        if value_24:
            value_26 = 0.0
            value_27 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_26,))
            value_28 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_29 = value_28
            value_25 = value_29
        else:
            value_30 = local_t2p_l818_9c61db4393_8
            value_31 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_30, True)
            value_32 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_31, "borderBoxSize", True)
            value_25 = value_32
        value_33 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_25, True)
        if value_33:
            value_34 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "box", False, True)
            local_t2p_l819_ac1b72ef0e_34 = value_34
            value_36 = local_t2p_l819_ac1b72ef0e_34
            value_37 = local_t2p_l818_9c61db4393_8
            value_38 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_37, True)
            value_39 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_38, "borderBoxSize", True)
            value_40 = 0.0
            value_41 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_40,))
            value_42 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_39, value_41, True)
            value_43 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_36, value_42, True)
            value_44 = local_t2p_l819_ac1b72ef0e_34
            value_45 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_44, True)
            value_46 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_45, True)
            if value_46:
                value_47 = local_t2p_l813_c80be2be52_2
                value_48 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_47, True)
                value_49 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                value_50 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
                local_t2p_l820_155c17c366_50 = value_50
                value_52 = local_t2p_l820_155c17c366_50
                value_53 = local_t2p_l819_ac1b72ef0e_34
                value_54 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_53, True)
                value_55 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_54, "inlineSize", True)
                value_56 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_52, "width", value_55, True)
                value_57 = local_t2p_l820_155c17c366_50
                value_58 = local_t2p_l819_ac1b72ef0e_34
                value_59 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_58, True)
                value_60 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_59, "blockSize", True)
                value_61 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_57, "height", value_60, True)
                value_62 = local_t2p_l820_155c17c366_50
                value_63 = value_62
                value_64 = _Cell(value_63)
                value_65 = _Vector([value_64], 1)
                local_t2p_l821_1fd1a58e33_65 = _Cell(value_65)
                value_67 = local_t2p_l821_1fd1a58e33_65
                value_68 = value_67
                value_69 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_48, value_49, value_68, "handler", True, True)
                value_70 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                return value_70
            else:
                pass
        else:
            pass
        value_71 = local_t2p_l813_c80be2be52_2
        value_72 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_71, True)
        value_73 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_74 = local_t2p_l811_dbc73851c1_0
        value_75 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_74, True)
        value_76 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_77 = local_t2p_l812_8be75d12a9_1
        value_78 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_77, True)
        value_79 = _Cell(value_78)
        value_80 = _Vector([value_79], 1)
        local_t2p_l822_2e65f76d5d_80 = _Cell(value_80)
        value_82 = local_t2p_l822_2e65f76d5d_80
        value_83 = value_82
        value_84 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_75, value_76, value_83, "getRect", True, True)
        value_85 = _Cell(value_84)
        value_86 = _Vector([value_85], 1)
        local_t2p_l823_f61a35aebc_86 = _Cell(value_86)
        value_88 = local_t2p_l823_f61a35aebc_86
        value_89 = value_88
        value_90 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_72, value_73, value_89, "handler", True, True)
        value_91 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_91
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_virtual_mjs_t2p_fn_2623____c48a353f35 = False
def fn_chunk_react_virtual_mjs_t2p_fn_2623____c48a353f35(state, local_t2p_l866_cb98f1d38d_0, local_t2p_l867_d5f4830ac0_1, local_t2p_l868_2819ecb2dc_2, local_t2p_l869_068c6b426f_3, local_t2p_l870_1c97df3b8c_4, local_t2p_l871_93477ab4a2_5, _by_value=False):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_fn_2623____c48a353f35"
    if not _by_value:
        local_t2p_l866_cb98f1d38d_0 = local_t2p_l866_cb98f1d38d_0._value if not local_t2p_l866_cb98f1d38d_0._state else local_t2p_l866_cb98f1d38d_0.get()
        local_t2p_l870_1c97df3b8c_4 = local_t2p_l870_1c97df3b8c_4._value if not local_t2p_l870_1c97df3b8c_4._state else local_t2p_l870_1c97df3b8c_4.get()
        local_t2p_l871_93477ab4a2_5 = local_t2p_l871_93477ab4a2_5._value if not local_t2p_l871_93477ab4a2_5._state else local_t2p_l871_93477ab4a2_5.get()
    global _linked_fn_chunk_react_virtual_mjs_t2p_fn_2623____c48a353f35, unit_232313f05355, unit_4e31027b0653, unit_51fda80c043a, unit_73e301235121, unit_7b3fe7ddb961, unit_8e3a9c397fa9, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_e42c445a551a, unit_e68ed830658d, unit_fa6768f26563
    if not _linked_fn_chunk_react_virtual_mjs_t2p_fn_2623____c48a353f35:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_d as unit_4e31027b0653
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_6 as unit_8e3a9c397fa9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_b as unit_e42c445a551a
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_e as unit_e68ed830658d
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_chunk_react_virtual_mjs_t2p_fn_2623____c48a353f35 = True
    try:
        value_7 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "element", False, True)
        local_t2p_l872_b37558516d_7 = value_7
        value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "targetWindow", False, True)
        local_t2p_l873_0f0d041dcc_9 = value_9
        value_11 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "handler", False, True)
        local_t2p_l874_6b05b47c9c_11 = value_11
        value_13 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "observer", False, True)
        local_t2p_l875_a1e9e482e6_13 = value_13
        value_15 = local_t2p_l872_b37558516d_7
        value_16 = local_t2p_l870_1c97df3b8c_4
        value_17 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_16, "scrollElement", True)
        value_18 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_15, value_17, True)
        value_19 = local_t2p_l872_b37558516d_7
        value_20 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_19, True)
        value_21 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_20, True)
        value_22 = not (value_21)
        value_23 = value_22
        value_24 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_23,))
        value_25 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_24, True)
        if value_25:
            value_26 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            return value_26
        else:
            pass
        value_27 = local_t2p_l873_0f0d041dcc_9
        value_28 = local_t2p_l870_1c97df3b8c_4
        value_29 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_28, "targetWindow", True)
        value_30 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_27, value_29, True)
        value_31 = local_t2p_l873_0f0d041dcc_9
        value_32 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_31, True)
        value_33 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_32, True)
        value_34 = not (value_33)
        value_35 = value_34
        value_36 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_35,))
        value_37 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_36, True)
        if value_37:
            value_38 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            return value_38
        else:
            pass
        value_39 = local_t2p_l874_6b05b47c9c_11
        value_40 = local_t2p_l871_93477ab4a2_5
        value_41 = _Cell(value_40)
        def value_42(capture0):
            def invoke(argument1, argument2, argument3, argument4):
                return unit_8e3a9c397fa9.fn_chunk_react_virtual_mjs_t2p_call_2774____eb0fd3a708(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
            def clone():
                value_43 = capture0._value if not capture0._state else capture0.get()
                value_44 = _storage._copy_e18b50ad06c684(value_43, True)
                value_45 = _Cell(value_44)
                return value_42(value_45)
            return _Function(unit_8e3a9c397fa9.fn_chunk_react_virtual_mjs_t2p_call_2774____eb0fd3a708, invoke, clone, state._function_code(unit_8e3a9c397fa9.fn_chunk_react_virtual_mjs_t2p_call_2774____eb0fd3a708), (state, capture0,))
        value_46 = value_42(value_41)
        value_47 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "handler", 1.0, "rect=>{const{width,height}=rect;cb({width:Math.round(width),height:Math.round(height)})}", False, True, value_46, True)
        value_48 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_39, value_47, True)
        value_49 = local_t2p_l874_6b05b47c9c_11
        value_50 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_49, True)
        value_51 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_52 = local_t2p_l866_cb98f1d38d_0
        value_53 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_52, True)
        value_54 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_55 = local_t2p_l872_b37558516d_7
        value_56 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_55, True)
        value_57 = _Cell(value_56)
        value_58 = _Vector([value_57], 1)
        local_t2p_l876_47a0f54ff9_58 = _Cell(value_58)
        value_60 = local_t2p_l876_47a0f54ff9_58
        value_61 = value_60
        value_62 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_53, value_54, value_61, "getRect", True, True)
        value_63 = _Cell(value_62)
        value_64 = _Vector([value_63], 1)
        local_t2p_l877_419d30831f_64 = _Cell(value_64)
        value_66 = local_t2p_l877_419d30831f_64
        value_67 = value_66
        value_68 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_50, value_51, value_67, "handler", True, True)
        value_69 = local_t2p_l873_0f0d041dcc_9
        value_70 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_69, True)
        value_71 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_70, "ResizeObserver", True)
        value_72 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_71, True)
        value_73 = not (value_72)
        value_74 = value_73
        value_75 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_74,))
        value_76 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_75, True)
        if value_76:
            def value_77():
                def invoke(argument0, argument1, argument2, argument3):
                    return unit_e68ed830658d.fn_chunk_react_virtual_mjs_t2p_call_2927____a30e09e0ad(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                def clone():
                    return value_77()
                return _Function(unit_e68ed830658d.fn_chunk_react_virtual_mjs_t2p_call_2927____a30e09e0ad, invoke, clone, state._function_code(unit_e68ed830658d.fn_chunk_react_virtual_mjs_t2p_call_2927____a30e09e0ad), (state, ))
            value_78 = value_77()
            value_79 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 0.0, "()=>{}", False, True, value_78, True)
            return value_79
        else:
            pass
        value_80 = local_t2p_l875_a1e9e482e6_13
        value_81 = local_t2p_l873_0f0d041dcc_9
        value_82 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_81, True)
        value_83 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_82, "ResizeObserver", True)
        value_84 = local_t2p_l866_cb98f1d38d_0
        value_85 = _Cell(value_84)
        value_86 = local_t2p_l870_1c97df3b8c_4
        value_87 = _Cell(value_86)
        value_88 = local_t2p_l872_b37558516d_7
        value_89 = _Cell(value_88)
        value_90 = local_t2p_l874_6b05b47c9c_11
        value_91 = _Cell(value_90)
        def value_92(capture0, capture1, capture2, capture3):
            def invoke(argument4, argument5, argument6, argument7):
                return unit_4e31027b0653.fn_chunk_react_virtual_mjs_t2p_call_2981____85dda98345(state, capture0, capture1, capture2, capture3, _Cell(argument4), _Cell(argument5), _Cell(argument6), _Cell(argument7))
            def clone():
                value_93 = capture0._value if not capture0._state else capture0.get()
                value_94 = _Cell(value_93)
                value_95 = capture1._value if not capture1._state else capture1.get()
                value_96 = _storage._copy_e18b50ad06c684(value_95, True)
                value_97 = _Cell(value_96)
                value_98 = capture2._value if not capture2._state else capture2.get()
                value_99 = _Cell(value_98)
                value_100 = capture3._value if not capture3._state else capture3.get()
                value_101 = _Cell(value_100)
                return value_92(value_94, value_97, value_99, value_101)
            return _Function(unit_4e31027b0653.fn_chunk_react_virtual_mjs_t2p_call_2981____85dda98345, invoke, clone, state._function_code(unit_4e31027b0653.fn_chunk_react_virtual_mjs_t2p_call_2981____85dda98345), (state, capture0, capture1, capture2, capture3,))
        value_102 = value_92(value_85, value_87, value_89, value_91)
        value_103 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 1.0, "entries=>{const run=()=>{const entry=entries[0];if(entry==null?void 0:entry.borderBoxSize){const box=entry.borderBoxSize[0];if(box){handler({width:box.inlineSize,height:box.blockSize});return}}handler(getRect(element))};instance.options.useAnimationFrameWithResizeObserver?requestAnimationFrame(run):run()}", False, True, value_102, True)
        value_104 = _Cell(value_103)
        value_105 = _Vector([value_104], 1)
        local_t2p_l878_8a378dbd45_105 = _Cell(value_105)
        value_107 = local_t2p_l878_8a378dbd45_105
        value_108 = value_107
        value_109 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_83, value_108, True)
        value_110 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_80, value_109, True)
        value_111 = local_t2p_l875_a1e9e482e6_13
        value_112 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_111, True)
        local_t2p_l879_00509f165a_112 = value_112
        value_114 = local_t2p_l879_00509f165a_112
        value_115 = "observe"
        value_116 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_115,))
        value_117 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_114, value_116, True)
        local_t2p_l880_52670afae0_117 = value_117
        value_119 = local_t2p_l879_00509f165a_112
        value_120 = local_t2p_l880_52670afae0_117
        value_121 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_119, value_120, True)
        local_t2p_l881_b4a7eb71be_121 = value_121
        value_123 = local_t2p_l881_b4a7eb71be_121
        value_124 = local_t2p_l879_00509f165a_112
        value_125 = local_t2p_l880_52670afae0_117
        value_126 = local_t2p_l872_b37558516d_7
        value_127 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_126, True)
        value_128 = _Cell(value_127)
        value_129 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l882_9d551eadc5_129 = value_129
        value_131 = local_t2p_l882_9d551eadc5_129
        value_132 = "border-box"
        value_133 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_132,))
        value_134 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_131, "box", value_133, True)
        value_135 = local_t2p_l882_9d551eadc5_129
        value_136 = value_135
        value_137 = _Cell(value_136)
        value_138 = _Vector([value_128, value_137], 2)
        local_t2p_l883_04753322ef_138 = _Cell(value_138)
        value_140 = local_t2p_l883_04753322ef_138
        value_141 = value_140
        value_142 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_123, value_124, value_125, value_141, True)
        value_143 = value_142
        value_144 = local_t2p_l872_b37558516d_7
        value_145 = _Cell(value_144)
        value_146 = local_t2p_l875_a1e9e482e6_13
        value_147 = _Cell(value_146)
        def value_148(capture0, capture1):
            def invoke(argument2, argument3, argument4, argument5):
                return unit_e42c445a551a.fn_chunk_react_virtual_mjs_t2p_call_3340____a745355e70(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
            def clone():
                value_149 = capture0._value if not capture0._state else capture0.get()
                value_150 = _Cell(value_149)
                value_151 = capture1._value if not capture1._state else capture1.get()
                value_152 = _Cell(value_151)
                return value_148(value_150, value_152)
            return _Function(unit_e42c445a551a.fn_chunk_react_virtual_mjs_t2p_call_3340____a745355e70, invoke, clone, state._function_code(unit_e42c445a551a.fn_chunk_react_virtual_mjs_t2p_call_3340____a745355e70), (state, capture0, capture1,))
        value_153 = value_148(value_145, value_147)
        value_154 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 0.0, "()=>{observer.unobserve(element)}", False, True, value_153, True)
        return value_154
        value_155 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_155
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_virtual_mjs_t2p_fn_4722____eebc6021d7 = False
def fn_chunk_react_virtual_mjs_t2p_fn_4722____eebc6021d7(state, local_t2p_l1070_222e61ecf2_0, local_t2p_l1071_f0f9021633_1, local_t2p_l1072_381d99d455_2, local_t2p_l1073_d3f4cd62d8_3, local_t2p_l1074_a84142884e_4, local_t2p_l1075_ffeb29e619_5, _by_value=False):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_fn_4722____eebc6021d7"
    if not _by_value:
        local_t2p_l1070_222e61ecf2_0 = local_t2p_l1070_222e61ecf2_0._value if not local_t2p_l1070_222e61ecf2_0._state else local_t2p_l1070_222e61ecf2_0.get()
        local_t2p_l1074_a84142884e_4 = local_t2p_l1074_a84142884e_4._value if not local_t2p_l1074_a84142884e_4._state else local_t2p_l1074_a84142884e_4.get()
        local_t2p_l1075_ffeb29e619_5 = local_t2p_l1075_ffeb29e619_5._value if not local_t2p_l1075_ffeb29e619_5._state else local_t2p_l1075_ffeb29e619_5.get()
    global _linked_fn_chunk_react_virtual_mjs_t2p_fn_4722____eebc6021d7, unit_8e3a9c397fa9, unit_978244ecfe9e, unit_a28d0c353178, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_chunk_react_virtual_mjs_t2p_fn_4722____eebc6021d7:
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_6 as unit_8e3a9c397fa9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_chunk_react_virtual_mjs_t2p_fn_4722____eebc6021d7 = True
    try:
        value_7 = local_t2p_l1070_222e61ecf2_0
        value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_7, True)
        value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_10 = local_t2p_l1074_a84142884e_4
        value_11 = _Cell(value_10)
        value_12 = local_t2p_l1075_ffeb29e619_5
        value_13 = _Cell(value_12)
        value_14 = local_t2p_l1074_a84142884e_4
        value_15 = _Cell(value_14)
        def value_16(capture0):
            def invoke(argument1, argument2, argument3, argument4):
                return unit_8e3a9c397fa9.fn_chunk_react_virtual_mjs_t2p_call_4763____097512bc1c(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
            def clone():
                value_17 = capture0._value if not capture0._state else capture0.get()
                value_18 = _storage._copy_e18b50ad06c684(value_17, True)
                value_19 = _Cell(value_18)
                return value_16(value_19)
            return _Function(unit_8e3a9c397fa9.fn_chunk_react_virtual_mjs_t2p_call_4763____097512bc1c, invoke, clone, state._function_code(unit_8e3a9c397fa9.fn_chunk_react_virtual_mjs_t2p_call_4763____097512bc1c), (state, capture0,))
        value_20 = value_16(value_15)
        value_21 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 1.0, "el=>{const{horizontal,isRtl}=instance.options;return horizontal?el.scrollLeft*(isRtl&&-1||1):el.scrollTop}", False, True, value_20, True)
        value_22 = _Cell(value_21)
        value_23 = _Vector([value_11, value_13, value_22], 3)
        local_t2p_l1076_f52cbb6b74_23 = _Cell(value_23)
        value_25 = local_t2p_l1076_f52cbb6b74_23
        value_26 = value_25
        value_27 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_8, value_9, value_26, "observeOffset", True, True)
        return value_27
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_virtual_mjs_t2p_call_4722____2465485266 = False
def fn_chunk_react_virtual_mjs_t2p_call_4722____2465485266(state, local_t2p_l1077_62f6da52b6_0, local_t2p_l1078_67d9741ce8_1, local_t2p_l1079_9cc8432b89_2, local_t2p_l1080_1e6d6bb388_3, local_t2p_l1081_3a73078b19_4, _by_value=False):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_call_4722____2465485266"
    if not _by_value:
        local_t2p_l1077_62f6da52b6_0 = local_t2p_l1077_62f6da52b6_0._value if not local_t2p_l1077_62f6da52b6_0._state else local_t2p_l1077_62f6da52b6_0.get()
        local_t2p_l1078_67d9741ce8_1 = local_t2p_l1078_67d9741ce8_1._value if not local_t2p_l1078_67d9741ce8_1._state else local_t2p_l1078_67d9741ce8_1.get()
        local_t2p_l1079_9cc8432b89_2 = local_t2p_l1079_9cc8432b89_2._value if not local_t2p_l1079_9cc8432b89_2._state else local_t2p_l1079_9cc8432b89_2.get()
        local_t2p_l1081_3a73078b19_4 = local_t2p_l1081_3a73078b19_4._value if not local_t2p_l1081_3a73078b19_4._state else local_t2p_l1081_3a73078b19_4.get()
    global _linked_fn_chunk_react_virtual_mjs_t2p_call_4722____2465485266, unit_51fda80c043a
    if not _linked_fn_chunk_react_virtual_mjs_t2p_call_4722____2465485266:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_chunk_react_virtual_mjs_t2p_call_4722____2465485266 = True
    try:
        value_6 = local_t2p_l1077_62f6da52b6_0
        value_7 = local_t2p_l1081_3a73078b19_4
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l1078_67d9741ce8_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l1079_9cc8432b89_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l1081_3a73078b19_4
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 0.0, True)
        value_15 = local_t2p_l1081_3a73078b19_4
        value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_15, 1.0, True)
        value_17 = fn_chunk_react_virtual_mjs_t2p_fn_4722____eebc6021d7(state, value_6, value_8, value_10, value_12, value_14, value_16, True)
        return value_17
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_virtual_mjs_t2p_call_4938____86873be710 = False
def fn_chunk_react_virtual_mjs_t2p_call_4938____86873be710(state, local_t2p_l1087_3316335c97_0, local_t2p_l1088_6ec90a5108_1, local_t2p_l1089_a8052eb324_2, local_t2p_l1090_04032e6ced_3, local_t2p_l1091_b2f5ec971b_4, _by_value=False):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_call_4938____86873be710"
    if not _by_value:
        local_t2p_l1087_3316335c97_0 = local_t2p_l1087_3316335c97_0._value if not local_t2p_l1087_3316335c97_0._state else local_t2p_l1087_3316335c97_0.get()
        local_t2p_l1088_6ec90a5108_1 = local_t2p_l1088_6ec90a5108_1._value if not local_t2p_l1088_6ec90a5108_1._state else local_t2p_l1088_6ec90a5108_1.get()
        local_t2p_l1089_a8052eb324_2 = local_t2p_l1089_a8052eb324_2._value if not local_t2p_l1089_a8052eb324_2._state else local_t2p_l1089_a8052eb324_2.get()
        local_t2p_l1091_b2f5ec971b_4 = local_t2p_l1091_b2f5ec971b_4._value if not local_t2p_l1091_b2f5ec971b_4._state else local_t2p_l1091_b2f5ec971b_4.get()
    global _linked_fn_chunk_react_virtual_mjs_t2p_call_4938____86873be710, unit_51fda80c043a, unit_9e9201baafa1
    if not _linked_fn_chunk_react_virtual_mjs_t2p_call_4938____86873be710:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_7 as unit_9e9201baafa1
        _linked_fn_chunk_react_virtual_mjs_t2p_call_4938____86873be710 = True
    try:
        value_6 = local_t2p_l1087_3316335c97_0
        value_7 = local_t2p_l1091_b2f5ec971b_4
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l1088_6ec90a5108_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l1089_a8052eb324_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l1091_b2f5ec971b_4
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 0.0, True)
        value_15 = unit_9e9201baafa1.fn_chunk_react_virtual_mjs_t2p_fn_4938____30ed6ecd49(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_virtual_mjs_t2p_fn_5711____facacc8da1 = False
def fn_chunk_react_virtual_mjs_t2p_fn_5711____facacc8da1(state, local_t2p_l1153_6cd3bb7472_0, local_t2p_l1154_e0e91b4285_1, local_t2p_l1155_4e1c5f6b6a_2, local_t2p_l1156_b2736ff5fa_3, local_t2p_l1157_6c11c070c5_4, local_t2p_l1158_8d21511e14_5, _by_value=False):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_fn_5711____facacc8da1"
    if not _by_value:
        local_t2p_l1156_b2736ff5fa_3 = local_t2p_l1156_b2736ff5fa_3._value if not local_t2p_l1156_b2736ff5fa_3._state else local_t2p_l1156_b2736ff5fa_3.get()
        local_t2p_l1157_6c11c070c5_4 = local_t2p_l1157_6c11c070c5_4._value if not local_t2p_l1157_6c11c070c5_4._state else local_t2p_l1157_6c11c070c5_4.get()
        local_t2p_l1158_8d21511e14_5 = local_t2p_l1158_8d21511e14_5._value if not local_t2p_l1158_8d21511e14_5._state else local_t2p_l1158_8d21511e14_5.get()
    global _linked_fn_chunk_react_virtual_mjs_t2p_fn_5711____facacc8da1, unit_232313f05355, unit_51fda80c043a, unit_73e301235121, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_de618a50001c, unit_fa6768f26563
    if not _linked_fn_chunk_react_virtual_mjs_t2p_fn_5711____facacc8da1:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_chunk_react_virtual_mjs_t2p_fn_5711____facacc8da1 = True
    try:
        value_7 = local_t2p_l1157_6c11c070c5_4
        value_8 = unit_73e301235121.fn_t2p_rt_core_ts_jsDestructurable_400083___7dbb4cf19b(state, value_7, True)
        local_t2p_l1159_12f04476ea_8 = value_8
        value_10 = local_t2p_l1159_12f04476ea_8
        value_11 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_10, "adjustments", True)
        local_t2p_l1160_6c8c034605_11 = value_11
        value_13 = local_t2p_l1160_6c8c034605_11
        value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_15 = _storage._equal_e18b50ad06c684(value_13, value_14)
        if value_15:
            value_17 = 0.0
            value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_17,))
            value_16 = value_18
        else:
            value_19 = local_t2p_l1160_6c8c034605_11
            value_16 = value_19
        value_20 = value_16
        local_t2p_l1161_eed74e8b28_20 = value_20
        value_22 = local_t2p_l1159_12f04476ea_8
        value_23 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_22, "behavior", True)
        local_t2p_l1162_e6a8369cc0_23 = value_23
        value_25 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "_a", True, True)
        local_t2p_l1163_0385e4fdb4_25 = value_25
        value_27 = local_t2p_l1163_0385e4fdb4_25
        value_28 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_29 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_27, value_28, True)
        value_30 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "_b", True, True)
        local_t2p_l1164_4b9bf41520_30 = value_30
        value_32 = local_t2p_l1164_4b9bf41520_30
        value_33 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_34 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_32, value_33, True)
        value_35 = local_t2p_l1158_8d21511e14_5
        value_36 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_35, "scrollElement", True)
        local_t2p_l1165_8bd52573a1_36 = value_36
        value_38 = local_t2p_l1163_0385e4fdb4_25
        value_39 = local_t2p_l1165_8bd52573a1_36
        value_40 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_38, value_39, True)
        value_41 = local_t2p_l1165_8bd52573a1_36
        value_42 = value_41
        value_43 = value_42
        value_44 = _Cell(value_43)
        value_45 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
        value_46 = _Cell(value_45)
        value_47 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsLooseEqual_118140____381cfa57de(state, value_44, value_46)
        value_48 = value_47
        value_49 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_48,))
        value_50 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_49, True)
        if value_50:
            value_52 = 0.0
            value_53 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_52,))
            value_54 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_55 = value_54
            value_51 = value_55
        else:
            value_56 = local_t2p_l1163_0385e4fdb4_25
            value_57 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_56, True)
            value_58 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_57, "scrollTo", True)
            value_51 = value_58
        local_t2p_l1166_b1b476dc6f_58 = value_51
        value_60 = local_t2p_l1164_4b9bf41520_30
        value_61 = local_t2p_l1166_b1b476dc6f_58
        value_62 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_60, value_61, True)
        value_63 = local_t2p_l1166_b1b476dc6f_58
        value_64 = value_63
        value_65 = value_64
        value_66 = _Cell(value_65)
        value_67 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
        value_68 = _Cell(value_67)
        value_69 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsLooseEqual_118140____381cfa57de(state, value_66, value_68)
        value_70 = value_69
        value_71 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_70,))
        local_t2p_l1167_fd2efa5cf4_71 = value_71
        value_73 = local_t2p_l1167_fd2efa5cf4_71
        value_74 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_73, True)
        if value_74:
            value_76 = local_t2p_l1167_fd2efa5cf4_71
            value_75 = value_76
        else:
            value_77 = local_t2p_l1164_4b9bf41520_30
            value_78 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_77, True)
            local_t2p_l1168_3f78e27409_78 = value_78
            value_80 = local_t2p_l1168_3f78e27409_78
            value_81 = "call"
            value_82 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_81,))
            value_83 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_80, value_82, True)
            local_t2p_l1169_09211bbcc4_83 = value_83
            value_85 = local_t2p_l1168_3f78e27409_78
            value_86 = local_t2p_l1169_09211bbcc4_83
            value_87 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_85, value_86, True)
            local_t2p_l1170_35fe6f9258_87 = value_87
            value_89 = local_t2p_l1170_35fe6f9258_87
            value_90 = local_t2p_l1168_3f78e27409_78
            value_91 = local_t2p_l1169_09211bbcc4_83
            value_92 = local_t2p_l1163_0385e4fdb4_25
            value_93 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_92, True)
            value_94 = _Cell(value_93)
            value_95 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
            local_t2p_l1171_ea6239606a_95 = value_95
            value_97 = local_t2p_l1171_ea6239606a_95
            value_98 = local_t2p_l1158_8d21511e14_5
            value_99 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_98, "options", True)
            value_100 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_99, "horizontal", True)
            value_101 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_100, True)
            if value_101:
                value_103 = "left"
                value_104 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_103,))
                value_102 = value_104
            else:
                value_105 = "top"
                value_106 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_105,))
                value_102 = value_106
            value_107 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsToOwnKey_126605____a31bdbe7e5(state, value_102, True)
            value_108 = local_t2p_l1156_b2736ff5fa_3
            value_109 = local_t2p_l1161_eed74e8b28_20
            value_110 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_108, value_109, True)
            value_111 = unit_de618a50001c.fn_t2p_rt_core_ts_jsDefineKeyValue_127885___141f6158e2(state, value_97, value_107, value_110, True)
            value_112 = local_t2p_l1171_ea6239606a_95
            value_113 = local_t2p_l1162_e6a8369cc0_23
            value_114 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_112, "behavior", value_113, True)
            value_115 = local_t2p_l1171_ea6239606a_95
            value_116 = value_115
            value_117 = _Cell(value_116)
            value_118 = _Vector([value_94, value_117], 2)
            local_t2p_l1172_1d2f792765_118 = _Cell(value_118)
            value_120 = local_t2p_l1172_1d2f792765_118
            value_121 = value_120
            value_122 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_89, value_90, value_91, value_121, True)
            value_123 = value_122
            value_75 = value_123
        value_124 = value_75
        value_125 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_125
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_virtual_mjs_t2p_call_7557____e2ad9b39bd = False
def fn_chunk_react_virtual_mjs_t2p_call_7557____e2ad9b39bd(state, local_t2p_l1536_d8bb7059b9_0, local_t2p_l1537_806582c30e_1, local_t2p_l1538_ad9b9c5e2f_2, local_t2p_l1539_13f4ece946_3, local_t2p_l1540_6320537a83_4, local_t2p_l1541_ba1e5be0e1_5, local_t2p_l1542_f50184dca6_6, _by_value=False):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_call_7557____e2ad9b39bd"
    if not _by_value:
        local_t2p_l1536_d8bb7059b9_0 = local_t2p_l1536_d8bb7059b9_0._value if not local_t2p_l1536_d8bb7059b9_0._state else local_t2p_l1536_d8bb7059b9_0.get()
        local_t2p_l1537_806582c30e_1 = local_t2p_l1537_806582c30e_1._value if not local_t2p_l1537_806582c30e_1._state else local_t2p_l1537_806582c30e_1.get()
        local_t2p_l1538_ad9b9c5e2f_2 = local_t2p_l1538_ad9b9c5e2f_2._value if not local_t2p_l1538_ad9b9c5e2f_2._state else local_t2p_l1538_ad9b9c5e2f_2.get()
        local_t2p_l1539_13f4ece946_3 = local_t2p_l1539_13f4ece946_3._value if not local_t2p_l1539_13f4ece946_3._state else local_t2p_l1539_13f4ece946_3.get()
        local_t2p_l1540_6320537a83_4 = local_t2p_l1540_6320537a83_4._value if not local_t2p_l1540_6320537a83_4._state else local_t2p_l1540_6320537a83_4.get()
        local_t2p_l1542_f50184dca6_6 = local_t2p_l1542_f50184dca6_6._value if not local_t2p_l1542_f50184dca6_6._state else local_t2p_l1542_f50184dca6_6.get()
    global _linked_fn_chunk_react_virtual_mjs_t2p_call_7557____e2ad9b39bd, unit_4e31027b0653
    if not _linked_fn_chunk_react_virtual_mjs_t2p_call_7557____e2ad9b39bd:
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_d as unit_4e31027b0653
        _linked_fn_chunk_react_virtual_mjs_t2p_call_7557____e2ad9b39bd = True
    try:
        value_8 = local_t2p_l1536_d8bb7059b9_0
        value_9 = _Cell(value_8)
        value_10 = local_t2p_l1537_806582c30e_1
        value_11 = local_t2p_l1538_ad9b9c5e2f_2
        value_12 = local_t2p_l1542_f50184dca6_6
        value_13 = _Cell(value_12)
        value_14 = local_t2p_l1539_13f4ece946_3
        value_15 = _Cell(value_14)
        value_16 = local_t2p_l1540_6320537a83_4
        value_17 = _Cell(value_16)
        value_18 = unit_4e31027b0653.fn_chunk_react_virtual_mjs_t2p_fn_7557____60106475fe(state, value_9, value_10, value_11, value_13, value_15, value_17, True)
        return value_18
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_virtual_mjs_t2p_fn_11800____bc6922b0f7 = False
def fn_chunk_react_virtual_mjs_t2p_fn_11800____bc6922b0f7(state, local_t2p_l1932_807f741944_0, local_t2p_l1933_0e7d03d5a6_1, local_t2p_l1934_a5aa7af499_2, local_t2p_l1935_873eb7d470_3, local_t2p_l1936_768769824c_4, local_t2p_l1937_6f7a999de9_5, _by_value=False):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_fn_11800____bc6922b0f7"
    if not _by_value:
        local_t2p_l1933_0e7d03d5a6_1 = local_t2p_l1933_0e7d03d5a6_1._value if not local_t2p_l1933_0e7d03d5a6_1._state else local_t2p_l1933_0e7d03d5a6_1.get()
        local_t2p_l1937_6f7a999de9_5 = local_t2p_l1937_6f7a999de9_5._value if not local_t2p_l1937_6f7a999de9_5._state else local_t2p_l1937_6f7a999de9_5.get()
    global _linked_fn_chunk_react_virtual_mjs_t2p_fn_11800____bc6922b0f7, unit_4d89f1d7a209, unit_51fda80c043a, unit_7b3fe7ddb961, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_chunk_react_virtual_mjs_t2p_fn_11800____bc6922b0f7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_chunk_react_virtual_mjs_t2p_fn_11800____bc6922b0f7 = True
    try:
        value_7 = local_t2p_l1933_0e7d03d5a6_1
        local_t2p_l1938_52ba017917_7 = value_7
        value_9 = "scrollRect"
        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_9,))
        local_t2p_l1939_9246affe1b_10 = value_10
        value_12 = local_t2p_l1937_6f7a999de9_5
        local_t2p_l1940_2435d75da1_12 = value_12
        value_14 = local_t2p_l1938_52ba017917_7
        value_15 = local_t2p_l1939_9246affe1b_10
        value_16 = local_t2p_l1940_2435d75da1_12
        value_17 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_14, value_15, value_16, True, True)
        value_18 = local_t2p_l1940_2435d75da1_12
        value_19 = value_18
        value_20 = value_19
        value_21 = local_t2p_l1933_0e7d03d5a6_1
        local_t2p_l1941_e81d1b1fb1_21 = value_21
        value_23 = local_t2p_l1941_e81d1b1fb1_21
        value_24 = "maybeNotify"
        value_25 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_24,))
        value_26 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_23, value_25, True)
        local_t2p_l1942_30afcc0432_26 = value_26
        value_28 = local_t2p_l1941_e81d1b1fb1_21
        value_29 = local_t2p_l1942_30afcc0432_26
        value_30 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_28, value_29, True)
        local_t2p_l1943_6e28042bce_30 = value_30
        value_32 = local_t2p_l1943_6e28042bce_30
        value_33 = local_t2p_l1941_e81d1b1fb1_21
        value_34 = local_t2p_l1942_30afcc0432_26
        value_35 = _Vector([], 0)
        local_t2p_l1944_e286f8afbd_35 = _Cell(value_35)
        value_37 = local_t2p_l1944_e286f8afbd_35
        value_38 = value_37
        value_39 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_32, value_33, value_34, value_38, True)
        value_40 = value_39
        value_41 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_41
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_virtual_mjs_t2p_fn_14636____547b4d2b3d = False
def fn_chunk_react_virtual_mjs_t2p_fn_14636____547b4d2b3d(state, local_t2p_l2282_669bd9c4bd_0, local_t2p_l2283_2dbf54724d_1, local_t2p_l2284_7efd6eda57_2, local_t2p_l2285_cb2d10ff71_3, local_t2p_l2286_8007a5bccd_4, _by_value=False):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_fn_14636____547b4d2b3d"
    if not _by_value:
        local_t2p_l2283_2dbf54724d_1 = local_t2p_l2283_2dbf54724d_1._value if not local_t2p_l2283_2dbf54724d_1._state else local_t2p_l2283_2dbf54724d_1.get()
    global _linked_fn_chunk_react_virtual_mjs_t2p_fn_14636____547b4d2b3d, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_a3f5c78ce292, unit_d79bc5f7d0bd
    if not _linked_fn_chunk_react_virtual_mjs_t2p_fn_14636____547b4d2b3d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_chunk_react_virtual_mjs_t2p_fn_14636____547b4d2b3d = True
    try:
        value_6 = local_t2p_l2283_2dbf54724d_1
        value_7 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_6, "options", True)
        value_8 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_7, "enabled", True)
        value_9 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_8, True)
        value_10 = not (value_9)
        value_11 = value_10
        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_11,))
        value_13 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_12, True)
        if value_13:
            value_14 = local_t2p_l2283_2dbf54724d_1
            local_t2p_l2287_275f1999bb_14 = value_14
            value_16 = "scrollRect"
            value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_16,))
            local_t2p_l2288_a507475d5f_17 = value_17
            value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
            local_t2p_l2289_1cf227b0d9_19 = value_19
            value_21 = local_t2p_l2287_275f1999bb_14
            value_22 = local_t2p_l2288_a507475d5f_17
            value_23 = local_t2p_l2289_1cf227b0d9_19
            value_24 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_21, value_22, value_23, True, True)
            value_25 = local_t2p_l2289_1cf227b0d9_19
            value_26 = value_25
            value_27 = value_26
            value_28 = 0.0
            value_29 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_28,))
            return value_29
        else:
            pass
        value_30 = local_t2p_l2283_2dbf54724d_1
        local_t2p_l2290_6d1b98ad54_30 = value_30
        value_32 = "scrollRect"
        value_33 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_32,))
        local_t2p_l2291_f043f8c07b_33 = value_33
        value_35 = local_t2p_l2283_2dbf54724d_1
        value_36 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_35, "scrollRect", True)
        local_t2p_l2292_b2ab7afeb7_36 = value_36
        value_38 = local_t2p_l2292_b2ab7afeb7_36
        value_39 = value_38.tag
        value_40 = value_39 == 0
        value_41 = value_40
        if not value_40:
            value_42 = local_t2p_l2292_b2ab7afeb7_36
            value_43 = value_42.tag
            value_44 = value_43 == 1
            value_41 = value_44
        if value_41:
            value_46 = local_t2p_l2283_2dbf54724d_1
            value_47 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_46, "options", True)
            value_48 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_47, "initialRect", True)
            value_45 = value_48
        else:
            value_49 = local_t2p_l2292_b2ab7afeb7_36
            value_45 = value_49
        value_50 = value_45
        local_t2p_l2293_7ff8aea2ec_50 = value_50
        value_52 = local_t2p_l2290_6d1b98ad54_30
        value_53 = local_t2p_l2291_f043f8c07b_33
        value_54 = local_t2p_l2293_7ff8aea2ec_50
        value_55 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_52, value_53, value_54, True, True)
        value_56 = local_t2p_l2293_7ff8aea2ec_50
        value_57 = value_56
        value_58 = value_57
        value_59 = local_t2p_l2283_2dbf54724d_1
        value_60 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_59, "scrollRect", True)
        value_61 = local_t2p_l2283_2dbf54724d_1
        value_62 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_61, "options", True)
        value_63 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_62, "horizontal", True)
        value_64 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_63, True)
        if value_64:
            value_66 = "width"
            value_67 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_66,))
            value_65 = value_67
        else:
            value_68 = "height"
            value_69 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_68,))
            value_65 = value_69
        value_70 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_60, value_65, True)
        return value_70
        value_71 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_71
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_virtual_mjs_t2p_call_15689___2002ffdfef = False
def fn_chunk_react_virtual_mjs_t2p_call_15689___2002ffdfef(state, local_t2p_l2387_6edb331aa4_0, local_t2p_l2388_ad22449c8c_1, local_t2p_l2389_f3d10a2b0c_2, local_t2p_l2390_aae3da418d_3, local_t2p_l2391_aae9182ef0_4, local_t2p_l2392_573713d5e5_5, _by_value=False):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_call_15689___2002ffdfef"
    if not _by_value:
        local_t2p_l2387_6edb331aa4_0 = local_t2p_l2387_6edb331aa4_0._value if not local_t2p_l2387_6edb331aa4_0._state else local_t2p_l2387_6edb331aa4_0.get()
        local_t2p_l2388_ad22449c8c_1 = local_t2p_l2388_ad22449c8c_1._value if not local_t2p_l2388_ad22449c8c_1._state else local_t2p_l2388_ad22449c8c_1.get()
        local_t2p_l2389_f3d10a2b0c_2 = local_t2p_l2389_f3d10a2b0c_2._value if not local_t2p_l2389_f3d10a2b0c_2._state else local_t2p_l2389_f3d10a2b0c_2.get()
        local_t2p_l2390_aae3da418d_3 = local_t2p_l2390_aae3da418d_3._value if not local_t2p_l2390_aae3da418d_3._state else local_t2p_l2390_aae3da418d_3.get()
        local_t2p_l2392_573713d5e5_5 = local_t2p_l2392_573713d5e5_5._value if not local_t2p_l2392_573713d5e5_5._state else local_t2p_l2392_573713d5e5_5.get()
    global _linked_fn_chunk_react_virtual_mjs_t2p_call_15689___2002ffdfef, unit_b7330de0a65b
    if not _linked_fn_chunk_react_virtual_mjs_t2p_call_15689___2002ffdfef:
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_c as unit_b7330de0a65b
        _linked_fn_chunk_react_virtual_mjs_t2p_call_15689___2002ffdfef = True
    try:
        value_7 = local_t2p_l2387_6edb331aa4_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l2388_ad22449c8c_1
        value_10 = local_t2p_l2392_573713d5e5_5
        value_11 = _Cell(value_10)
        value_12 = local_t2p_l2389_f3d10a2b0c_2
        value_13 = _Cell(value_12)
        value_14 = local_t2p_l2390_aae3da418d_3
        value_15 = _Cell(value_14)
        value_16 = unit_b7330de0a65b.fn_chunk_react_virtual_mjs_t2p_fn_15689____b81fe5df4b(state, value_8, value_9, value_11, value_13, value_15, True)
        return value_16
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_virtual_mjs_t2p_fn_16467____2fe6bb2c43 = False
def fn_chunk_react_virtual_mjs_t2p_fn_16467____2fe6bb2c43(state, local_t2p_l2393_83f2ec8e2a_0, local_t2p_l2394_09b31e8bbe_1, local_t2p_l2395_24c24955ca_2, local_t2p_l2396_f7888f7815_3, local_t2p_l2397_41e4c50039_4, local_t2p_l2398_8fbc045fe4_5, _by_value=False):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_fn_16467____2fe6bb2c43"
    if not _by_value:
        local_t2p_l2394_09b31e8bbe_1 = local_t2p_l2394_09b31e8bbe_1._value if not local_t2p_l2394_09b31e8bbe_1._state else local_t2p_l2394_09b31e8bbe_1.get()
        local_t2p_l2398_8fbc045fe4_5 = local_t2p_l2398_8fbc045fe4_5._value if not local_t2p_l2398_8fbc045fe4_5._state else local_t2p_l2398_8fbc045fe4_5.get()
    global _linked_fn_chunk_react_virtual_mjs_t2p_fn_16467____2fe6bb2c43, unit_51fda80c043a, unit_7b3fe7ddb961, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_chunk_react_virtual_mjs_t2p_fn_16467____2fe6bb2c43:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_chunk_react_virtual_mjs_t2p_fn_16467____2fe6bb2c43 = True
    try:
        value_7 = local_t2p_l2394_09b31e8bbe_1
        value_8 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_7, "itemSizeCache", True)
        local_t2p_l2399_59d403042f_8 = value_8
        value_10 = local_t2p_l2399_59d403042f_8
        value_11 = "set"
        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_11,))
        value_13 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_10, value_12, True)
        local_t2p_l2400_f66aabf3ee_13 = value_13
        value_15 = local_t2p_l2399_59d403042f_8
        value_16 = local_t2p_l2400_f66aabf3ee_13
        value_17 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_15, value_16, True)
        local_t2p_l2401_867febf691_17 = value_17
        value_19 = local_t2p_l2401_867febf691_17
        value_20 = local_t2p_l2399_59d403042f_8
        value_21 = local_t2p_l2400_f66aabf3ee_13
        value_22 = local_t2p_l2398_8fbc045fe4_5
        value_23 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_22, "key", True)
        value_24 = _Cell(value_23)
        value_25 = local_t2p_l2398_8fbc045fe4_5
        value_26 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_25, "size", True)
        value_27 = _Cell(value_26)
        value_28 = _Vector([value_24, value_27], 2)
        local_t2p_l2402_533fd0da7e_28 = _Cell(value_28)
        value_30 = local_t2p_l2402_533fd0da7e_28
        value_31 = value_30
        value_32 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_19, value_20, value_21, value_31, True)
        value_33 = value_32
        value_34 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_34
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_virtual_mjs_t2p_fn_20756____cf3ee3807a = False
def fn_chunk_react_virtual_mjs_t2p_fn_20756____cf3ee3807a(state, local_t2p_l2860_cccc1bde53_0, local_t2p_l2861_b70f6fbd49_1, local_t2p_l2862_12b3516db0_2, local_t2p_l2863_f6417a77c1_3, local_t2p_l2864_eb82e885b4_4, local_t2p_l2865_2f44a2d4a9_5, _by_value=False):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_fn_20756____cf3ee3807a"
    if not _by_value:
        local_t2p_l2860_cccc1bde53_0 = local_t2p_l2860_cccc1bde53_0._value if not local_t2p_l2860_cccc1bde53_0._state else local_t2p_l2860_cccc1bde53_0.get()
        local_t2p_l2861_b70f6fbd49_1 = local_t2p_l2861_b70f6fbd49_1._value if not local_t2p_l2861_b70f6fbd49_1._state else local_t2p_l2861_b70f6fbd49_1.get()
        local_t2p_l2865_2f44a2d4a9_5 = local_t2p_l2865_2f44a2d4a9_5._value if not local_t2p_l2865_2f44a2d4a9_5._state else local_t2p_l2865_2f44a2d4a9_5.get()
    global _linked_fn_chunk_react_virtual_mjs_t2p_fn_20756____cf3ee3807a, unit_4e31027b0653, unit_51fda80c043a, unit_7b3fe7ddb961, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn_chunk_react_virtual_mjs_t2p_fn_20756____cf3ee3807a:
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_d as unit_4e31027b0653
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_chunk_react_virtual_mjs_t2p_fn_20756____cf3ee3807a = True
    try:
        value_7 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "index", False, True)
        local_t2p_l2866_fc3f3a72d8_7 = value_7
        value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "key", False, True)
        local_t2p_l2867_8f9bdcf0d5_9 = value_9
        value_11 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "prevNode", False, True)
        local_t2p_l2868_b317765c19_11 = value_11
        value_13 = local_t2p_l2865_2f44a2d4a9_5
        value_14 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_13, True)
        value_15 = not (value_14)
        value_16 = value_15
        value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_16,))
        value_18 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_17, True)
        if value_18:
            value_19 = local_t2p_l2861_b70f6fbd49_1
            value_20 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_19, "elementsCache", True)
            local_t2p_l2869_ddd0305f97_20 = value_20
            value_22 = local_t2p_l2869_ddd0305f97_20
            value_23 = "forEach"
            value_24 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_23,))
            value_25 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_22, value_24, True)
            local_t2p_l2870_2aee5315ee_25 = value_25
            value_27 = local_t2p_l2869_ddd0305f97_20
            value_28 = local_t2p_l2870_2aee5315ee_25
            value_29 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_27, value_28, True)
            local_t2p_l2871_691a6d4acb_29 = value_29
            value_31 = local_t2p_l2871_691a6d4acb_29
            value_32 = local_t2p_l2869_ddd0305f97_20
            value_33 = local_t2p_l2870_2aee5315ee_25
            value_34 = local_t2p_l2860_cccc1bde53_0
            value_35 = _Cell(value_34)
            value_36 = local_t2p_l2861_b70f6fbd49_1
            value_37 = _Cell(value_36)
            def value_38(capture0, capture1):
                def invoke(argument2, argument3, argument4, argument5):
                    return unit_4e31027b0653.fn_chunk_react_virtual_mjs_t2p_call_20800___85542bb078(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                def clone():
                    value_39 = capture0._value if not capture0._state else capture0.get()
                    value_40 = _Cell(value_39)
                    value_41 = capture1._value if not capture1._state else capture1.get()
                    value_42 = _storage._copy_e18b50ad06c684(value_41, True)
                    value_43 = _Cell(value_42)
                    return value_38(value_40, value_43)
                return _Function(unit_4e31027b0653.fn_chunk_react_virtual_mjs_t2p_call_20800___85542bb078, invoke, clone, state._function_code(unit_4e31027b0653.fn_chunk_react_virtual_mjs_t2p_call_20800___85542bb078), (state, capture0, capture1,))
            value_44 = value_38(value_35, value_37)
            value_45 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 2.0, "(cached,key2)=>{if(!cached.isConnected){this.observer.unobserve(cached);this.elementsCache.delete(key2)}}", False, True, value_44, True)
            value_46 = _Cell(value_45)
            value_47 = _Vector([value_46], 1)
            local_t2p_l2872_70ca752c9f_47 = _Cell(value_47)
            value_49 = local_t2p_l2872_70ca752c9f_47
            value_50 = value_49
            value_51 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_31, value_32, value_33, value_50, True)
            value_52 = value_51
            value_53 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            return value_53
        else:
            pass
        value_54 = local_t2p_l2866_fc3f3a72d8_7
        value_55 = local_t2p_l2861_b70f6fbd49_1
        local_t2p_l2873_c16f6eaadb_55 = value_55
        value_57 = local_t2p_l2873_c16f6eaadb_55
        value_58 = "indexFromElement"
        value_59 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_58,))
        value_60 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_57, value_59, True)
        local_t2p_l2874_8fdb0a19c9_60 = value_60
        value_62 = local_t2p_l2873_c16f6eaadb_55
        value_63 = local_t2p_l2874_8fdb0a19c9_60
        value_64 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_62, value_63, True)
        local_t2p_l2875_fa6bfcd261_64 = value_64
        value_66 = local_t2p_l2875_fa6bfcd261_64
        value_67 = local_t2p_l2873_c16f6eaadb_55
        value_68 = local_t2p_l2874_8fdb0a19c9_60
        value_69 = local_t2p_l2865_2f44a2d4a9_5
        value_70 = _Cell(value_69)
        value_71 = _Vector([value_70], 1)
        local_t2p_l2876_52add3e195_71 = _Cell(value_71)
        value_73 = local_t2p_l2876_52add3e195_71
        value_74 = value_73
        value_75 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_66, value_67, value_68, value_74, True)
        value_76 = value_75
        value_77 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_54, value_76, True)
        value_78 = local_t2p_l2861_b70f6fbd49_1
        local_t2p_l2877_b1b7ff14a7_78 = value_78
        value_80 = local_t2p_l2877_b1b7ff14a7_78
        value_81 = "isIndexInRange"
        value_82 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_81,))
        value_83 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_80, value_82, True)
        local_t2p_l2878_02cfe5e390_83 = value_83
        value_85 = local_t2p_l2877_b1b7ff14a7_78
        value_86 = local_t2p_l2878_02cfe5e390_83
        value_87 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_85, value_86, True)
        local_t2p_l2879_a3a324f11c_87 = value_87
        value_89 = local_t2p_l2879_a3a324f11c_87
        value_90 = local_t2p_l2877_b1b7ff14a7_78
        value_91 = local_t2p_l2878_02cfe5e390_83
        value_92 = local_t2p_l2866_fc3f3a72d8_7
        value_93 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_92, True)
        value_94 = _Cell(value_93)
        value_95 = _Vector([value_94], 1)
        local_t2p_l2880_e3fd7a56c0_95 = _Cell(value_95)
        value_97 = local_t2p_l2880_e3fd7a56c0_95
        value_98 = value_97
        value_99 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_89, value_90, value_91, value_98, True)
        value_100 = value_99
        value_101 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_100, True)
        value_102 = not (value_101)
        value_103 = value_102
        value_104 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_103,))
        value_105 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_104, True)
        if value_105:
            value_106 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            return value_106
        else:
            pass
        value_107 = local_t2p_l2867_8f9bdcf0d5_9
        value_108 = local_t2p_l2861_b70f6fbd49_1
        value_109 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_108, "options", True)
        local_t2p_l2881_34a726802b_109 = value_109
        value_111 = local_t2p_l2881_34a726802b_109
        value_112 = "getItemKey"
        value_113 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_112,))
        value_114 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_111, value_113, True)
        local_t2p_l2882_d7691964a6_114 = value_114
        value_116 = local_t2p_l2881_34a726802b_109
        value_117 = local_t2p_l2882_d7691964a6_114
        value_118 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_116, value_117, True)
        local_t2p_l2883_26a18b66a6_118 = value_118
        value_120 = local_t2p_l2883_26a18b66a6_118
        value_121 = local_t2p_l2881_34a726802b_109
        value_122 = local_t2p_l2882_d7691964a6_114
        value_123 = local_t2p_l2866_fc3f3a72d8_7
        value_124 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_123, True)
        value_125 = _Cell(value_124)
        value_126 = _Vector([value_125], 1)
        local_t2p_l2884_5eae0c7da6_126 = _Cell(value_126)
        value_128 = local_t2p_l2884_5eae0c7da6_126
        value_129 = value_128
        value_130 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_120, value_121, value_122, value_129, True)
        value_131 = value_130
        value_132 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_107, value_131, True)
        value_133 = local_t2p_l2868_b317765c19_11
        value_134 = local_t2p_l2861_b70f6fbd49_1
        value_135 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_134, "elementsCache", True)
        local_t2p_l2885_8148a133b5_135 = value_135
        value_137 = local_t2p_l2885_8148a133b5_135
        value_138 = "get"
        value_139 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_138,))
        value_140 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_137, value_139, True)
        local_t2p_l2886_4d7394d300_140 = value_140
        value_142 = local_t2p_l2885_8148a133b5_135
        value_143 = local_t2p_l2886_4d7394d300_140
        value_144 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_142, value_143, True)
        local_t2p_l2887_2942209dab_144 = value_144
        value_146 = local_t2p_l2887_2942209dab_144
        value_147 = local_t2p_l2885_8148a133b5_135
        value_148 = local_t2p_l2886_4d7394d300_140
        value_149 = local_t2p_l2867_8f9bdcf0d5_9
        value_150 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_149, True)
        value_151 = _Cell(value_150)
        value_152 = _Vector([value_151], 1)
        local_t2p_l2888_dbea72fed7_152 = _Cell(value_152)
        value_154 = local_t2p_l2888_dbea72fed7_152
        value_155 = value_154
        value_156 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_146, value_147, value_148, value_155, True)
        value_157 = value_156
        value_158 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_133, value_157, True)
        value_159 = local_t2p_l2868_b317765c19_11
        value_160 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_159, True)
        value_161 = local_t2p_l2865_2f44a2d4a9_5
        value_162 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_160, value_161, True)
        value_163 = not (value_162)
        value_164 = value_163
        value_165 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_164,))
        value_166 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_165, True)
        if value_166:
            value_167 = local_t2p_l2868_b317765c19_11
            value_168 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_167, True)
            value_169 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_168, True)
            if value_169:
                value_170 = local_t2p_l2861_b70f6fbd49_1
                value_171 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_170, "observer", True)
                local_t2p_l2889_9fbe72d862_171 = value_171
                value_173 = local_t2p_l2889_9fbe72d862_171
                value_174 = "unobserve"
                value_175 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_174,))
                value_176 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_173, value_175, True)
                local_t2p_l2890_a92042bd63_176 = value_176
                value_178 = local_t2p_l2889_9fbe72d862_171
                value_179 = local_t2p_l2890_a92042bd63_176
                value_180 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_178, value_179, True)
                local_t2p_l2891_dcab88f2e5_180 = value_180
                value_182 = local_t2p_l2891_dcab88f2e5_180
                value_183 = local_t2p_l2889_9fbe72d862_171
                value_184 = local_t2p_l2890_a92042bd63_176
                value_185 = local_t2p_l2868_b317765c19_11
                value_186 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_185, True)
                value_187 = _Cell(value_186)
                value_188 = _Vector([value_187], 1)
                local_t2p_l2892_29ce2b5977_188 = _Cell(value_188)
                value_190 = local_t2p_l2892_29ce2b5977_188
                value_191 = value_190
                value_192 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_182, value_183, value_184, value_191, True)
                value_193 = value_192
            else:
                pass
            value_194 = local_t2p_l2861_b70f6fbd49_1
            value_195 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_194, "observer", True)
            local_t2p_l2893_68e7608564_195 = value_195
            value_197 = local_t2p_l2893_68e7608564_195
            value_198 = "observe"
            value_199 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_198,))
            value_200 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_197, value_199, True)
            local_t2p_l2894_69d91519a4_200 = value_200
            value_202 = local_t2p_l2893_68e7608564_195
            value_203 = local_t2p_l2894_69d91519a4_200
            value_204 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_202, value_203, True)
            local_t2p_l2895_343d458a8a_204 = value_204
            value_206 = local_t2p_l2895_343d458a8a_204
            value_207 = local_t2p_l2893_68e7608564_195
            value_208 = local_t2p_l2894_69d91519a4_200
            value_209 = local_t2p_l2865_2f44a2d4a9_5
            value_210 = _Cell(value_209)
            value_211 = _Vector([value_210], 1)
            local_t2p_l2896_f91db88369_211 = _Cell(value_211)
            value_213 = local_t2p_l2896_f91db88369_211
            value_214 = value_213
            value_215 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_206, value_207, value_208, value_214, True)
            value_216 = value_215
            value_217 = local_t2p_l2861_b70f6fbd49_1
            value_218 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_217, "elementsCache", True)
            local_t2p_l2897_7dd120dcba_218 = value_218
            value_220 = local_t2p_l2897_7dd120dcba_218
            value_221 = "set"
            value_222 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_221,))
            value_223 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_220, value_222, True)
            local_t2p_l2898_8ce9f2b924_223 = value_223
            value_225 = local_t2p_l2897_7dd120dcba_218
            value_226 = local_t2p_l2898_8ce9f2b924_223
            value_227 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_225, value_226, True)
            local_t2p_l2899_da4f491e27_227 = value_227
            value_229 = local_t2p_l2899_da4f491e27_227
            value_230 = local_t2p_l2897_7dd120dcba_218
            value_231 = local_t2p_l2898_8ce9f2b924_223
            value_232 = local_t2p_l2867_8f9bdcf0d5_9
            value_233 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_232, True)
            value_234 = _Cell(value_233)
            value_235 = local_t2p_l2865_2f44a2d4a9_5
            value_236 = _Cell(value_235)
            value_237 = _Vector([value_234, value_236], 2)
            local_t2p_l2900_6ede755032_237 = _Cell(value_237)
            value_239 = local_t2p_l2900_6ede755032_237
            value_240 = value_239
            value_241 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_229, value_230, value_231, value_240, True)
            value_242 = value_241
        else:
            pass
        value_243 = local_t2p_l2861_b70f6fbd49_1
        value_244 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_243, "isScrolling", True)
        value_245 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_244, True)
        value_246 = not (value_245)
        value_247 = value_246
        value_248 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_247,))
        local_t2p_l2901_d47f5c823d_248 = value_248
        value_250 = local_t2p_l2901_d47f5c823d_248
        value_251 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_250, True)
        if value_251:
            value_253 = local_t2p_l2901_d47f5c823d_248
            value_252 = value_253
        else:
            value_254 = local_t2p_l2861_b70f6fbd49_1
            value_255 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_254, "scrollState", True)
            value_252 = value_255
        value_256 = value_252
        local_t2p_l2902_bd0ea40e7b_256 = value_256
        value_258 = local_t2p_l2902_bd0ea40e7b_256
        value_259 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_258, True)
        if value_259:
            value_261 = local_t2p_l2861_b70f6fbd49_1
            local_t2p_l2903_7675bd90fe_261 = value_261
            value_263 = local_t2p_l2903_7675bd90fe_261
            value_264 = "shouldMeasureDuringScroll"
            value_265 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_264,))
            value_266 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_263, value_265, True)
            local_t2p_l2904_3277d39b56_266 = value_266
            value_268 = local_t2p_l2903_7675bd90fe_261
            value_269 = local_t2p_l2904_3277d39b56_266
            value_270 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_268, value_269, True)
            local_t2p_l2905_f27de97a05_270 = value_270
            value_272 = local_t2p_l2905_f27de97a05_270
            value_273 = local_t2p_l2903_7675bd90fe_261
            value_274 = local_t2p_l2904_3277d39b56_266
            value_275 = local_t2p_l2866_fc3f3a72d8_7
            value_276 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_275, True)
            value_277 = _Cell(value_276)
            value_278 = _Vector([value_277], 1)
            local_t2p_l2906_b77548101b_278 = _Cell(value_278)
            value_280 = local_t2p_l2906_b77548101b_278
            value_281 = value_280
            value_282 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_272, value_273, value_274, value_281, True)
            value_283 = value_282
            value_260 = value_283
        else:
            value_284 = local_t2p_l2902_bd0ea40e7b_256
            value_260 = value_284
        value_285 = value_260
        value_286 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_285, True)
        if value_286:
            value_287 = local_t2p_l2861_b70f6fbd49_1
            local_t2p_l2907_8fb35d0450_287 = value_287
            value_289 = local_t2p_l2907_8fb35d0450_287
            value_290 = "resizeItem"
            value_291 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_290,))
            value_292 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_289, value_291, True)
            local_t2p_l2908_4886336e0d_292 = value_292
            value_294 = local_t2p_l2907_8fb35d0450_287
            value_295 = local_t2p_l2908_4886336e0d_292
            value_296 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_294, value_295, True)
            local_t2p_l2909_b7755bb608_296 = value_296
            value_298 = local_t2p_l2909_b7755bb608_296
            value_299 = local_t2p_l2907_8fb35d0450_287
            value_300 = local_t2p_l2908_4886336e0d_292
            value_301 = local_t2p_l2866_fc3f3a72d8_7
            value_302 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_301, True)
            value_303 = _Cell(value_302)
            value_304 = local_t2p_l2861_b70f6fbd49_1
            value_305 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_304, "options", True)
            local_t2p_l2910_a4bd44e68c_305 = value_305
            value_307 = local_t2p_l2910_a4bd44e68c_305
            value_308 = "measureElement"
            value_309 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_308,))
            value_310 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_307, value_309, True)
            local_t2p_l2911_f55669b6bb_310 = value_310
            value_312 = local_t2p_l2910_a4bd44e68c_305
            value_313 = local_t2p_l2911_f55669b6bb_310
            value_314 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_312, value_313, True)
            local_t2p_l2912_b36d9dfdb2_314 = value_314
            value_316 = local_t2p_l2912_b36d9dfdb2_314
            value_317 = local_t2p_l2910_a4bd44e68c_305
            value_318 = local_t2p_l2911_f55669b6bb_310
            value_319 = local_t2p_l2865_2f44a2d4a9_5
            value_320 = _Cell(value_319)
            value_321 = 0.0
            value_322 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_321,))
            value_323 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_324 = value_323
            value_325 = _Cell(value_324)
            value_326 = local_t2p_l2861_b70f6fbd49_1
            value_327 = _Cell(value_326)
            value_328 = _Vector([value_320, value_325, value_327], 3)
            local_t2p_l2913_c9cf728e16_328 = _Cell(value_328)
            value_330 = local_t2p_l2913_c9cf728e16_328
            value_331 = value_330
            value_332 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_316, value_317, value_318, value_331, True)
            value_333 = value_332
            value_334 = _Cell(value_333)
            value_335 = _Vector([value_303, value_334], 2)
            local_t2p_l2914_77a2e458a7_335 = _Cell(value_335)
            value_337 = local_t2p_l2914_77a2e458a7_335
            value_338 = value_337
            value_339 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_298, value_299, value_300, value_338, True)
            value_340 = value_339
        else:
            pass
        value_341 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_341
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_virtual_mjs_t2p_call_25500___05e958af2f = False
def fn_chunk_react_virtual_mjs_t2p_call_25500___05e958af2f(state, local_t2p_l3346_feac028b09_0, local_t2p_l3347_982862c29c_1, local_t2p_l3348_9c6f42f660_2, local_t2p_l3349_21a39c7a33_3, local_t2p_l3350_cb4a3d49c2_4, local_t2p_l3351_37a63b0dd7_5, _by_value=False):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_call_25500___05e958af2f"
    if not _by_value:
        local_t2p_l3346_feac028b09_0 = local_t2p_l3346_feac028b09_0._value if not local_t2p_l3346_feac028b09_0._state else local_t2p_l3346_feac028b09_0.get()
        local_t2p_l3347_982862c29c_1 = local_t2p_l3347_982862c29c_1._value if not local_t2p_l3347_982862c29c_1._state else local_t2p_l3347_982862c29c_1.get()
        local_t2p_l3348_9c6f42f660_2 = local_t2p_l3348_9c6f42f660_2._value if not local_t2p_l3348_9c6f42f660_2._state else local_t2p_l3348_9c6f42f660_2.get()
        local_t2p_l3349_21a39c7a33_3 = local_t2p_l3349_21a39c7a33_3._value if not local_t2p_l3349_21a39c7a33_3._state else local_t2p_l3349_21a39c7a33_3.get()
        local_t2p_l3351_37a63b0dd7_5 = local_t2p_l3351_37a63b0dd7_5._value if not local_t2p_l3351_37a63b0dd7_5._state else local_t2p_l3351_37a63b0dd7_5.get()
    global _linked_fn_chunk_react_virtual_mjs_t2p_call_25500___05e958af2f, unit_51fda80c043a, unit_8ce6fe68a7a5
    if not _linked_fn_chunk_react_virtual_mjs_t2p_call_25500___05e958af2f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_8 as unit_8ce6fe68a7a5
        _linked_fn_chunk_react_virtual_mjs_t2p_call_25500___05e958af2f = True
    try:
        value_7 = local_t2p_l3346_feac028b09_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l3347_982862c29c_1
        value_10 = local_t2p_l3351_37a63b0dd7_5
        value_11 = _Cell(value_10)
        value_12 = local_t2p_l3348_9c6f42f660_2
        value_13 = _Cell(value_12)
        value_14 = local_t2p_l3349_21a39c7a33_3
        value_15 = _Cell(value_14)
        value_16 = local_t2p_l3351_37a63b0dd7_5
        value_17 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_16, 0.0, True)
        value_18 = local_t2p_l3351_37a63b0dd7_5
        value_19 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_18, 1.0, True)
        value_20 = unit_8ce6fe68a7a5.fn_chunk_react_virtual_mjs_t2p_fn_25500____74db1f8ec6(state, value_8, value_9, value_11, value_13, value_15, value_17, value_19, True)
        return value_20
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_virtual_mjs_t2p_call_26337___e35369fd94 = False
def fn_chunk_react_virtual_mjs_t2p_call_26337___e35369fd94(state, local_t2p_l3453_36e3b45c01_0, local_t2p_l3454_e1ee2b0f22_1, local_t2p_l3455_4a2a5aa69a_2, local_t2p_l3456_e2f22c3609_3, local_t2p_l3457_b763ec8194_4, local_t2p_l3458_696b705923_5, _by_value=False):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_call_26337___e35369fd94"
    if not _by_value:
        local_t2p_l3453_36e3b45c01_0 = local_t2p_l3453_36e3b45c01_0._value if not local_t2p_l3453_36e3b45c01_0._state else local_t2p_l3453_36e3b45c01_0.get()
        local_t2p_l3454_e1ee2b0f22_1 = local_t2p_l3454_e1ee2b0f22_1._value if not local_t2p_l3454_e1ee2b0f22_1._state else local_t2p_l3454_e1ee2b0f22_1.get()
        local_t2p_l3455_4a2a5aa69a_2 = local_t2p_l3455_4a2a5aa69a_2._value if not local_t2p_l3455_4a2a5aa69a_2._state else local_t2p_l3455_4a2a5aa69a_2.get()
        local_t2p_l3456_e2f22c3609_3 = local_t2p_l3456_e2f22c3609_3._value if not local_t2p_l3456_e2f22c3609_3._state else local_t2p_l3456_e2f22c3609_3.get()
        local_t2p_l3458_696b705923_5 = local_t2p_l3458_696b705923_5._value if not local_t2p_l3458_696b705923_5._state else local_t2p_l3458_696b705923_5.get()
    global _linked_fn_chunk_react_virtual_mjs_t2p_call_26337___e35369fd94, unit_51fda80c043a, unit_9e9201baafa1
    if not _linked_fn_chunk_react_virtual_mjs_t2p_call_26337___e35369fd94:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_7 as unit_9e9201baafa1
        _linked_fn_chunk_react_virtual_mjs_t2p_call_26337___e35369fd94 = True
    try:
        value_7 = local_t2p_l3453_36e3b45c01_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l3454_e1ee2b0f22_1
        value_10 = local_t2p_l3458_696b705923_5
        value_11 = _Cell(value_10)
        value_12 = local_t2p_l3455_4a2a5aa69a_2
        value_13 = _Cell(value_12)
        value_14 = local_t2p_l3456_e2f22c3609_3
        value_15 = _Cell(value_14)
        value_16 = local_t2p_l3458_696b705923_5
        value_17 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_16, 0.0, True)
        value_18 = local_t2p_l3458_696b705923_5
        value_19 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_18, 1.0, True)
        value_20 = unit_9e9201baafa1.fn_chunk_react_virtual_mjs_t2p_fn_26337____8db85a9d1a(state, value_8, value_9, value_11, value_13, value_15, value_17, value_19, True)
        return value_20
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_virtual_mjs_t2p_call_26645___8c6c570c77 = False
def fn_chunk_react_virtual_mjs_t2p_call_26645___8c6c570c77(state, local_t2p_l3492_880fc14f88_0, local_t2p_l3493_074340d6d2_1, local_t2p_l3494_afe5863b8a_2, local_t2p_l3495_dbe1d9045a_3, local_t2p_l3496_5edcf3939f_4, local_t2p_l3497_dbeb274dfe_5, _by_value=False):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_call_26645___8c6c570c77"
    if not _by_value:
        local_t2p_l3492_880fc14f88_0 = local_t2p_l3492_880fc14f88_0._value if not local_t2p_l3492_880fc14f88_0._state else local_t2p_l3492_880fc14f88_0.get()
        local_t2p_l3493_074340d6d2_1 = local_t2p_l3493_074340d6d2_1._value if not local_t2p_l3493_074340d6d2_1._state else local_t2p_l3493_074340d6d2_1.get()
        local_t2p_l3494_afe5863b8a_2 = local_t2p_l3494_afe5863b8a_2._value if not local_t2p_l3494_afe5863b8a_2._state else local_t2p_l3494_afe5863b8a_2.get()
        local_t2p_l3495_dbe1d9045a_3 = local_t2p_l3495_dbe1d9045a_3._value if not local_t2p_l3495_dbe1d9045a_3._state else local_t2p_l3495_dbe1d9045a_3.get()
        local_t2p_l3497_dbeb274dfe_5 = local_t2p_l3497_dbeb274dfe_5._value if not local_t2p_l3497_dbeb274dfe_5._state else local_t2p_l3497_dbeb274dfe_5.get()
    global _linked_fn_chunk_react_virtual_mjs_t2p_call_26645___8c6c570c77, unit_51fda80c043a, unit_f5afe0c4ff8d
    if not _linked_fn_chunk_react_virtual_mjs_t2p_call_26645___8c6c570c77:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_5 as unit_f5afe0c4ff8d
        _linked_fn_chunk_react_virtual_mjs_t2p_call_26645___8c6c570c77 = True
    try:
        value_7 = local_t2p_l3492_880fc14f88_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l3493_074340d6d2_1
        value_10 = local_t2p_l3497_dbeb274dfe_5
        value_11 = _Cell(value_10)
        value_12 = local_t2p_l3494_afe5863b8a_2
        value_13 = _Cell(value_12)
        value_14 = local_t2p_l3495_dbe1d9045a_3
        value_15 = _Cell(value_14)
        value_16 = local_t2p_l3497_dbeb274dfe_5
        value_17 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_16, 0.0, True)
        value_18 = unit_f5afe0c4ff8d.fn_chunk_react_virtual_mjs_t2p_fn_26645____831efa56e9(state, value_8, value_9, value_11, value_13, value_15, value_17, True)
        return value_18
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_virtual_mjs_t2p_call_30073___905e36d4d5 = False
def fn_chunk_react_virtual_mjs_t2p_call_30073___905e36d4d5(state, local_t2p_l3931_2e3a9d03d5_0, local_t2p_l3932_31638d19f0_1, local_t2p_l3933_d7cd87e460_2, local_t2p_l3934_bd57e07bac_3, _by_value=False):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_call_30073___905e36d4d5"
    if not _by_value:
        local_t2p_l3931_2e3a9d03d5_0 = local_t2p_l3931_2e3a9d03d5_0._value if not local_t2p_l3931_2e3a9d03d5_0._state else local_t2p_l3931_2e3a9d03d5_0.get()
        local_t2p_l3932_31638d19f0_1 = local_t2p_l3932_31638d19f0_1._value if not local_t2p_l3932_31638d19f0_1._state else local_t2p_l3932_31638d19f0_1.get()
        local_t2p_l3934_bd57e07bac_3 = local_t2p_l3934_bd57e07bac_3._value if not local_t2p_l3934_bd57e07bac_3._state else local_t2p_l3934_bd57e07bac_3.get()
    global _linked_fn_chunk_react_virtual_mjs_t2p_call_30073___905e36d4d5, unit_4e31027b0653, unit_51fda80c043a
    if not _linked_fn_chunk_react_virtual_mjs_t2p_call_30073___905e36d4d5:
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_d as unit_4e31027b0653
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_chunk_react_virtual_mjs_t2p_call_30073___905e36d4d5 = True
    try:
        value_5 = local_t2p_l3934_bd57e07bac_3
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l3931_2e3a9d03d5_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l3932_31638d19f0_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l3934_bd57e07bac_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = _Cell(value_12)
        value_14 = local_t2p_l3934_bd57e07bac_3
        value_15 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_14, 1.0, True)
        value_16 = _Cell(value_15)
        value_17 = local_t2p_l3934_bd57e07bac_3
        value_18 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_17, 2.0, True)
        value_19 = local_t2p_l3934_bd57e07bac_3
        value_20 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_19, 3.0, True)
        value_21 = unit_4e31027b0653.fn_chunk_react_virtual_mjs_t2p_fn_30073____21c585c07d(state, value_6, value_8, value_10, value_13, value_16, value_18, value_20, True)
        return value_21
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_virtual_mjs_t2p_fn_32403____c6f242467f = False
def fn_chunk_react_virtual_mjs_t2p_fn_32403____c6f242467f(state, local_t2p_l4052_00f392922b_0, local_t2p_l4053_615b41ef54_1, local_t2p_l4054_4b1d3f9e9f_2, local_t2p_l4055_c0e4825ffe_3, _by_value=False):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_fn_32403____c6f242467f"
    if not _by_value:
        local_t2p_l4052_00f392922b_0 = local_t2p_l4052_00f392922b_0._value if not local_t2p_l4052_00f392922b_0._state else local_t2p_l4052_00f392922b_0.get()
    global _linked_fn_chunk_react_virtual_mjs_t2p_fn_32403____c6f242467f, unit_a28d0c353178
    if not _linked_fn_chunk_react_virtual_mjs_t2p_fn_32403____c6f242467f:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_chunk_react_virtual_mjs_t2p_fn_32403____c6f242467f = True
    try:
        value_5 = local_t2p_l4052_00f392922b_0
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_5, True)
        return value_6
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_virtual_mjs__initialization__4bee67c0ea = False
def fn_chunk_react_virtual_mjs__initialization__4bee67c0ea(state) -> None:
    "Generated function: fn_chunk_react_virtual_mjs__initialization__4bee67c0ea"
    global _linked_fn_chunk_react_virtual_mjs__initialization__4bee67c0ea, unit_4029e073410b, unit_5f1acd6a945c, unit_9e9201baafa1, unit_e68ed830658d, unit_fa6768f26563, unit_ff6c52e2c129
    if not _linked_fn_chunk_react_virtual_mjs__initialization__4bee67c0ea:
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_f as unit_4029e073410b
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_7 as unit_9e9201baafa1
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_e as unit_e68ed830658d
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        from harness._translated.units.apps.web.bootstrap import chunk_react_virtual_5c519111aa as unit_ff6c52e2c129
        _linked_fn_chunk_react_virtual_mjs__initialization__4bee67c0ea = True
    try:
        value_1 = state.global_chunk_react_virtual_mjs_t2p_module_recor_3eebd3e669
        value_1 = value_1._value if not value_1._state else value_1.get()
        def value_2():
            def invoke():
                return unit_9e9201baafa1.fn_chunk_react_virtual_mjs_t2p_module_depen_bf9ab13dac(state)
            def clone():
                return value_2()
            return _Function(unit_9e9201baafa1.fn_chunk_react_virtual_mjs_t2p_module_depen_bf9ab13dac, invoke, clone, state._function_code(unit_9e9201baafa1.fn_chunk_react_virtual_mjs_t2p_module_depen_bf9ab13dac), (state, ))
        value_3 = value_2()
        def value_4():
            def invoke():
                return unit_4029e073410b.fn_chunk_react_virtual_mjs_t2p_module_body__91cce860f3(state)
            def clone():
                return value_4()
            return _Function(unit_4029e073410b.fn_chunk_react_virtual_mjs_t2p_module_body__91cce860f3, invoke, clone, state._function_code(unit_4029e073410b.fn_chunk_react_virtual_mjs_t2p_module_body__91cce860f3), (state, ))
        value_5 = value_4()
        value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleConfigure_4875__aba4a9a57c(state, value_1, value_3, value_5, True)
        value_7 = state.global_chunk_react_virtual_mjs_t2p_module_recor_3eebd3e669
        value_7 = value_7._value if not value_7._state else value_7.get()
        def value_8():
            def invoke():
                return unit_e68ed830658d.fn_chunk_react_virtual_mjs_t2p_module_expor_64027cc170(state)
            def clone():
                return value_8()
            return _Function(unit_e68ed830658d.fn_chunk_react_virtual_mjs_t2p_module_expor_64027cc170, invoke, clone, state._function_code(unit_e68ed830658d.fn_chunk_react_virtual_mjs_t2p_module_expor_64027cc170), (state, ))
        value_9 = value_8()
        def value_10():
            def invoke():
                return unit_9e9201baafa1.fn_chunk_react_virtual_mjs_t2p_module_impor_a8ae053210(state)
            def clone():
                return value_10()
            return _Function(unit_9e9201baafa1.fn_chunk_react_virtual_mjs_t2p_module_impor_a8ae053210, invoke, clone, state._function_code(unit_9e9201baafa1.fn_chunk_react_virtual_mjs_t2p_module_impor_a8ae053210), (state, ))
        value_11 = value_10()
        value_12 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleExports_e8b085077c(state, value_7, value_9, value_11, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_virtual_mjs_t2p_module_recor_b1a087ff11 = False
def fn_chunk_react_virtual_mjs_t2p_module_recor_b1a087ff11(state):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_module_recor_b1a087ff11"
    global _linked_fn_chunk_react_virtual_mjs_t2p_module_recor_b1a087ff11, unit_fa6768f26563
    if not _linked_fn_chunk_react_virtual_mjs_t2p_module_recor_b1a087ff11:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_chunk_react_virtual_mjs_t2p_module_recor_b1a087ff11 = True
    try:
        value_1 = _Vector([], 0)
        local_t2p_l0_f2d30b3280_1 = _Cell(value_1)
        value_3 = local_t2p_l0_f2d30b3280_1
        value_4 = value_3
        value_5 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleNew_2069____adae88c456(state, value_4, True)
        return value_5
        return None
    except _Return as returned:
        return returned.value
