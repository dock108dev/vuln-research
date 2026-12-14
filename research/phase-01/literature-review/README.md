# D002 Academic literature review

**Assignment A001 · Workstream R001 · Research cutoff 2026-12-14 · Submitted for technical review**

A vulnerability-independent guarantee already exists when a trusted component controls a well-defined effect and has the facts needed to decide whether to allow it. The literature provides several demonstrations, including spatial isolation, constrained control flow, and parser-generated guarantees. Its harder cases share a different problem. The mechanism needs trustworthy policy, provenance or state that it cannot recover reliably from an arbitrary application. Where research proposed broadly learning those facts, evaluation typically depended on selected workloads, supplied constraints, or human vetting. The strongest follow-up question is whether a narrow preventative guarantee survives real legacy integration at a measurable cost after those prerequisites are made explicit.

## L-F01 Complete mediation and the limits of a monitor

**Formally established for the monitor results, high confidence within the models.** Anderson’s reference validation mechanism names the architecture: tamper resistance, complete mediation, and size sufficient for review. Saltzer and Schroeder develop complete mediation and least privilege as engineering principles. Schneider shows that a monitor that observes one execution and can truncate it is limited to safety properties under his execution-monitor model. A disallowed action can be stopped only when a finite observed prefix reveals the violation and the monitor controls that action before commitment. The result gives a necessary boundary. An implementation still needs an observable alphabet, a computable decision, and authority over every path to the effect. Havelund and Roşu’s finite-trace verification and Bauer et al.’s three-valued semantics make incomplete evidence explicit. An online report can remain inconclusive and an observer can report a violation after its effect. Ligatti et al. expand what can be enforced when the monitor may edit actions under different notions of transparency. Their result depends on the ability to alter output and does not create a missing business-intent signal. [L-S55](#l-s55) [L-S01](#l-s01) [L-S02](#l-s02) [L-S03](#l-s03) [L-S04](#l-s04) [L-S05](#l-s05)

**Formally established, high confidence within the models.** Goguen and Meseguer’s noninterference asks whether one domain’s actions can affect what another domain observes. Clarkson and Schneider place this kind of condition among hyperproperties, which constrain sets of traces. An ordinary one-run observer cannot compare all alternatives, even when it sees every event in that run. Static proof, deliberate separation, and models that make paired executions available address different versions of this limitation. Sabelfeld and Myers explain how tracks of explicit data and control dependence differ and why the observations and release policy matter. Secrecy about a message, about its delivery, and about its timing therefore entail distinct proof statements. [L-S06](#l-s06) [L-S07](#l-s07) [L-S08](#l-s08)

## L-F02 Grammar, SQL provenance and database policy

**Theoretically proposed and demonstrated by original researchers, high confidence in scope and moderate in transfer.** LangSec treats inputs as languages and advocates bounded recognition and consistent interpretation. Two components can recognize equivalent strings while assigning different meanings to them. A specification and a shared or verified interpretation make that mismatch assessable. EverParse later generates parsers and serializers from a specification of supported binary message formats and proves memory safety, parser/serializer relationships and non-malleability at the generated F* level. The authors state their toolchain assumptions explicitly. It is evidence for replacing or tightly controlling a parsing surface when the protocol fits the description language. Business authorization and compatibility with representation quirks remain separate questions. [L-S11](#l-s11) [L-S12](#l-s12) [L-S13](#l-s13)

**Demonstrated by original researchers, high confidence in the reported experiment and moderate in scope.** AMNESIA derives SQL query models at Java issue sites by static analysis and checks outgoing query structure at runtime. Its claim depends on fidelity and coverage of those inferred models and instrumentation. WASP changes the basis to provenance. It instruments Java bytecode, positively marks trusted data and checks the role of untrusted characters in SQL syntax. Its authors report all cases in their test corpus blocked and no false positives across their tested legitimate accesses on seven applications. The results are observations on that app and workload set, and leave dialects, uninstrumented paths and intentionally dynamic query structure unresolved. PQL is another 2005 example of compiling explicitly stated application-level event patterns into complementary static and dynamic checkers. A generic proposal to infer query shape or program trust and then enforce it at the SQL sink has substantial prior art. [L-S14](#l-s14) [L-S15](#l-s15) [L-S16](#l-s16)

**Demonstrated by original researchers, high confidence in scope.** Fine-grained DB policy enforcement predates this assignment. Qapla translates specified policy over rows, columns, time and querier identity into query-time enforcement. It evaluated HotCRP and APPLY. The prototype shares an address space with the application and trusts the principal the application passes to it. The paper explicitly identifies this as an assumption and discusses a separate process and strengthened authentication. Its cell-blinding mode was expensive for some workloads, and the main evaluation used row suppression with adjustments for overly general queries. Qapla therefore supplies both a concrete comparator and a reason to test principal binding and independent mediation. [L-S09](#l-s09)

**Demonstrated by original researchers, high confidence in scope.** Ote already extracts candidate external database policies from Ruby on Rails by summarizing SQL paths and was evaluated on three real applications. It surfaces the derivation for review. Its authors expressly leave completeness and soundness of the inferred policy unguaranteed. Richer SQL is approximated when generating its project-select-join views, and some application invariants were manually supplied. This narrows any novelty claim about policy extraction and audit provenance. A separate question is what an enforcing boundary can cover after somebody provides and attests the policy and principal, how much policy work remains, and which ordinary application paths fail. Read filtering, control of query syntax and permissions for consequential writes are different claim surfaces. [L-S10](#l-s10)

## L-F03 Taint, dynamic instrumentation and runtime self-protection

**Demonstrated by original researchers, high confidence in scope and moderate in transfer.** Static FlowDroid models Android lifecycle and program structure to infer potential flows without executing each path. Its published recall and precision are benchmark measures. Dynamic Phosphor rewrites JVM bytecode and reports mean runtime overheads of 51.9% for DaCapo and 55.1% for ScalaBench on HotSpot 7 in its configuration. Galette combines shadowing and mirroring to improve compatibility and accuracy of tag propagation on modern JVMs. Its assessment compares program semantics, coverage and costs across Java versions, synthetic method/behavior tests, and real Java workloads. It shares an author with Phosphor and stays an original-researcher comparison. Neither tag engine supplies source authorization or sink policy by itself. Direct propagation coverage, control dependence, framework behavior, native transitions and persistence are separate items in a defensible coverage statement. [L-S17](#l-s17) [L-S18](#l-s18) [L-S19](#l-s19) [L-S08](#l-s08)

**Formally established for the described propagation examples and demonstrated by original researchers for the infrastructure, high confidence in scope.** Schwartz et al. illustrate a precision trade-off. A tag policy can miss dependencies through computed addresses, while propagating every such tag can classify ordinary packet-processing behavior as suspect. DynamoRIO’s code cache and runtime transformation and Valgrind’s shadow value framework supply observability on binary software without original source. Those facilities need an explicit coverage audit and a trusted enforcement path before their observations support a preventative claim. Incomplete or overly broad taint is a mechanism/model problem, so improving the JVM tag engine alone cannot settle it. [L-S20](#l-s20) [L-S21](#l-s21) [L-S22](#l-s22)

**Independently experimentally demonstrated for the tested tools and systems, moderate confidence in transfer.** Sureda Riera et al. evaluate RASP and WAF products using a benchmark and an objective that balances false alarms and detections. Seth et al. report a separate comparison on OpenMRS. Their selected RASP tool showed observed protection for injection cases within the study. Other tested categories remained exposed. A single application and selected tool limit generalization. Runtime proximity gives access to useful context. Evidence for a product or hook being present does not establish that it sees every path where a defined effect can occur. Tests should follow the effect at the sink and retain both missed and wrongly blocked cases. [L-S23](#l-s23) [L-S24](#l-s24)

## L-F04 Small trusted boundaries, sandboxing and capabilities

**Formally established for the seL4 proof statements, high confidence.** Klein et al. report refinement of an operating-system kernel’s C implementation to its formal specification. Murray et al. separately establish an information-flow variant for a configured C implementation, with assembly, boot, compiler and hardware assumptions for that proof. The later journal paper describes binary refinement for applicable builds, which discharges the compiler assumption for the covered result and configuration. Current project documentation identifies hardware, assembly, DMA and other boundaries. Ge et al. show why time needs separate isolation and investigate hardware limitations on x86 and Arm. A later formal result derives timing-channel freedom under an abstract partitioned hardware/software model and demonstrates an instantiation boundary. Kernel proofs apply to kernel behavior and modeled observations. An application still decides its own business permission rules. [L-S25](#l-s25) [L-S26](#l-s26) [L-S27](#l-s27) [L-S28](#l-s28) [L-S29](#l-s29) [L-S30](#l-s30)

**Demonstrated by original researchers, high confidence in scope.** Wahbe et al. instrument native instructions to enforce fault-domain boundaries and report architecture- and workload-dependent overhead. Capsicum combines a process capability mode and delegated file descriptors in FreeBSD. Ported examples show its practical authority model, with design work to identify rights and split privileged initialization from constrained operation. Janus demonstrates historical application confinement through a monitored system-call interface. These approaches can confine existing code with little or no change in favorable cases. Legacy code that needs broad ambient authority or inherits privileged descriptors requires a broker, privilege separation, or a weaker property. [L-S31](#l-s31) [L-S32](#l-s32) [L-S33](#l-s33)

**Formally established for specified transformations and demonstrated by original researchers in deployment and benchmarks, high confidence in scope.** CompCertSfi proves a compiler transformation that implements an SFI boundary, with a runtime and proof assumptions. Bosamiya et al. apply machine-checked proofs and a safe Rust embedding to two Wasm sandboxing designs within the same research team. WaVe verifies a sandboxing runtime with an explicit model of host calls. RLBox uses an isolation boundary with typed handling of data exchanged with libraries and was integrated into Firefox initially for a font library. This chain advances the evidentiary standard from checked instructions to meaningful boundary contracts. A module may still give a wrong legitimate output, and a caller can grant it too much authority or misuse its return data. [L-S34](#l-s34) [L-S35](#l-s35) [L-S36](#l-s36) [L-S37](#l-s37)

**Demonstrated by original researchers, high confidence in study scope.** A 2026 case study on production Intel TDX Module firmware modeled hardware interactions and derived 418 verification tasks for 22 representative interface functions. Six analyzers produced evidence using complementary techniques. The authors report roughly ten to twelve person-months of verification engineering. The unit of assurance is a property, an interface and a harness with explicit hardware assumptions. This is a concrete deployment-cost warning when extrapolating to proprietary firmware or safety-critical controllers. [L-S56](#l-s56)

## L-F05 Proof at admission, memory safety and compiler-enforced integrity

**Formally established for proof-covered semantics, high confidence.** Necula’s proof-carrying code lets a consumer validate evidence that an arriving executable satisfies a specified policy. The consumer trusts its policy and checking logic. Delivering a safety proof for arbitrary legacy programs is a separate and potentially expensive obligation. Leroy’s CompCert proves preservation from its modeled C semantics through compiler passes, subject to the supported toolchain boundary. Yang et al.’s independent Csmith study found miscompilations in parts of the then-tested CompCert toolchain outside the proof and found no wrong-code bug in its proved middle-end in their campaign. That combination is a useful precedent for testing links beyond the proof and reporting the distinction. [L-S38](#l-s38) [L-S39](#l-s39) [L-S40](#l-s40)

**Formally established for the modeled Rust subset and demonstrated by original researchers for CHERI prototypes, high confidence in scope.** RustBelt’s machine-checked proof covers a realistic subset and supplies proof obligations for libraries that use unsafe operations. Retroactively applying that guarantee to existing native binaries generally requires source replacement or a different enforcement mechanism. CHERI’s tagged hardware capabilities and CheriABI provide pointer provenance, bounds, permissions and opportunities for fine-grained compartmentalization using compatible code and a supporting platform. Living-object bounds and lifetime enforcement are distinct. A spatial mechanism alone leaves dangling references within its nominal bounds unless a compatible temporal mechanism addresses lifetime. Capabilities also permit a logically wrong action within a legitimately granted right. [L-S41](#l-s41) [L-S42](#l-s42) [L-S43](#l-s43) [L-S44](#l-s44)

**Formally established for CFI’s modeled property, demonstrated by original researchers for DFI, and independently experimentally demonstrated for selected CFI implementations and applications, high confidence in scope.** Abadi et al. restrict control transfers to a permitted graph. Castro et al.’s DFI instruments writes and reads to check whether a reaching writer belongs to a statically permitted set. Compile-time conservatism, interoperability and the selected granularity affect practical protection. Carlini et al. show that permitted transfers can still produce undesired effects in studied programs. Becker et al. assess actual user-space CFI deployment across multiple ecosystems and find deployment coverage and protections vary. For DFI, the original web-server experiment illustrates why the acceptance metric matters: mean response time rose by 0.1% while peak throughput fell by 23%. CFI and DFI establish valuable invariants whose policy may permit behavior that still violates application intent. [L-S45](#l-s45) [L-S46](#l-s46) [L-S47](#l-s47) [L-S48](#l-s48)

## L-F06 Automated repair and assurance evidence

**Demonstrated by original researchers and contradicted by available evidence at the level of broad correctness inference, high confidence in scope.** GenProg can discover test-passing source edits in legacy applications. Qi et al. found incorrect outputs in reported results for multiple generate-and-validate systems, then demonstrated that a functionality-deletion baseline can score unexpectedly well on weak oracles. Smith et al. use separate construction and assessment test suites and report overfitting that harms held-out behavior. One author developed GenProg, so this follow-up uses a distinct assessment and overlaps with the original research team. These results justify a held-out functional oracle, explicit checks for lost workflows, and a claim narrower than “passing tests repaired the defect.” They also illustrate why enforcement that stops an effect must be compared to the same legitimate workflow across conditions. [L-S49](#l-s49) [L-S50](#l-s50) [L-S51](#l-s51)

**Demonstrated in the DARPA competition and independently experimentally demonstrated by NIST for its tool-assessment setting, high confidence in scope.** DARPA’s Cyber Grand Challenge demonstrated autonomous analysis and repair in competition-specific challenge programs. It gives historical evidence for speeding analysis and response. Its competition metrics do not demonstrate a standing invariant over arbitrary existing stacks. NIST SATE compares static-analysis findings on known cases, reports noise and coverage observations, and discusses evaluation weaknesses. NIST IR 8397 recommends multiple developer verification techniques including threat modeling and tests. Neither a tool suite nor meeting that process standard by itself provides a deployment-level complete-mediation argument. [L-S52](#l-s52) [L-S53](#l-s53) [L-S54](#l-s54)

## Implications for synthesis

- **Start from the effect and the authority needed to prevent it.** A verified parser, a bounds check and a principal-aware database policy decide different facts. Select one output, boundary and observation model before choosing a technology.
- **Require specificity for novelty.** SQL policy enforcement, SQL grammar and provenance checks, policy extraction, retrofitted isolation and verified monitor strategies are established lines of work. A defensible contribution could come from demonstrating a bounded invariant on held-out legacy applications with attributable intent, complete mediation and measured functional and deployment costs. Relevant contrary evidence includes Qapla’s principal and cell-blinding constraints, Ote’s semantic and completeness limits, and CFI deployment differences.
- **Separate costs and evidence.** Include permissive baseline, policy/monitor boundary and application-relative legitimate workflows. Track upfront policy/porting work as well as ongoing workload cost. Record properties weakened by compatibility, assumptions required to prove coverage, false positives, and the trust boundary. Original-author benchmark figures inform hypotheses and experiment design.
- **Scope uncertainty.** This review found no independently replicated broad legacy guarantee from the specific candidate families examined. Original and independent evaluations are uneven across families. This is a curated targeted review and has limited power to infer absence of an unindexed result, modern product feature or paper. Industrial certification, closed commercial binaries, firmware portability and physical safety have limited direct evidence in this academic sample.

## Search and evidence handling

Used direct web research through 2026-12-14. Search groups combined canonical names and concepts with terms such as *formal proof*, *independent evaluation*, *limitations*, *overhead*, *legacy*, and venue names. Backward citations linked AMNESIA/WASP and PQL; later selected works linked static/dynamic information flow, Phosphor to Galette, Schneider to edit automata and hyperproperties, SFI to verified Wasm isolation, and kernel verification to temporal isolation. Forward topical searches sampled follow-up through 2026, including Ote at OSDI 2026. Counterevidence was sought on taint precision, CFI coverage, compiler proof boundaries, RASP evaluation, policy extraction and repair overfitting. Peer-reviewed originals and official government or project records were preferred. The scan is narrative and targeted, with no systematic coverage denominator. No artifacts were rerun. “Full text” below means relevant body text was accessible and inspected. “Abstract/official record” identifies any source used at that access depth. Evidence class in the findings describes what the source supports. Confidence describes certainty in that scoped interpretation. A bibliographic ID and a link support a claim only within its stated source scope.

## Source register

<a id="l-s01"></a>
- **L-S01 — Jerome H. Saltzer and Michael D. Schroeder (1975), “The Protection of Information in Computer Systems.”** DOI `10.1109/PROC.1975.9939`. Full text, §I.A design principles, especially complete mediation, least privilege and economy of mechanism. [Article](https://www.cs.virginia.edu/~evans/cs551/saltzer/)

<a id="l-s02"></a>
- **L-S02 — Fred B. Schneider (2000), “Enforceable Security Policies.”** DOI `10.1145/353323.353382`. Full text, §§2–3. Defines execution-monitor assumptions and the finite-prefix characterization plus security automata. [Author copy](https://www.cs.cornell.edu/fbs/publications/EnfSecPols.pdf)

<a id="l-s03"></a>
- **L-S03 — Jay Ligatti, Lujo Bauer and David Walker (2005), “Edit Automata: Enforcement Mechanisms for Run-Time Security Policies.”** DOI `10.1007/s10207-004-0046-8`. Full text, §§2–3 and §6. Compares precise/effective enforcement and the extra authority of insertion and suppression. [Author copy](https://users.ece.cmu.edu/~lbauer/papers/2005/ijis2005-editauto.pdf)

<a id="l-s04"></a>
- **L-S04 — Grigore Roşu and Klaus Havelund (2005), “Rewriting-based Techniques for Runtime Verification.”** DOI `10.1007/s10515-005-6205-y`. Full text, abstract and §§2–3. Defines finite-trace temporal semantics and monitor generation. [Author copy](https://fsl.cs.illinois.edu/publications/rosu-havelund-2005-jase.pdf)

<a id="l-s05"></a>
- **L-S05 — Andreas Bauer, Martin Leucker and Christian Schallhart (2011), “Runtime Verification for LTL and TLTL.”** DOI `10.1145/2000799.2000800`. Full text, §2. Three-valued semantics evaluate prefixes against possible extensions. [Article copy](https://cs.uwaterloo.ca/~bbonakda/teaching/CS745/papers/RV.pdf)

<a id="l-s06"></a>
- **L-S06 — Joseph A. Goguen and José Meseguer (1982), “Security Policies and Security Models.”** DOI `10.1109/SP.1982.10014`. Full text, §§2–3. Specifies policy using observers and noninterfering actions in an abstract machine. [Article copy](https://www.cs.purdue.edu/homes/ninghui/readings/AccessControl/goguen_meseguer_82.pdf)

<a id="l-s07"></a>
- **L-S07 — Michael R. Clarkson and Fred B. Schneider (2010), “Hyperproperties.”** DOI `10.3233/JCS-2009-0393`. Full text, §§2–4. Distinguishes trace properties from sets of trace properties and analyzes noninterference. [Journal article](https://journals.sagepub.com/doi/pdf/10.3233/JCS-2009-0393)

<a id="l-s08"></a>
- **L-S08 — Andrei Sabelfeld and Andrew C. Myers (2003), “Language-Based Information-Flow Security.”** DOI `10.1109/JSAC.2002.806121`. Full text, §§II–IV. Surveys direct and control-dependent flows, semantic security and contextual release. [Author copy](https://www.cs.cornell.edu/andru/papers/jsac/sm-jsac03.pdf)

<a id="l-s09"></a>
- **L-S09 — Aastha Mehta, Eslam Elnikety, Katura Harvey, Deepak Garg and Peter Druschel (2017), “Qapla: Policy Compliance for Database-Backed Systems.”** USENIX Security 2017 proceedings, ISBN `978-1-931971-40-9`. Full text, §§1, 3.4–3.5 and 5. Defines query-time policy and implementation authority assumptions and evaluates two applications. [Paper](https://www.usenix.org/system/files/conference/usenixsecurity17/sec17-mehta.pdf)

<a id="l-s10"></a>
- **L-S10 — Wen Zhang, Dev Bali, Jamison Kerney, Aurojit Panda and Scott Shenker (2026), “Extracting Database Access-Control Policies from Web Applications.”** OSDI 2026 proceedings, ISBN `978-1-939133-55-7`. Full text, §§3–4 and 7, especially §3 non-guarantees and §7.1.3 supplied constraints. Defines Ote and studies three applications. [Paper](https://www.usenix.org/system/files/osdi26-zhang-wen.pdf)

<a id="l-s11"></a>
- **L-S11 — Len Sassaman, Meredith L. Patterson, Sergey Bratus, Michael E. Locasto and Anna Shubina (2011), “Security Applications of Formal Language Theory.”** Dartmouth `TR2011-709`. Full text, input languages and composed recognition. Explains when recognizer complexity and interpretation become assurance problems. [Technical report](https://www.cs.dartmouth.edu/~sergey/langsec/papers/langsec-tr.pdf)

<a id="l-s12"></a>
- **L-S12 — Falcon Darkstar Momot, Sergey Bratus, Sven M. Hallberg and Meredith L. Patterson (2016), “The Seven Turrets of Babel: A Taxonomy of LangSec Errors and How to Expunge Them.”** DOI `10.1109/SecDev.2016.019`. Full text, §§I–II and taxonomy. Catalogues recurring recognition and parser composition errors. [Author copy](https://langsec.org/papers/langsec-cwes-secdev2016.pdf)

<a id="l-s13"></a>
- **L-S13 — Tahina Ramananandro, Antoine Delignat-Lavaud, Cédric Fournet, Nikhil Swamy, Tej Chajed, Nadim Kobeissi and Jonathan Protzenko (2019), “EverParse: Verified Secure Zero-Copy Parsers for Authenticated Message Formats.”** USENIX Security 2019 proceedings. Full text, §§1–2 and 6–8. Claims for generated code and lists trusted toolchain components. [Paper](https://www.usenix.org/system/files/sec19-ramananandro_0.pdf)

<a id="l-s14"></a>
- **L-S14 — William G. J. Halfond and Alessandro Orso (2005), “AMNESIA: Analysis and Monitoring for NEutralizing SQL-Injection Attacks.”** DOI `10.1145/1101908.1101935`. Official author project record, approach steps 1–4, plus full-text author demo document. Establishes static query modeling and runtime monitoring. [Author record](https://viterbi-web.usc.edu/~halfond/amnesia.html) [ICSE demonstrator](https://sites.cc.gatech.edu/home/orso/papers/halfond.orso.ICSEDEMO06.pdf)

<a id="l-s15"></a>
- **L-S15 — William G. J. Halfond, Alessandro Orso and Panagiotis Manolios (2006), “Using Positive Tainting and Syntax-Aware Evaluation to Counter SQL Injection Attacks.”** DOI `10.1145/1181775.1181797`. Full text, technique and evaluation sections. Describes WASP instrumentation and seven-app experiment. [Author copy](https://sites.cc.gatech.edu/home/orso/papers/halfond.orso.manolios.FSE06.pdf)

<a id="l-s16"></a>
- **L-S16 — Michael Martin, Benjamin Livshits and Monica S. Lam (2005), “Finding Application Errors and Security Flaws Using PQL: A Program Query Language.”** DOI `10.1145/1094811.1094840`. Full text, abstract and §§1–2. Domain policy patterns generate a static and runtime checker. [Author copy](https://suif.stanford.edu/papers/oopsla05pql.pdf)

<a id="l-s17"></a>
- **L-S17 — Steven Arzt, Siegfried Rasthofer, Christian Fritz, Eric Bodden, Alexandre Bartel, Jacques Klein, Yves Le Traon, Damien Octeau and Patrick McDaniel (2014), “FlowDroid: Precise Context, Flow, Field, Object-Sensitive and Lifecycle-Aware Taint Analysis for Android Apps.”** DOI `10.1145/2594291.2594299`. Abstract/bibliographic record. The authors describe an Android lifecycle model and benchmark against known flow cases. [Publication](https://doi.org/10.1145/2594291.2594299)

<a id="l-s18"></a>
- **L-S18 — Jonathan Bell and Gail E. Kaiser (2014), “Phosphor: Illuminating Dynamic Data Flow in Commodity JVMs.”** DOI `10.1145/2714064.2660212`. Full text, §5 and Table 1. Bytecode instrumentation and original benchmark overhead. [Paper](https://www.cs.columbia.edu/~junfeng/14fa-e6121/papers/phosphor.pdf)

<a id="l-s19"></a>
- **L-S19 — Katherine Hough and Jonathan Bell (2025), “Dynamic Taint Tracking for Modern Java Virtual Machines.”** DOI `10.1145/3729349`, artifact DOI `10.6084/m9.figshare.26880619.v2`. Full text, §§3–5. Galette’s combined tag implementation and versioned comparative assessment. [Author copy](https://www.jonbell.net/preprint/fse25-galette.pdf)

<a id="l-s20"></a>
- **L-S20 — Edward J. Schwartz, Thanassis Avgerinos and David Brumley (2010), “All You Ever Wanted to Know About Dynamic Taint Analysis and Forward Symbolic Execution.”** DOI `10.1109/SP.2010.26`. Full text, §§II–III. Describes tag semantics and overtaint/undertaint limitations. [Author copy](https://users.ece.cmu.edu/~aavgerin/papers/Oakland10.pdf)

<a id="l-s21"></a>
- **L-S21 — Derek Bruening, Timothy Garnett and Saman Amarasinghe (2003), “An Infrastructure for Adaptive Dynamic Optimization.”** DOI `10.1109/CGO.2003.1191551`. Full text, design and evaluation. DynamoRIO runtime code manipulation and code-cache considerations. [Author copy](https://www.burningcutlery.com/derek/docs/adaptive-CGO03.pdf)

<a id="l-s22"></a>
- **L-S22 — Nicholas Nethercote and Julian Seward (2007), “Valgrind: A Framework for Heavyweight Dynamic Binary Instrumentation.”** DOI `10.1145/1250734.1250746`. Official design publication index and paper summary. Shadow values and user-mode binary instrumentation enable implemented analysis tools. [Project design and papers](https://valgrind.org/docs/manual/design-impl.html)

<a id="l-s23"></a>
- **L-S23 — Tomás Sureda Riera, Juan Ramón Bermejo Higuera, Javier Bermejo Higuera, Juan Antonio Sicilia Montalvo and José Javier Martínez Herráiz (2022), “Systematic Approach for Web Protection Runtime Tools’ Effectiveness Analysis.”** DOI `10.32604/cmes.2022.020976`. Full text, methods and results. Evaluates selected RASP/WAF tools with benchmark inputs and false-alarm measures. [Journal article](https://www.techscience.com/CMES/v133n3/49215/html)

<a id="l-s24"></a>
- **L-S24 — Aishwarya Seth, Saikath Bhattacharya, Sarah Elder, Nusrat Zahan and Laurie Williams (2025 journal article), “Comparing Effectiveness and Efficiency of Interactive Application Security Testing (IAST) and Runtime Application Self-Protection (RASP) Tools in a Large Java-based System.”** DOI `10.1007/s10664-025-10621-5` and `arXiv:2312.17726`. Published abstract and full-text preprint, §§6–7. The selected RASP tool showed limited protection categories on OpenMRS. [Journal article](https://link.springer.com/article/10.1007/s10664-025-10621-5) [Preprint](https://arxiv.org/abs/2312.17726)

<a id="l-s25"></a>
- **L-S25 — Gerwin Klein and colleagues (2009), “seL4: Formal Verification of an OS Kernel.”** DOI `10.1145/1629575.1629596`. Official author record plus §§3–4 of the paper. Describes the kernel refinement stack and original trust assumptions. [Publication and paper](https://isabelle.in.tum.de/~kleing/papers/sosp09.html)

<a id="l-s26"></a>
- **L-S26 — Toby Murray, Daniel Matichuk, Matthew Brassil, Peter Gammie, Timothy Bourke, Sean Seefried, Corey Lewis, Xin Gao and Gerwin Klein (2013), “seL4: From General Purpose to a Proof of Information Flow Enforcement.”** DOI `10.1109/SP.2013.35`. Full text, abstract and §§II, VIII. Specifies a configuration and named covert-channel limitations. [Paper](https://www.ieee-security.org/TC/SP2013/papers/4977a415.pdf)

<a id="l-s27"></a>
- **L-S27 — Gerwin Klein, June Andronick, Kevin Elphinstone, Toby Murray, Thomas Sewell, Rafal Kolanski and Gernot Heiser (2014), “Comprehensive Formal Verification of an OS Microkernel.”** DOI `10.1145/2560537`. Full text, §2 and binary-refinement discussion. Documents later proof layers and which transformations are covered. [Paper](https://www.cs.cmu.edu/~15811/papers/seL4-journal.pdf)

<a id="l-s28"></a>
- **L-S28 — seL4 Foundation (living documentation checked 2026-12-14), “What the Proofs Assume.”** Official project reference. Hardware, assembly, boot code, DMA and binary-proof configuration. [Assumptions](https://www.sel4.org/Verification/assumptions.html)

<a id="l-s29"></a>
- **L-S29 — Qian Ge, Yuval Yarom, Tom Chothia and Gernot Heiser (2019), “Time Protection: The Missing OS Abstraction.”** DOI `10.1145/3302424.3303976`. Full text, §§3–5. Prototype mechanisms, measured cost and architecture-dependent timing limitations. [Author copy](https://tomchothia.gitlab.io/Papers/EuroSys19.pdf)

<a id="l-s30"></a>
- **L-S30 — Scott Buckley, Robert Sison, Nils Wistoff, Curtis Millar, Toby Murray, Gerwin Klein and Gernot Heiser (2023 preprint), “Proving the Absence of Microarchitectural Timing Channels.”** `arXiv:2310.17046`. Full text, introduction, proof/model and discussion. Derives absence under a partitioning contract for modeled resources. [Preprint](https://arxiv.org/abs/2310.17046)

<a id="l-s31"></a>
- **L-S31 — Robert Wahbe, Steven Lucco, Thomas E. Anderson and Susan L. Graham (1993), “Efficient Software-Based Fault Isolation.”** DOI `10.1145/168619.168635`. Full text, §§3–5. Native fault-domain checks and measured micro/macro benchmark overhead. [Author copy](https://homes.cs.washington.edu/~tom/pubs/sfi.pdf)

<a id="l-s32"></a>
- **L-S32 — Robert N. M. Watson, Jonathan Anderson, Ben Laurie and Kris Kennaway (2010), “Capsicum: Practical Capabilities for UNIX.”** USENIX Security 2010 proceedings. Full text, capability mode, compartmentalization case studies and evaluation. [Paper](https://static.usenix.org/events/sec10/tech/full_papers/Watson.pdf)

<a id="l-s33"></a>
- **L-S33 — Ian Goldberg, David Wagner, Randi Thomas and Eric A. Brewer (1996), “A Secure Environment for Untrusted Helper Applications.”** USENIX Security 1996 proceedings. Project overview and paper §2. Janus uses a system-call mediated execution environment. [Publication](https://people.eecs.berkeley.edu/~daw/janus/)

<a id="l-s34"></a>
- **L-S34 — Frédéric Besson, Sandrine Blazy, Alexandre Dang, Thomas Jensen and Pierre Wilke (2019), “Compiling Sandboxes: Formally Verified Software Fault Isolation.”** DOI `10.1007/978-3-030-17184-1_18`. Full text, §§1, 3–5. Defines and proves a portable C compiler transformation and compares performance. [Chapter](https://link.springer.com/chapter/10.1007/978-3-030-17184-1_18)

<a id="l-s35"></a>
- **L-S35 — Jay Bosamiya, Wen Shih Lim and Bryan Parno (2022), “Provably-Safe Multilingual Software Sandboxing Using WebAssembly.”** USENIX Security 2022 proceedings. Full text, §§1–3 and evaluation. Compares verified runtime and compiler translation-validation approaches. [Publication and paper](https://www.usenix.org/conference/usenixsecurity22/presentation/bosamiya)

<a id="l-s36"></a>
- **L-S36 — Evan Johnson, Evan Laufer, Zijie Zhao, Dan Gohman, Shravan Narayan, Stefan Savage, Deian Stefan and Fraser Brown (2023), “WaVe: a Verifiably Secure WebAssembly Sandboxing Runtime.”** DOI `10.1109/SP46215.2023.10179357`. Full text, §§2–3 and evaluation. Threat model includes the runtime host-call boundary and records remaining trust. [Author copy](https://cseweb.ucsd.edu/~dstefan/pubs/johnson%3A2023%3Awave.pdf)

<a id="l-s37"></a>
- **L-S37 — Shravan Narayan, Craig Disselkoen, Tal Garfinkel, Nathan Froyd, Eric Rahm, Sorin Lerner, Hovav Shacham and Deian Stefan (2020), “Retrofitting Fine Grain Isolation in the Firefox Renderer.”** USENIX Security 2020 proceedings. Full text, §§2–5, confirms boundary handling and Firefox deployment reported by authors. [Publication and paper](https://www.usenix.org/conference/usenixsecurity20/presentation/narayan)

<a id="l-s38"></a>
- **L-S38 — George C. Necula (1997), “Proof-Carrying Code.”** DOI `10.1145/263699.263712`. Paper copy and related author overview, policy validation and producer/consumer roles. [Original publication](https://doi.org/10.1145/263699.263712) [Author overview](https://people.eecs.berkeley.edu/~necula/Papers/pcc_fmcs97.pdf)

<a id="l-s39"></a>
- **L-S39 — Xavier Leroy (2009), “Formal Verification of a Realistic Compiler.”** DOI `10.1145/1538788.1538814`. Full text, compiler structure and semantics-preservation discussion. Separate proof-covered transformations from the complete build path. [Paper](https://www.cs.utexas.edu/~bornholt/courses/cs345h-22au/papers/compcert.pdf)

<a id="l-s40"></a>
- **L-S40 — Xuejun Yang, Yang Chen, Eric Eide and John Regehr (2011), “Finding and Understanding Bugs in C Compilers.”** DOI `10.1145/1993498.1993532`. Full text, §§1 and 3.3. Csmith experiment and observed results inside and outside the CompCert proof boundary. [Author copy](https://users.cs.utah.edu/~regehr/papers/pldi11-preprint.pdf)

<a id="l-s41"></a>
- **L-S41 — Ralf Jung, Jacques-Henri Jourdan, Robbert Krebbers and Derek Dreyer (2018), “RustBelt: Securing the Foundations of the Rust Programming Language.”** DOI `10.1145/3158154`. Full text, §§1 and 5–7. Machine-checked safety proof of a representative language subset and verification obligations for unsafe library code. [Author copy](https://people.mpi-sws.org/~dreyer/papers/rustbelt/paper.pdf)

<a id="l-s42"></a>
- **L-S42 — Robert N. M. Watson and colleagues (2015), “CHERI: A Hybrid Capability-System Architecture for Scalable Software Compartmentalization.”** DOI `10.1109/SP.2015.9`. Full text, design and evaluation. Hardware capabilities and software compartmentalization prototype. [Paper](https://www.ieee-security.org/TC/SP2015/papers-archived/6949a020.pdf)

<a id="l-s43"></a>
- **L-S43 — Brooks Davis and colleagues (2019), “CheriABI: Enforcing Valid Pointer Provenance and Minimizing Pointer Privilege in the POSIX C Run-time Environment.”** DOI `10.1145/3297858.3304042`. Full text, design and experiment. Applies capability provenance and pointer privilege to adapted POSIX processes. [Paper](https://papers.freebsd.org/2019/davis-asplos-cheriabi.files/201904-asplos-cheriabi.pdf)

<a id="l-s44"></a>
- **L-S44 — CHERI Project (living guide checked 2026-12-14), “Referential, Spatial, and Temporal Safety.”** Official project reference. Defines the distinctions among pointer provenance, bounds and object lifetime. [Programming guide](https://ctsrd-cheri.github.io/cheri-c-programming/cheri-ccpp/referential-spatial-temporal-safety.html)

<a id="l-s45"></a>
- **L-S45 — Martín Abadi, Mihai Budiu, Úlfar Erlingsson and Jay Ligatti (2005), “Control-Flow Integrity.”** DOI `10.1145/1102120.1102165`. Full text, §§2–4 and evaluation. Restricts control transfers, giving a security guarantee under modeled assumptions. [Author copy](https://mihaibudiu.github.io/work/ccs05.pdf)

<a id="l-s46"></a>
- **L-S46 — Miguel Castro, Manuel Costa and Tim Harris (2006), “Securing Software by Enforcing Data-flow Integrity.”** OSDI 2006 proceedings. Full text, §§2–3 and evaluation. Statically derives reaching definitions, checks reads/writes and measures throughput and latency. [Paper](https://www.usenix.org/legacy/event/osdi06/tech/full_papers/castro/castro_html/)

<a id="l-s47"></a>
- **L-S47 — Nicolas Carlini, Antonio Barresi, Mathias Payer, David Wagner and Thomas R. Gross (2015), “Control-Flow Bending: On the Effectiveness of Control-Flow Integrity.”** USENIX Security 2015 proceedings. Abstract and discussion sections. Independent assessment demonstrates residual prohibited effects can remain on graph-permitted paths. [Publication and paper](https://www.usenix.org/conference/usenixsecurity15/technical-sessions/presentation/carlini)

<a id="l-s48"></a>
- **L-S48 — Lucas Becker, Matthias Hollick and Jiska Classen (2024), “SoK: On the Effectiveness of Control-Flow Integrity in Practice.”** WOOT 2024 proceedings. Full text, introduction and deployment findings. Compares production ecosystem coverage and actual policy precision. [Paper](https://www.usenix.org/system/files/woot24-becker.pdf)

<a id="l-s49"></a>
- **L-S49 — Claire Le Goues, ThanhVu Nguyen, Stephanie Forrest and Westley Weimer (2012), “GenProg: A Generic Method for Automatic Software Repair.”** DOI `10.1109/TSE.2011.104`. Abstract/official record. Original automated generate-and-validate repair using test behavior. [Publisher record](https://www.computer.org/csdl/journal/ts/2012/01/tts2012010054/13rRUwInvom)

<a id="l-s50"></a>
- **L-S50 — Zichao Qi, Fan Long, Sara Achour and Martin Rinard (2015), “An Analysis of Patch Plausibility and Correctness for Generate-And-Validate Patch Generation Systems.”** MIT `MIT-CSAIL-TR-2015-003`. Abstract and author repository record. Independent reanalysis distinguishes reported repairs, the actual oracle, and functionality deletion. [MIT report](https://dspace.mit.edu/entities/publication/af99ba00-01ab-41c6-8f7a-57486264ef5a)

<a id="l-s51"></a>
- **L-S51 — Edward K. Smith, Earl Barr, Claire Le Goues and Yuriy Brun (2015), “Is the Cure Worse Than the Disease? Overfitting in Automated Program Repair.”** DOI `10.1145/2786805.2786825`. Full text, §§3–5. Separate generated-patch training and evaluation tests and observe held-out regressions. [Author copy](https://clairelegoues.com/assets/papers/SmithOverfitting2015.pdf)

<a id="l-s52"></a>
- **L-S52 — Defense Advanced Research Projects Agency (2016 event, archived official record), “Cyber Grand Challenge.”** DARPA program record and MIT Lincoln Laboratory corpus description. Official records document competition context and corpus provenance. [DARPA program](https://www.darpa.mil/research/programs/cyber-grand-challenge) [Archive overview](https://archive.ll.mit.edu/cgc/cgc-corpus/about/)

<a id="l-s53"></a>
- **L-S53 — Aurelien Delaitre, Bertrand Stivalet, Paul E. Black, Vadim Okun, Athos Ribeiro and Terry S. Cohen (2018), “SATE V Report: Ten Years of Static Analysis Tool Expositions.”** DOI `10.6028/NIST.SP.500-326`. Full text, abstract, methodology and assessment. Discusses noise, weakness coverage and assessment limits. [NIST report](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.500-326.pdf)

<a id="l-s54"></a>
- **L-S54 — Paul E. Black, Barbara Guttman and Vadim Okun (2021), “Guidelines on Minimum Standards for Developer Verification of Software.”** DOI `10.6028/NIST.IR.8397`. Official abstract and full text, recommendations. Eleven complementary practices under the stated objective. [NIST publication](https://csrc.nist.gov/pubs/ir/8397/final)

<a id="l-s55"></a>
- **L-S55 — James P. Anderson (1972), “Computer Security Technology Planning Study, Volume II.”** U.S. Air Force report `ESD-TR-73-51`, with 1973 report issue. Full text, §4.1.1. States tamper resistance, constant invocation and analyzability of the reference validation mechanism. [Archived primary report](https://seclab.cs.ucdavis.edu/projects/history/papers/ande72.pdf)

<a id="l-s56"></a>
- **L-S56 — Dirk Beyer, Po-Chun Chien, Bo-Yuan Huang, Nian-Ze Lee and Thomas Lemberger (2026), “A Case Study in Firmware Verification: Applying Formal Methods to Intel TDX Module.”** DOI `10.1007/978-3-032-22749-2_3`. Full text, §§1, 3 and 5–6. Defines hardware abstraction and harness contributions, comparative verification runs and effort. [Paper](https://link.springer.com/chapter/10.1007/978-3-032-22749-2_3)
