from pydantic import BaseModel, Field, ConfigDict


class FundValue(BaseModel):
    """Represents the value of a fund returned by Morningstar."""
    performanceID: str
    securityID: str
    isin: str | None = None
    exchange: str | None = None
    exchangeName: str | None = None
    ticker: str | None = None
    investmentType: str
    name: str
    shortName: str | None = None
    hasReport: bool
    isPrimaryListing: bool
    exchangeCountry: str | None = None
    fundServCodes: list[str] | None = None
    baseCurrency: str | None = None


class FundListItem(BaseModel):
    """Represents an item in the fund list returned by Morningstar."""
    type: str = Field(description="Type of result, e.g. security")
    score: float = Field(description="Morningstar relevance score")
    value: FundValue


class FundName(BaseModel):
    """Represents the name and identifiers of a fund returned by Morningstar."""
    fund_name: str
    fund_code: str
    fund_isin: str

class FundNAV(BaseModel):
    """Represents the NAV and total return of a fund on a specific date."""
    nav: float
    totalReturn: float
    date: str





class AllocationDetail(BaseModel):
    netAllocation: str | None = None
    shortAllocation: str | None = None
    longAllocation: str | None = None
    longAllocationIndex: str | None = None
    longAllocationCategory: str | None = None
    targetAllocation: str | None = None


class DualViewTotal(BaseModel):
    longVal: float
    shortVal: float
    netVal: float


class DualViewData(BaseModel):
    performanceId: str

    # Market values
    marketValueStockLong: str | None = None
    marketValueStockShort: str | None = None
    marketValueStockNet: str | None = None

    marketValueBondLong: str | None = None
    marketValueBondShort: str | None = None
    marketValueBondNet: str | None = None

    marketValueCashLong: str | None = None
    marketValueCashShort: str | None = None
    marketValueCashNet: str | None = None

    marketValueDerivativeLong: str | None = None
    marketValueDerivativeShort: str | None = None
    marketValueDerivativeNet: str | None = None

    marketValueFundLong: str | None = None
    marketValueFundShort: str | None = None
    marketValueFundNet: str | None = None

    marketValueOtherLong: str | None = None
    marketValueOtherShort: str | None = None
    marketValueOtherNet: str | None = None

    # Economic exposures
    economicExposureCurrencyLong: str | None = None
    economicExposureCurrencyShort: str | None = None
    economicExposureCurrencyNet: str | None = None

    economicExposureFixedIncomeLong: str | None = None
    economicExposureFixedIncomeShort: str | None = None
    economicExposureFixedIncomeNet: str | None = None

    economicExposureEquityLong: str | None = None
    economicExposureEquityShort: str | None = None
    economicExposureEquityNet: str | None = None

    economicExposureOtherLong: str | None = None
    economicExposureOtherShort: str | None = None
    economicExposureOtherNet: str | None = None

    # Dates
    marketValueAsOf: str | None = None
    economicExposureAsOf: str | None = None
    dualViewAsOf: str | None = None

    # Totals
    marketValueTotal: DualViewTotal | None = None
    economicExposureTotal: DualViewTotal | None = None


class FundAllocationMapResponse(BaseModel):
    model_config = ConfigDict(extra="allow")

    # General information
    assetType: str | None = None
    fundName: str | None = None
    categoryName: str | None = None
    indexName: str | None = None
    countryCode: str | None = None
    securityType: str | None = None

    # Portfolio dates
    portfolioDate: str | None = None
    portfolioDateCategory: str | None = None
    portfolioDateIndex: str | None = None
    portfolioDateGlobal: str | None = None
    portfolioDateCategoryGlobal: str | None = None
    portfolioDateIndexGlobal: str | None = None

    # Asset allocation
    allocationMap: dict[str, AllocationDetail] | None = None
    globalAllocationMap: dict[str, AllocationDetail] | None = None

    # Additional information
    japanAssetAllocation: dict | None = None
    targetDate: str | None = None
    hasRegionalAssetAlloc: bool | None = None

    # Dual view
    dualViewData: DualViewData | None = None

class FundAllocationWeightingResponse(BaseModel):

    model_config = ConfigDict(extra="allow")

    portfolioDate: str | None = None
    masterPortfolioId: str | None = None
    largeValue: str | None = None
    largeBlend: str | None = None
    largeGrowth: str | None = None
    middleValue: str | None = None
    middleBlend: str | None = None
    middleGrowth: str | None = None
    smallValue: str | None = None
    smallBlend: str | None = None
    smallGrowth: str | None = None

class FundAnalystRatingResponse(BaseModel):
    model_config = ConfigDict(extra="allow")

    rating: str | None = None
    medalistRating: str | None = None
    medalistRatingLabel: str | None = None
    shareClassCount: int | None = None
    percent: float | None = None
    noPremiumChinaFund: bool | None = None


class AnalystRatingFund(BaseModel):
     rating: str | None = None
     medalistRating: str | None = None
     medalistRatingLabel: str | None = None
     disclosureCodes: str | None = None
     calendarYearFlow: int | None = None
     netAsset: int | None = None
     epUsedFor3YearReturn: float | None = None
     trailing3YearReturn: float | None = None
     trailing3YearReturnRank: float | None = None
     fundShareClassId: str | None = None
     name: str | None = None
     returnEndDate: str | None = None
     fundId: str | None = None
     secId: str | None = None
     securityType: str | None = None

class FundAnalystRatingTopFundsResponse(BaseModel):
    model_config = ConfigDict(extra="allow")

    userType: str | None = None
    analystRatingFundList: list[AnalystRatingFund] | None = None
    footerFundFlowDate: str | None = None
    footerReturnDate: str | None = None
    currency: str | None = None
    noPremiumChinaFund: bool | None = None


class FundAnalystRatingUpDownResponse(BaseModel):
    model_config = ConfigDict(extra="allow")
    topAnalystRatingUpDownList: list | None = None
    userType: str | None = None
    currency: str | None = None
    securityType: str | None = None
    name: str | None = None
    secId: str | None = None
    noPremiumChinaFund: bool | None = None

class FundCarbonMetricsResponse(BaseModel):
    	
    topAnalystRatingUpDownList: list | None = None
    userType: str | None = None
    currency: str | None = None
    securityType: str | None = None
    name: str | None = None
    secId: str | None = None
    noPremiumChinaFund: bool | None = None
    carbonPortfolioCoveragePct: float | None = None
    carbonRiskScore: float | None = None
    carbonRiskScoreCategoryAverage: float | None = None
    carbonRiskScoreCategoryHigh: float | None = None
    carbonRiskScoreCategoryLow: float | None = None
    carbonRiskScoreCategoryAverageDate: str | None = None
    carbonRiskScoreCategoryRankPct: float | None = None
    carbonRiskScoreDate: str | None = None
    categoryDate: str | None = None
    categoryName: str | None = None
    fossilFuelInvolvementPctCategoryAverage: float | None = None
    fossilFuelInvolvementPct: float | None = None
    fossilFuelInvolvementPctCategoryHigh: float | None = None
    fossilFuelInvolvementPctCategoryLow: float | None = None
    isLowCarbon: bool | None = None
    fossilFuelPercentageOfPortfolioCovered: float | None = None
    portfolioCarbonRiskScore: float | None = None
    carbonRiskPercentageOfPortfolioCovered: float | None = None
    isDesignatedLowCarbon: bool | None = None


class CostItem(BaseModel):
    model_config = ConfigDict(extra="allow")
    year: int | None = None
    endNetAsset: float | None = None
    purchase: float | None = None
    ongoing: float | None = None
    redemption: float | None = None
    total: float | None = None
    purchasePer: float | None = None
    ongoingPer: float | None = None
    redemptionPer: float | None = None
    totalPer: float | None = None

class FundCostIllustrationResponse(BaseModel):
    model_config = ConfigDict(extra="allow")
    prospectusDate: str | None = None
    expectedReturn: float | None = None
    initial: float | None = None
    mer: float | None = None
    symbol: str | None = None
    fundExpensesRatio: float | None = None
    totalCostReportingEffectiveDate: str | None = None
    priceTemplate: str | None = None
    baseCurrencyId: str | None = None
    costItems: list[CostItem] | None = None


class FundCostProjectionResponse(BaseModel):

    model_config = ConfigDict(extra="allow")
    initialInvestment: float | None = None
    yearsToCalculate: int | None = None
    growthRatePercent: float | None = None
    returnExcludingFeeAmount: float | None = None
    returnIncludingFeeAmount: float | None = None
    returnFeeReductionAmount: float | None = None
    reducedRateOfReturn: float | None = None
    currency: str | None = None
    ongoingCostsOtherCosts: float | None = None
    incidentalCostsPerformanceFee: float | None = None
    newReturnExcludingFeeAmount: float | None = None
    domicileCountryId: str | None = None
    priceTemplate: str | None = None
    fundSubType: str | None = None

class CouponRange(BaseModel):

    model_config = ConfigDict(extra="allow")
    portfolioDate: str | None = None
    name: str | None = None
    coupon0: float | None = None
    coupon0To2: float | None = None
    coupon2To4: float | None = None
    coupon4To6: float | None = None
    coupon6To8: float | None = None
    coupon8To10: float | None = None
    couponMoreThan10: float | None = None


class FundCouponRangeResponse(BaseModel):
    model_config = ConfigDict(extra="allow")
    fundCouponRange: CouponRange | None = None
    categoryCouponRange: CouponRange | None = None
    benchmarkCouponRange: CouponRange | None = None
    morningstarIndexCouponRange: CouponRange | None = None


class CreditQuality(BaseModel):
    model_config = ConfigDict(extra="allow")
    creditQualityDate: str | None = None
    creditQualityAAA: str | None = None
    creditQualityAA: str | None = None
    creditQualityA: str | None = None
    creditQualityBBB: str | None = None
    creditQualityBB: str | None = None
    creditQualityB: str | None = None
    creditQualityBelowB: str | None = None
    creditQualityNotRated: str | None = None

class FundCreditQualityResponse(BaseModel):
    model_config = ConfigDict(extra="allow")
    fundName: str | None = None
    categoryName: str | None = None
    indexName: str | None = None
    fund: CreditQuality | None = None
    category: CreditQuality | None = None
    index: CreditQuality | None = None


class FundDistribution(BaseModel):

    model_config = ConfigDict(extra="allow")
    distributionDate: str | None = None
    distributionNav: float | None = None
    income: float | None = None
    capGainShortTerm: float | None = None
    capGainLongTerm: float | None = None
    returnOfCapital: float | None = None
    total: float | None = None
    interestIncome: float | None = None
    foreignIncome: float | None = None
    capitalGains: float | None = None
    canadianDividend: float | None = None


class FundDistributionResponse(BaseModel):

    model_config = ConfigDict(extra="allow")
    distribution: list[FundDistribution] | None = None
    baseCurrencyId: str | None = None
    template: str | None = None

class EquityStyle(BaseModel):
    model_config = ConfigDict(extra="allow")
    prospectiveEarningsYield: float | None = None
    prospectiveBookValueYield: float | None = None
    prospectiveRevenueYield: float | None = None
    prospectiveCashFlowYield: float | None = None
    prospectiveDividendYield: float | None = None
    forecasted5YearEarningsGrowth: float | None = None
    forecastedEarningsGrowth: float | None = None
    forecastedBookValueGrowth: float | None = None
    forecastedRevenueGrowth: float | None = None
    forecastedCashFlowGrowth: float | None = None
    portfolioDate: str | None = None
    name: str | None = None
    secId: str | None = None
    currencyId: str | None = None

class FundEquityStyleResponse(BaseModel):

    model_config = ConfigDict(extra="allow")
    portfolioDate: str | None = None
    assetType: str | None = None
    fund: EquityStyle | None = None
    categoryAverage: EquityStyle | None = None
    indexAverage: EquityStyle | None = None

class EquityStyleBoxHistory(BaseModel):

    model_config = ConfigDict(extra="allow")
    year: int | None = None
    portfolioDate: str | None = None
    style: int | None = None
    percentage: float | None = None
    relativeVolatility: float | None = None
    categoryName: str | None = None

class FundEquityStyleBoxHistoryResponse(BaseModel):
    model_config = ConfigDict(extra="allow")
    history: list[EquityStyleBoxHistory] | None = None
    secId: str | None = None
    masterPortfolioId: str | None = None
    asOfDate: str | None = None


class EsgData(BaseModel):
    model_config = ConfigDict(extra="allow")
    sociallyResponsibleFund : str | None = None
    ethicalIssueStrategyFocus: str | None = None
    portfolioDate: str | None = None
    portfolioDateSustainabilityRating: str | None = None
    fundESGScore: float | None = None
    percentAUMCoveredESG: float | None = None
    fundSustainabilityScore: float | None = None
    percentAUMCoveredControversy: float | None = None
    categoryRankDate: str | None = None
    sustainabilityFundQuintile: float | None = None
    sustainabilityPercentCategoryRank: float | None = None
    sustainabilityMandate: str | None = None
    secId: str | None = None
    performanceId: str | None = None
    tradingSymbol: str | None = None
    iSIN: str | None = None
    fundId: str | None = None
    masterPortfolioId: str | None = None
    categoryId: str | None = None
    name: str | None = None
    controversyDeduction: float | None = None
    categoryName: str | None = None
    globalCategoryName: str | None = None
    fundHistoryAvgSustainabilityScore: float | None = None
    historicalSustainabilityScoreGlobalCategoryAverage: float | None = None
    currentSustainabilityScoreGlobalCategoryAverage: float | None = None
    numberofFundsAnalyzedinCategorySustainability: float | None = None
    HistoryAvgSustainabilityPercentCategoryRank: float | None = None
    sustainabilityRatingCorporateContributionPercent: float | None = None
    sustainabilityRatingSovereignContributionPercent: float | None = None
    portfolioSovereignsustainabilityscore: float | None = None
    historicalSovereignSustainabilityScore: float | None = None
    historicalSovereignSustainabilityCategoryAverage: float | None = None
    sovereignSustainabilityRatingPercentOfEligiblePortfolioCovered: float | None = None
    sustainabilityMandateSurveyed: str | None = None


class EsgScoreCalculation(BaseModel):
    model_config = ConfigDict(extra="allow")
    basedPercentAUM: float | None = None
    portfolioESGScore: float | None = None
    portfolioESGScoreCategory: float | None = None
    controversyScore: float | None = None
    controversyScoreCategory: float | None = None
    sustainabilityScore: float | None = None
    sustainabilityScoreCategory: float | None = None
    environmentalScore: float | None = None
    environmentalScoreCategory: float | None = None
    socialScore: float | None = None
    socialScoreCategory: float | None = None
    governanceScore: float | None = None
    governanceScoreCategory: float | None = None
    portfolioDate: str | None = None
    portfolioSustainabilityScore: float | None = None
    portfolioEnvironmentalRiskScore: float | None = None
    portfolioSocialRiskScore: float | None = None
    portfolioGovernanceRiskScore: float | None = None
    portfolioUnallocatedEsgRiskScore: float | None = None
    percentAUMCoveredControversy: float | None = None
    esgFundQuintile: float | None = None
    esgPercentCategoryRank: float | None = None
    controversyFundQuintile: float | None = None
    controversyPercentCategoryRank: float | None = None
    ePercentCategoryRank: float | None = None
    sPercentCategoryRank: float | None = None
    gPercentCategoryRank: float | None = None
    categoryRankDate: str | None = None
    historicalSustainabilityScoreGlobalCategoryAverage: float | None = None
    currentSustainabilityScoreGlobalCategoryAverage: float | None = None
    HistoryAvgSustainabilityPercentCategoryRank: float | None = None
    numberofFundsAnalyzedinCategorySustainability: float | None = None

class SustainabilityIntentionality(BaseModel):
    model_config = ConfigDict(extra="allow")
    investmentId: str | None = None
    eSGIncorporation: str | None = None
    eSGEngagement: str | None = None
    genderDiversity: str | None = None
    lowCarbonFossilFuelFree: str | None = None
    communityDevelopment: str | None = None
    environmental: str | None = None
    otherImpactThemes: str | None = None
    renewableEnergy: str | None = None
    waterFocused: str | None = None
    generalEnvironmentalSector: str | None = None
    sustainableInvestmentOverall: str | None = None
    eSGFundOverall: str | None = None
    impactFundOverall: str | None = None
    environmentalSectorOverall: str | None = None
    createdOn: str | None = None
    lastUpdateDate: str | None = None
    usesNormsBasedScreening: str | None = None
    excludesAbortionStemCells: str | None = None
    excludesAdultEntertainment: str | None = None
    excludesAlcohol: str | None = None
    excludesAnimalTesting: str | None = None
    excludesControversialWeapons: str | None = None
    excludesFurSpecialtyLeather: str | None = None
    excludesGambling: str | None = None
    excludesGMOs: str | None = None
    excludesMilitaryContracting: str | None = None
    excludesNuclear: str | None = None
    excludesPalmOil: str | None = None
    excludesPesticides: str | None = None
    excludesSmallArms: str | None = None
    excludesThermalCoal: str | None = None
    excludesTobacco: str | None = None
    excludesOther: str | None = None
    employsExclusionsOverall: str | None = None

class FundEsgDataResponse(BaseModel):
    model_config = ConfigDict(extra="allow")
    userType: str
    esgData: EsgData
    esgScoreCalculation: EsgScoreCalculation
    esgHoldingsAnalyst: str
    esgScoreDistribution: str
    esgLevelDistribution: str
    sustainabilityIntentionality: SustainabilityIntentionality


class Carbon(BaseModel):
    model_config = ConfigDict(extra="allow")
    carbonPortfolioCoveragePct: str | None = None
    carbonRiskScore: str | None = None
    carbonRiskScoreCategoryAverage: str | None = None
    carbonRiskScoreCategoryHigh: str | None = None
    carbonRiskScoreCategoryLow: str | None = None
    carbonRiskScoreCategoryAverageDate: str | None = None
    carbonRiskScoreCategoryRankPct: str | None = None
    carbonRiskScoreDate: str | None = None
    categoryDate: str | None = None
    categoryName: str | None = None
    fossilFuelInvolvementPctCategoryAverage: str | None = None
    fossilFuelInvolvementPct: str | None = None
    fossilFuelInvolvementPctCategoryHigh: str | None = None
    fossilFuelInvolvementPctCategoryLow: str | None = None
    isLowCarbon: str | None = None
    fossilFuelPercentageOfPortfolioCovered: str | None = None
    portfolioCarbonRiskScore: str | None = None
    carbonRiskPercentageOfPortfolioCovered: str | None = None
    isDesignatedLowCarbon: str | None = None

class FundEsgRiskResponse(BaseModel):
    model_config = ConfigDict(extra="allow")
    sustainabilityFundQuintile: int
    fundHistoryAvgSustainabilityScore: float
    fundSustainabilityScore: float
    historicalSustainabilityScoreGlobalCategoryAverage: float
    historicalSovereignSustainabilityScore: float | None = None
    portfolioSovereignSustainabilityScore: float | None = None
    historicalSovereignSustainabilityCategoryAverage: float
    percentAUMCoveredESG: float
    sovereignSustainabilityRatingPercentOfEligiblePortfolioCovered: float | None = None
    globalCategoryName: str
    categoryRankDate: str
    portfolioDateSustainabilityRating: str
    categoryId: str
    portfolioDate: str
    carbon: Carbon


class HistoricalRange(BaseModel):
    year: str
    min: float
    max: float

class UniqueFactor(BaseModel):
    model_config = ConfigDict(extra="allow")
    categoryAvg: float
    indexAvg: float
    percentile: float
    historicRange: list[HistoricalRange]

class Factor(BaseModel):
    model_config = ConfigDict(extra="allow")
    style: UniqueFactor
    yield_: UniqueFactor = Field(alias="yield")
    quality: UniqueFactor
    momentum: UniqueFactor
    volatility: UniqueFactor
    liquidity: UniqueFactor
    carry: UniqueFactor
    size: UniqueFactor


class FundFactorProfileResponse(BaseModel):
    model_config = ConfigDict(extra="allow")
    secId: str
    name: str
    categoryId: str
    categoryName: str
    indexId: str
    indexName: str
    indexEffectiveDate: str
    categoryEffectiveDate: str
    ticker: str
    id: str
    effectiveDate: str
    endDate: str
    factors: Factor


class FundFeeLevelResponse(BaseModel):

    model_config = ConfigDict(extra="allow")
    morningstarFeeLevelRankDate: str | None = None
    morningstarFeeLevelGroup: str | None = None
    name: str | None = None
    morningstarFeeLevel: int | None = None
    morningstarFeeLevelPercentileRank: int | None = None
    morningstarFeeLevelGroupSize: int | None = None
    median: float | None = None
    morningstarFeeLevelGroupStartingDistribution: float | None = None
    morningstarFeeLevelGroup1stBreakpointDistribution: float | None = None
    morningstarFeeLevelGroup2ndBreakpointDistribution: float | None = None
    morningstarFeeLevelGroup3rdBreakpointDistribution: float | None = None
    morningstarFeeLevelGroup4thBreakpointDistribution: float | None = None
    morningstarFeeLevelGroupEndBreakpointDistribution: float | None = None
    fundFee: float | None = None
    reportDate: str | None = None
    peerMedian: float | None = None
    fundIndex: str | None = None
    prospectusExpenseRatio: float | None = None
    adjustedProspectusExpenseRatio: float | None = None
    icrFund: float | None = None
    priceTemplate: str | None = None
    morningstarTotalCostRatioPDS: float | None = None
    domicileCountryId: str | None = None
    ongoingCostsOtherCosts: float | None = None
    ongoingCostChargeDate: str | None = None
    fundSubType: str | None = None
    PRIIPSKIDOngoingCostsOtherCosts: float | None = None
    PRIIPSKIDOngoingCostsOtherCostsDate: str | None = None


class Mifid(BaseModel):

    model_config = ConfigDict(extra="allow")
    SummaryRiskIndicator: int | None = None
    SummaryRiskIndicatorDate: str | None = None
    PerformanceFeeEstimated: float | None = None
    PerformanceFeeEstimatedDate: str | None = None
    TransactionFeeActual: float | None = None
    TransactionFeeActualDate: str | None = None
    TransactionFeeEstimated: float | None = None
    TransactionFeeEstimatedDate: str | None = None
    PerformanceFeeActual: float | None = None
    PerformanceFeeActualDate: str | None = None
    OngoingCostEstimated: float | None = None
    OngoingCostEstimatedDate: str | None = None
    OngoingCostActual: float | None = None
    OngoingCostActualDate: str | None = None
    ManagementFeeExDistFeeActual: float | None = None
    ManagementFeeExDistFeeActualDate: str | None = None
    ManagementFeeExDistFeeEstimate: float | None = None
    ManagementFeeExDistFeeEstimateDate: str | None = None
    InvestorTypeRetail: str | None = None
    InvestorTypeProfessional: str | None = None
    InvestorTypeEligibleCounterparty: str | None = None
    ExpertiseBasic: str | None = None
    ExpertiseInformed: str | None = None
    ExpertiseAdvanced: str | None = None
    DistributionExecutionOnly: str | None = None
    DistributionInvestmentAdvice: str | None = None
    DistributionPortfolioManagement: str | None = None
    DistExecAppTestNonAdv: str | None = None
    CapitalLossNone: str | None = None
    CapitalLossLimited: str | None = None
    CapitalLossNoGuarantee: str | None = None
    CapitalLossBeyondInitial: str | None = None
    ReturnProfilePreservation: str | None = None
    ReturnProfileGrowth: str | None = None
    ReturnProfileIncome: str | None = None
    ReturnProfileHedging: str | None = None
    ReturnProfileOptionOrLeveraged: str | None = None
    ReturnProfileOther: str | None = None
    LeverageProduct: str | None = None
    ComplexProduct: str | None = None
    MIFIDInstrumentType: str | None = None
    ExpertiseExpertInvestorGermany: str | None = None
    RecommendedHoldingPeriod: str | None = None
    EMTValueAssessmentReviewDateUK: str | None = None
    EMTFurtherInformationOnValueForMoneyUK: str | None = None
    EMTEffectiveDate: str | None = None
    EMTDataReportingValueForMoneyUK: bool | None = None
    EMTIsAssessmentOfValueRequiredUnderCOLLUK: bool | None = None
    EMTOtherReviewRelatedToValueAndOrChangesCodeUK: str | None = None
    EMTValueAssessmentReviewNextDateUK: str | None = None
    EMTValueAssessmentReviewNextDateUK: str | None = None

class CollectedSRRI(BaseModel):
    model_config = ConfigDict(extra="allow")
    Date: str | None = None
    Rank: int | None = None

class KID(BaseModel):
    model_config = ConfigDict(extra="allow")
    SRI: int | None = None

class FundFeeMifidResponse(BaseModel):
    model_config = ConfigDict(extra="allow")
    dbgtime: str | None = None
    Id: str | None = None
    Name: str | None = None
    Mifid: Mifid
    CollectedSRRI: CollectedSRRI
    Kid: KID = Field(alias="KID")


class FinancialMetric(BaseModel):
    model_config = ConfigDict(extra="allow")
    masterPortfolioId: str | None = None
    portfolioDate: str | None = None
    wideMoatPercentage: str | None = None
    narrowMoatPercentage: str | None = None
    noMoatPercentage: str | None = None
    financialHealthGradeType: str | None = None
    profitabilityGradeType: str | None = None
    growthGradeType: str | None = None
    roic: str | None = None
    cashReturn: str | None = None
    freeCashFlowYield: str | None = None
    debtToCapital: str | None = None
    securityName: str | None = None


class FundFinancialMetricsResponse(BaseModel):
    model_config = ConfigDict(extra="allow")
    userType: str | None = None
    fund: FinancialMetric | None = None
    category: FinancialMetric | None = None
    index: FinancialMetric | None = None


class FixedIncomeStyle(BaseModel):
    model_config = ConfigDict(extra="allow")
    secId: str | None = None
    secName: str | None = None
    portfolioDate: str | None = None
    avgEffectiveDuration: float | None = None
    modifiedDuration: float | None = None
    avgEffectiveMaturity: float | None = None
    avgCreditQualityName: str | None = None
    surveyedAverageSurveyedCreditRating: str | None = None
    calculatedAverageCreditRating: str | None = None
    avgCreditQualityDate: str | None = None
    avgCoupon: float | None = None
    avgPrice: float | None = None
    yieldToMaturity: float | None = None

class FixedIncomeStyleResponse(BaseModel):
    model_config = ConfigDict(extra="allow")
    isCan: bool | None = None
    portfolioDate: str | None = None
    assetType: str | None = None
    fixedIncStyleBox: str | None = None
    fund: FixedIncomeStyle | None = None
    categoryAverage: FixedIncomeStyle | None = None