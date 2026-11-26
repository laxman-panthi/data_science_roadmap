# Classiﬁcation methods applied to credit scoring: A systematic

> Reconstructed from `Louzada_ClassificationMethodsAppliedToCreditScoring.pdf` using `doc-to-source`.

---

## Classification methods applied to credit scoring: A systematic

## review and overall comparison

Francisco Louzadaa Anderson Arab Guilherme B. Fernandesc a Department of Applied Mathematics & Statistics, University of S˜ao Paulo, S˜ao Carlos, Brazil b Department of Statistics, Federal University of S˜ao Carlos, S˜ao Carlos, Brazil c P&D e Inovation in Analytics, Serasa-Experian, S˜ao Paulo, Brazil

### Abstract

The need for controlling and effectively managing credit risk has led financial institutions to excel in improving techniques designed for this purpose, resulting in the development of various quantitative models by financial institutions and consulting companies. Hence, the growing number of academic studies about credit scoring shows a variety of classifi- cation methods applied to discriminate good and bad borrowers. This paper, therefore, aims to present a systematic literature review relating theory and application of binary classification techniques for credit scoring financial analysis. The general results show the use and importance of the main techniques for credit rating, as well as some of the scientific paradigm changes throughout the years. Keywords: Credit Scoring, Binary Classification Techniques, Literature Review, Basel Accords.

### 1. Introduction

The need for credit analysis was born in the beginnings of commerce in conjunction with the borrowing and lending of money, and the purchasing authorisation to pay any debt in future. However, the modern concepts and ideas of credit scoring analysis emerged about 70 years ago with Durand (1941). Since then, traders have begun to gather infor- mation on the applicants for credit and catalog them to decide between lend or not certain amount of money (Banasik et al., 1999; Marron, 2007; Louzada et al., 2012b). According to Thomas et al. (2002) credit scoring is ”a set of decision models and their underlying techniques that aid credit lenders in the granting of credit”. A broader definition is considered in the present work: credit scoring is a numerical expression based on a level analysis of customer credit worthiness, a helpful tool for assessment and prevention of default risk, an important method in credit risk evaluation, and an active research area in financial risk management. Preprint submitted to Elsevier February 8, 2016

## arXiv:1602.02137v1  [stat.AP]  5 Feb 2016

At the same time, the modern statistical and data mining techniques have given a significant contribution to the field of information science and are capable of building models to measure the risk level of a single customer conditioned to his characteristics, and then classify him as a good or a bad payer according to his risk level. Thus, the main idea of credit scoring models is to identify the features that influence the payment or the non-payment behaviour of the costumer as well as his default risk, occurring the classification into two distinct groups characterised by the decision on the acceptance or rejection of the credit application (Han et al., 2006). Since the Basel Committee on Banking Supervision released the Basel Accords, spe- cially the second accord from 2004, the use of credit scoring has grown considerably, not only for credit granting decisions but also for risk management purposes. The internal rating based approaches allows the institutions to use internal ratings to determine the risk parameters and therefore, to calculate the economic capital of a portfolio Basel III, released in 2013, renders more accurate calculations of default risk, especially in the con- sideration of external rating agencies, which should have periodic, rigorous and formal comments that are independent of the business lines under review and that reevaluates its methodologies and models and any significant changes made to them (Rohit et al., 2013; RBNZ, 2013). Hence, the need for an effective risk management has meant that financial institutions began to seek a continuous improvement of the techniques used for credit analysis, a fact that resulted in the development and application of numerous quantitative models in this scenario. However, the chosen technique is often related to the subjectivity of the analyst or state of the art methods. There are also other properties that usually differ, such as the number of datasets applied to verify the quality of performance capability or even other validation and misclassification cost procedures. These are natural events, since credit scoring has been widely used in different fields, including propositions of new methods or comparisons between different techniques used for prediction purposes and classification. A remarkable, large and essential literature review was presented in the paper by Hand and Henley (1997), which discuss important issues of classification methods applied to credit scoring. Other literature reviews were also conducted but only focused on some types of classification methods and discussion of the methodologies, namely Xu et al. (2009), Shi (2010), Lahsasna et al. (2010a) and Nurlybayeva and Balakayeva (2013). Also, Garcia et al. (2014) performed a systematic literature review, but limiting the study to papers published between 2000 and 2013, these authors provided a short experimental framework comparing only four credit scoring methods. Lessmann et al. (2015) in their review considered 50 papers published between 2000 and 2014 and provided a comparison of several classifications methods in credit scoring. However, it is known that there are several different methods that may be applied for binary classification and they may be encompassed by their general methodological nature and can be seem as modifications of others usual existing methods. For instance, linear discriminant analysis has the same general methodological nature of quadratic discriminant analysis. In this sense, even

though Lessmann et al. (2015) considered several classification methods they did not consider general methodologies as genetic and fuzzy methods. This paper, therefore, we aim to present a more general systematic literature review over the application of binary classification techniques for credit scoring, which features a better understanding of the practical applications of credit rating and its changes over time. In the present literature review, we aim to cover more than 20 years of researching (1992-2015) including 187 papers, more than any literature review already carried out so far, completely covering this partially documented period in different papers. Further- more, we present a primary experimental simulation study under nine general methodolo- gies, namely, neural networks, support vector machine, linear regression, decision trees, logistic regression, fuzzy logic, genetic programming, discriminant analysis and Bayesian networks, considering balanced and unbalanced databases based on three retail credit scoring datasets. We intent to summarise researching findings and obtain useful guidance for researchers interested in applying binary classification techniques for credit scoring. The remainder of this paper is structured as follows. In Section 2 we present the con- ceptual classification scheme for the systematic literature review, displaying some impor- tant practical aspects of the credit scoring techniques. The main credit scoring techniques are briefly presented in Section 3. In Section 4 we present the results of the systematic review under the eligible reviewed papers, as well as the systematic review over four dif- ferent time periods based on a historical economic context. In Section 5 we compare all presented methods on a replication based study. Final comments in Section 6 end the paper.

### 2. Survey methodology

Systematic review, also known as systematic review, is an adequate alternative for identifying and classifying key scientific contributions to a field on a systematic, qualitative and quantitative description of the content in the literature. Interested readers can refer to Hachicha and Ghorbel (2012) for more details on systematic literature review. It consists on an observational research method used to systematically evaluate the content of a recorded communication (Kolbe and Brunette, 1991). Overall, the procedure for conducting a systematic review is based on the definition of sources and procedures for the search of papers to be analysed, as well as on the definition of instrumental categories for the classification of the selected papers, here based on four categories to understand the historical application of the credit scoring techniques: year of publication, title of the journal where the paper was published, name of the co-authors, and conceptual scheme based on 12 questions to be answered under each published paper. For this purpose, there is a need for defining the criteria to select credit scoring papers in the research scope. Thus, two selection criteria are used in this paper to select papers related to the credit scoring area to be included in the study:

- The study is limited to the published literature available on the following databases:

Sciencedirect, Engineering Information, Reaxys and Scopus, covering 20,500 titles from 5,000 publishers worldwide.

- The systematic review restricts the study eligibility to journal papers in English,

especially considering ’credit scoring’ as a keyword related to ’machine learning’, ’data mining’, ’classification’ or ’statistic’ topics. Other publication forms such as unpublished working papers, master and doctoral dissertations, books, conference in proceedings, white papers and others are not included in the review. The survey horizon covers a period of almost two decades: from January 1992 to December 2015. Figure 1: Procedure of the systematic review review. The papers were selected according to the procedure shown in Figure 1. From 437 papers eligible as potentially related to credit scoring, 250 were discarded due to not meeting the second selection criterion. The 187 papers included in the study were sub- jected to the systematic review, according to 12 questions on the conceptual scenario over the techniques: What is the main objective of the paper? What is the type of the main classification method? Which type the datasets used? Which is the type of the explanatory variables? Does the paper perform variable selection methods? Was missing values imputation performed? What is the number of datasets used in the paper? Was performed exhaustive simulation study? What is the type of validation of the approach? What is the type of misclassification cost criterion? Does the paper use the Australian or the German datasets? Which is the principal classification method used in comparison study? The 12 questions and possible answers are shown in Table A.1 in the Appendix.

2.1. The main objective of the papers

Although a series of papers is focused on the same area, they have different specific ob- jectives. One can separate them in general similar aims. In the present work, we consider seven types of main objectives: proposing a new method for rating, comparing traditional techniques, conceptual discussions, feature selection, literature review, performance mea- sures studies and, at last, other issues. Conceptual discussions account for papers that deal with problems or details of the credit rating analysis. In other issues, were included papers that presented low frequency objectives. In the proposition of new methods, Lee et al. (2002) introduce a discriminant neural model to perform credit rating, Gestel et al. (2006) propose a support vector machine model within a Bayesian evidence framework. Hoffmann et al. (2007) propose a boosted genetic fuzzy model, Hsieh and Hung (2010) using a combined method that covers neural networks, support vector machine and bayesian networks. Shi (2010) performed a systematic literature review that covers multiple criteria linear programming models applied to credit scoring from 1969 to 2010. Other literature reviews were performed by Hand and Henley (1997); Gemela (2001); Xu et al. (2009); Shi (2010); Lahsasna et al. (2010a); Van Gool et al. (2012). Among the papers that perform a conceptual discussion, Bardos (1998) presents tools used by the Banque de France, Banasik et al. (1999) discusses how hazard models could be considered in order to investigate when the borrowers will default, Hand (2001a) discusses the applications and challenges in credit scoring analysis. Martens et al. (2010) performs an application in credit scoring and discusses how their tool fits into a global Basel II credit risk management system. Other examples about conceptual discussion may be seen in Chen and Huang (2003), Marron (2007) and Thomas (2010). In comparison of traditional techniques, West (2000) compared five neural network model with traditional techniques. The results indicated that neural network can improve the credit scoring accuracy and also that logistic regression is a good alternative to the neural networks. Baesens et al. (2003) performed a comparison involving discriminant analysis, logistic regression, logic programing, support vector machines, neural networks, bayesian networks, decision trees and k-nearest neighbor. The authors concluded that many classification techniques yield performances which are quite competitive with each other. Other important comparisons may be seen in Adams et al. (2001); Hoffmann et al. (2002); Ong et al. (2005); Baesens et al. (2005); Wang et al. (2005); Lee et al. (2006); Huang et al. (2006b); Xiao et al. (2006); Van Gestel et al. (2007); Martens et al. (2007); Hu and Ansell (2007); Tsai (2008); Abdou et al. (2008); Sinha and Zhao (2008); Luo et al. (2009); Finlay (2009); Abdou (2009); Hu and Ansell (2009); Finlay (2010); Wang et al. (2011). Also, Liu and Schumann (2005); Somol et al. (2005); Tsai (2009); Falangis and Glen (2010); Chen and Li (2010); Yu and Li (2011); McDonald et al. (2012); Wang et al. (2012b) handled features selection. Hand and Henley (1997); Gemela (2001); Xu et al. (2009); Shi (2010); Lahsasna et al. (2010a); Van Gool et al. (2012) produced their work in literature review. Yang et al. (2004); Hand (2005a); Lan et al. (2006); Dryver

and Sukkasem (2009) worked in performance measures. There are other papers covering model selection (Ziari et al., 1997), sample impact (Verstraeten and Van Den Poel, 2005), interval credit (Rezac, 2011), segmentation and accuracy (Bijak and Thomas, 2012).

2.2. The main peculiarities of the credit scoring papers

Overall the main classification methods in credit scoring are neural networks (NN) (Ripley, 1996), support vector machine (SVM) (Vapnik, 1998), linear regression (LR) (Hand and Kelly, 2002), decision trees (TREES) (Breiman et al., 1984), logistic regres- sion (LG) (Berkson, 1944), fuzzy logic (FUZZY) (Zadeh, 1965), genetic programming (Koza, 1992), discriminant analysis (DA) (Fisher, 1986), Bayesian networks (BN) (Fried- man et al., 1997), hybrid methods (HYBRID) (Lee et al., 2002), and ensemble methods (COMBINED), such as bagging (Breiman, 1996), boosting (Schapire, 1990), and stacking (Wolpert, 1992). In comparison studies, the principal classification methods involve traditional tech- niques considered by the authors to contrast the predictive capability of their proposed methodologies. However, hybrid and ensemble methods are seldom used in comparison studies because they involve a combination of other traditional methods. The main classification methods in credit scoring are briefly presented in the Section 3 as well as other issues related to credit scoring modeling, such as, types of the datasets used in the papers (public or not public),the use of the so called Australian or German datasets, type of the explanatory variables, feature selection methods, missing values im- putation (Little and Rubin, 2002) number of datasets used, exhaustive simulations, vali- dation approach, such as holdout sample, K-fold, leave one out, trainng/validation/test, misclassification cost criterions, such as Receiver Operating Characteristic (ROC) curve, metrics based on confusion matrix, accuracy (ACC), sensitivity (SEN), specificity (SPE), precision (PRE), false Positive Rate (FPR), and other traditional measures used in credit scoring analysis are F-Measure and two-sample K-S value.

### 3. The main classification methods in credit scoring

In this section, the main techniques used in credit scoring and their applications are briefly explained and discussed. Neural networks (NN). A neural network (Ripley, 1996) is a system based on input variables, also known as explanatory variables, combined by linear and non-linear inter- actions through one or more hidden layers, resulting in the output variables, also called response variables. Neural networks were created in an attempt to simulate the human brain, since it is based on sending electronic signals between a huge number of neurons. The NN structure have elements which receive an amount of stimuli (the input variables), create synapses in several neurons (activation of neurons in hidden layers), and results in responses (output variables). Neural networks differ according to their basic structure. In general, they differ in the number of hidden layers and the activation functions applied to

them. West (2000) shows the mixture-of-experts and radial basis function neural network models must consider for credit scoring models. Lee et al. (2002) proposed a two-stage hybrid modeling procedure to integrate the discriminant analysis approach with artifi- cial neural networks technique. More recently, different artificial neural networks have been suggested to tackle the credit scoring problem: probabilistic neural network (Pang, 2005), partial logistic artificial neural network (Lisboa et al., 2009), artificial metaplastic- ity neural network (Marcano-Cedeno et al., 2011) and hybrid neural networks (Chuang and Huang, 2011). In some datasets, the neural networks have the highest average correct classification rate when compared with other traditional techniques, such as discriminant analysis and logistic regression, taking into account the fact that results were very close (Abdou et al., 2008). Possible particular methods of neural networks are feedforward neural network, multi-layer perceptron, modular neural networks, radial basis function neural networks and self-organizing network. Support vector machine (SVM). This technique is a statistical classification method and introduced by Vapnik (1998). Given a training set {(xi, yi)}, with i = {1, . . . , n}, where xi is the explanatory variable vector, and yi represents the binary category of interest, and n denotes the number of dimensions of input vectors. SVM attempts to find an optimal hyper-plane, making it a non-probabilistic binary linear classifier. The optimal hyper-plane could be written as follows: n X i=1 wixi + b = 0, where w = w1, w1, . . . , wn is the normal of the hyper-plane, and b is a scalar thresh- old. Considering the hyper-plane separable with respect to yi ∈{−1, 1} and with ge- ometric distance ∥w∥2, the procedure maximizes this distance, subject to the constraint yi (Pn i=1 wixi + b) ≥1. Commonly, this maximization may be done through the Lagrange multipliers and using linear, polynomial, Gaussian or sigmoidal separations. Just recently support vector machine was considered a credit scoring model (Chen et al., 2009). Li et al. (2006); Gestel et al. (2006); Xiao and Fei (2006); Yang (2007); Chuang and Lin (2009); Zhou et al. (2009, 2010); Feng et al. (2010); Hens and Tiwari (2012); Ling et al. (2012) used support vector machine as main technique for their new method. Possible particular methods of SVM are radial basis function least squares support vector machine, linear least-squares support vector machine, radial basis function, support vector machine and linear support vector machine. Linear regression (LR). The linear regression analysis has been used in credit scoring applications even though the response variable is a two class problem. The technique sets a linear relationship between the characteristics of borrowers X = {X1, ..., Xp} and the target variable Y , as follows, Y = β0 + β1X1 + β2X2 + . . . + βpXp + ϵ,

where ϵ is the random error and independent of X . Ordinary least squares is the tradi- tional procedure to estimate β = β0, . . . , βp, being ˆβ the estimated vector. Once Y is a binary variable, the conditional expectation E(Y |X) = x′β may be used to segregate good borrowers and bad borrowers. Since −∞< x′β < ∞, the output of the model cannot be interpreted as a probability. Hand and Kelly (2002) built a superscorecard model based on linear regression. Karlis and Rahmouni (2007) propose the Poisson mixture models for analyzing the credit-scoring behaviour for individual loans. Other authors have been working with linear regression models or its generalizations in credit scoring (Hand and Kelly, 2002; Banasik et al., 2003; Karlis and Rahmouni, 2007; Efromovich, 2010). Decision trees (TREES). Classification and Regression Trees (Breiman et al., 1984) is a classification method which uses historical data to construct so-called decision rules or- ganized into tree-like architectures. In general, the purpose of this method is to determine a set of if-then logical conditions that permit prediction or classification of cases. There are three usual tree’s algorithms: chi-square automatic interaction detector (CHAID), classification and regression tree (CART) and C5, which differ by the criterion of tree construction, CART uses gini as the splitting criterion, C5 uses entropy, while CHAID uses the chi-square test (Yap et al., 2011). John et al. (1996) exhibit a rule based model implementation in a stock selection. Bijak and Thomas (2012) used CHAID and CART to verify the segmentation value in the performance capability. Kao et al. (2012) proposes a combination of a Bayesian behavior scoring model and a CART-based credit scoring model. Other possible and particular methods of decision trees are C4.5 decision trees algorithm and J4.8 decision trees algorithm. Logistic regression (LG). Proposed by Berkson (1944), the logit model considers a group of explanatory variables X = {X1, ..., Xp} and a response variable with two cat- egories Y = {y1, y2}, the technique of logistic regression consists in the estimation of a linear combination between X and the logit transformation of Y . Thus, if we consider y1 as the category of interest for analysis, the model can be represented as log   π 1−π  = Xβ, where π = P(Y = y1) and β is the vector containing the model’s coefficients. Alterna- tively, the model can be represented by, πi = exp{Xiβ} 1 −exp{Xiβ}, (1) where πi is the probability of the ith individual to belong to category y1, conditioned to Xi. The logistic regression model is a traditional method, often compared with other techniques (Li and Hand, 2002; Hand, 2005a; Lee and Chen, 2005; Abdou et al., 2008; Yap et al., 2011; Pavlidis et al., 2012) or it is used in technique combinations (Louzada et al., 2011). Other possible and particular methods of logistc regression are regularized logistic regression and limited logistic regression. Fuzzy logic (FUZZY). Zadeh (1965) introduced the Fuzzy Logic as a mathematical system which deals with modeling imprecise information in the form of linguistic terms, providing an approximate answer to a matter based on knowledge that is inaccurate,

incomplete or not completely reliable. Unlike the binary logic, fuzzy logic uses the notion of membership to handle the imprecise information. A fuzzy set is uniquely determined by its membership function, which can be triangular, trapezoidal, Gaussian, polynomial or sigmoidal function. Hoffmann et al. (2002) performed an evaluation of two fuzzy classifiers for credit scoring. Laha (2007) proposes a method of building credit scoring models using fuzzy rule based classifiers. Lahsasna et al. (2010b) investigated the usage of Takagi-Sugeno (TS) and Mamdani fuzzy models in credit scoring. Possible methods in fuzzy logic are regularized adaptive network based Fuzzy inference systems and fuzzy Adaptive Resonance. Genetic programming (GENETIC). Genetic Programming (Koza, 1992) is based on mathematical global optimization as adaptive heuristic search algorithms, its formulation is inspired by mechanisms of natural selection and genetics. Basically, the main goal of a genetic algorithm is to create a population of possible answers to the problem and then submit it to the process of evolution, applying genetic operations such as crossover, muta- tion and reproduction. The crossover is responsible for exchanging bit strings to generate new observations. Figure 2 shows the optimization process of a genetic algorithm. Ong et al. (2005) propose a genetic credit scoring model and compares this with traditional techniques. Huang et al. (2006a) introduce a two-stage genetic programming. Many other authors have investigated genetic models in application of credit scoring (Chen and Huang, 2003; Mues et al., 2004; Abdou, 2009; Won et al., 2012). Other possible methods in genetic programming are the two stages genetic programming and genetic algorithm knowledge refinement. Figure 2: Flowchart of a genetic algorithm, adapted from Abdoun and Abouchabaka (2011). Discriminant analysis (DA). Introduced by Fisher (1986), the discriminant analysis is based on the construction of one or more linear functions involving the explanatory variables. Consequently, the general model is given by Z = α + β1X1 + β2X2 + . . . + βpXp, where Z represents the discrimination score, α the intercept, βi represents the coeffi- cient responsible for the linear contribution of the ith explanatory variable Xi, where

i = 1, 2, . . . , p. This technique has the following assumptions: (1) the covariance matrices of each classification subset are equal. (2) Each classification group follows a multivariate normal distribution. Frequently, the linear discriminant analysis is compared with other credit scoring techniques (West, 2000; Gestel et al., 2006; Akkoc, 2012) or is subject of studies of new procedures to improve its accuracy (Yang, 2007; Falangis and Glen, 2010). Other possible method in discriminant analysis is quadratic discriminant analysis. Bayesian networks (BN). A Bayesian classifier (Friedman et al., 1997) is based on calculating a posterior probability of each observation belongs to a specific class. In other words, it finds the posterior probability distribution P(Y |X), where Y = (y1, y2, ..., yk) is a random variable to be classified featuring k categories, and X = (X1, X2, ...Xp) is a set of p explanatory variables. A Bayesian classifier may be seen as a Bayesian network (BNs): a directed acyclic graph (DAG) represented by the triplet (V, E, P), where V are the nodes, E are the edges and P is a set of probability distributions and its parameters. In this case, the nodes represent the domain variables and edges the relations between these variables. Giudici (2001) presents a conditional Bayesian independence graph to extract insightful information on the variables association structure in credit scoring applications. Gemela (2001) applied bayesian networks in a credit database of annual reports of Czech engineering enterprises. Other authors that have investigated Bayesian nets in credit scor- ing models are Zhu et al. (2002); Antonakis and Sfakianakis (2009); Wu (2011). Possible methods in Bayesian networks are naive Bayes, tree augmented naive Bayes and gaussian naive Bayes. Hybrid methods (HYBRID). Hybrid methods combine different techniques to improve the performance capability. In general, this combination can be accomplished in several ways during the credit scoring process. Lee et al. (2002) proposed a hybrid method that integrates the backpropagation neural networks with traditional discriminant analysis to evaluate credit scoring. Huang et al. (2007) proposed a hybrid method that integrates genetic algorithm and support vector machine to perform feature selection and model parameters optimisation simultaneously, as well as Lee et al. (2002); Lee and Chen (2005); Hsieh (2005); Huysmans et al. (2006); Shi (2009); Chen et al. (2009); Liu et al. (2010); Ping and Yongheng (2011); Capotorti and Barbanera (2012); Vukovic et al. (2012); Akkoc (2012); Pavlidis et al. (2012) also work with hybrid methods. Ensemble methods (COMBINED). The ensemble procedure refers to methods of com- bining classifiers, thereby multiple techniques are applied to solve the same problem in order to boost credit scoring performance. There are three popular ensemble methods: bagging (Breiman, 1996), boosting (Schapire, 1990), and stacking (Wolpert, 1992). The Hybrid methods can be regarded as a particular case of stacking, but in this paper we consider as stacking only the methods which use this terminology. Wang et al. (2012a) proposed a combined bagging decision tree to reduce the influences of the noise data and the redundant attributes of data. Many other authors have chosen to deal with combined methods Hoffmann et al. (2007); Hsieh and Hung (2010); Paleologo et al. (2010); Zhang

et al. (2010); Finlay (2011); Louzada et al. (2011); Xiao et al. (2012); Marques et al. (2012b) in credit scoring problems.

3.1. Other issues related to credit scoring modeling

Types of the datasets used. As much as nowadays the information is considered easy to access, mainly because of the modernization of the web and large data storage centers, the availability of data on the credit history of customers and businesses is still difficult to access. Datasets which contain confidential information on applicants cannot be released to third parties without careful safeguards (Hand, 2001b). Not rarely, public data sets are used for the investigation of techniques and methodologies of credit rating. In this sense, the type of dataset used (public or not public) in the papers is an important issue. Type of the explanatory variables. The explanatory variables, often known as covari- ates, predictor attributes, features, predictor variables or independent variables, usually guide the choice and use of a classification method. In general, the type of each explana- tory variable may be continuous (interval or ratio) or categorical (nominal, dichotomous or ordinal). A common practice is to discretize a continuous attribute as done by Gemela (2001); Mues et al. (2004); Ong et al. (2005); Wu (2011). In this paper, we consider a continuous dataset to be the one that contains only interval or ratio explanatory vari- ables - independent if a discretization method is applied or not, and a categorical dataset presents only categorical explanatory variables. A mixed dataset is composed by both types of variable. Feature selection methods. When we use data to try to provide a credit rating, we use the number of variables that, in short, explain and predict the credit risk. Some methods provide a more accurate classification, discarding irrelevant features. Thus, it is a common practice to apply such methods when one proposes a rating model. Some authors used a variable selection procedure in their papers such as Lee et al. (2002); Verstraeten and Van Den Poel (2005); Abdou et al. (2008); Chen and Li (2010); Marques et al. (2012b). Authors, who did not cite or discuss feature selection methods in their papers, were regarded as nonusers. Missing values imputation. The presence of missing values in datasets is a recurrent statistical problem in several application areas. In credit analysis, internal records may be incomplete for many reasons: a registration poorly conducted, the customers can fail to answer to questions, or the database or recording mechanisms can malfunction. One possible approach is to drop the missing values from the original dataset, as done by Adams et al. (2001); Berger et al. (2005); Won et al. (2012) or perform a preprocessing to replace the missing values, as done by Banasik et al. (2003); Baesens et al. (2005); Paleologo et al. (2010). These procedures are known as missing data imputation (Little and Rubin, 2002). Number of datasets used. In general, authors must prove the efficiency of their rating methods on either real or simulated datasets. However, due to the difficulty of obtaining data in the credit area, many times the number of datasets used can be small, or even

engage the use of other real datasets that prove the efficiency of the rating method. Lan et al. (2006) used 16 popular datasets in the experiments that testify performance measures and which was applied in a credit card application. Exhaustive simulations. The exhaustive simulations study are based on monte carlo sample replications and the statistical comparisons to assess the performance of the esti- mation procedure. In this sense, artificial samples with specific properties are randomly generated. Ziari et al. (1997); Hardle et al. (1998); Banasik et al. (2003); Louzada et al. (2012b,a) are some examples of authors who performed exhaustive simulations in credit scoring analysis. Validation approach. Amongst the various validation procedures we point out: Holdout sample. This validation method involves a random partition of the dataset into two subsets: the first, called training set is designed to be used in the model estimation phase. The second, called test set, is used to perform the evaluation of the respective model. Therefore, the model is fitted based on the training set aimed to predict the cases in the test set. A good performance in the second dataset indicates that the model is able to generalize the data, in other words, there is no overfitting on the training set. K-fold. This method is a generalization of the hold out method, meanwhile the data set is randomly partitioned into K subsets. Each subset is used as a test set for the model fit considering the other K-1 subsets as training set. In this approach, the entire dataset is used for both training and testing the model. Typically, a value of K=10 is used in the literature (Mitchell, 1997). Leave One Out. This method is an instance of K-fold where K is equal to the size of the dataset. Each case is used as a test set for the model fit considering the other cases as training set. In this approach, the entire dataset is used for both training and testing models. It is worth to mention that on large datasets a computational difficulty may arise. Train/validation/test. This validation approach is an alternative of the holdout case for large datasets, the purpose is to avoid some overfitting into the validation set. The training samples are used to develop models, the validation samples are used to estimate the prediction error for the model selection, the test set is used to evaluate the generalization error of the final model chosen. For this, the performance of the selected model should be confirmed through the measuring of the performance on a third independent dataset denominated test set (Bishop, 1995). A common split is 50% for training, 25% each for validation and test. Misclassification cost criterions. Amongst the various misclassification criterions we point out:

ROC curve. The Receiver Operating Characteristic curve was introduced by Zweig and Campbell (1993) and may be geometrically defined as a graph for visualizing the performance of a binary classifier technique. The ROC curve is obtained by measuring the 1?specificity on the first axis and measured the sensitivity on the second axis, creating a plane. Therefore, the more the curve distances from the main diagonal, the better is the model performance. Figure 3 shows an example of ROC Curve. Figure 3: The Receiver operating characteristic curves used by Gestel et al. (2006) to compare sup- port vector machine (solid line), logistic regression (dashed-dotted line) and linear discriminant analysis (dashed line). Metrics based on confusion matrix. Its aim is to compare the model’s predictive outcome with the true response values in the dataset. A misclassification takes place when the modeling procedure fails to correctly allocate an individual into the correct category. A traditional procedure is to build a confusion matrix, as shown in Table 1, where M is the model prediction, D is the real values in data set, TP the number of true positives, F P the number of false positives, FN the number of false negatives and TN the number of true negatives. Naturally, TP + FP + FN + TN = N , where N is the number of observations. Table 1: Confusion matrix. M {1} {0} D {1} {0} TP FP FN TN

Through the confusion matrix, some measures are employed to evaluate the perfor- mance on test samples. Accuracy (ACC): the ratio of correct predictions of a model, when classifying cases into class {1} or {0}. ACC is defined as ACC = (TP + TN)/(TP + TN + FN + FP). Sensitivity (SEN): also known as Recall or True Positive Rate is the fraction of the cases that the technique correctly classified to the class {1} among all cases belonging to the class {1}. SEN is defined as SEN = TP/(TP + FN). Specificity (SPE): also known as True Negative Rate is the ratio of observations correctly classified by the model into the class {0} among all cases belonging to the class {0}. SPE is defined as SPE = TN/(TN + FP). Precision (PRE): is the fraction obtained as the number of true positives divided by the total number of instances labeled as positive. It is measured as PRE = TN / (TN + FP). False Negative Rate (FNR) also known as Type I Error is the frac- tion of {0} cases misclassified as belonging to the {1} class. It is measured as FNR = FN/(TP + FN). False Positive Rate (FPR) also known as Type II Error is the fraction of {1} cases misclassified as belonging to the {0} class. It is measured as FPR = FP/(TN + FP). Other traditional measures used in credit scoring analysis are F-Measure and two- sample K-S value. The F-Measure combines both Precision and Recall, while the K- S value is used to measure the maximum distance between the distribution functions of the scores of the ’good payers’ and ’bad payers’. Using the Australian and German dataset. The Australian and German datasets are two public UCI (Bache and Lichman, 2013) datasets concerning approved or rejected credit card applications. The first has 690 cases, with 6 continuous explanatory variables and 8 categorical explanatory variables. The second has 1000 instances, with 7 continuous explanatory, 13 categorical attributes. All the explanatory variables’ names and values are encrypted by symbols. The use of these benchmark datasets is frequent in credit rating papers and the comparison of the overall classification performance in both cases is a common practice for the solidification of a proposed method. Ling et al. (2012) shows an accuracy comparison of different authors and techniques for Austrian and German datasets. Principal methods for comparison. The principal classification methods in comparison studies involve traditional techniques considered by the authors to contrast the predictive capability of their proposed methodologies. However, hybrid and ensemble techniques are rarely used in comparison studies because they involve a combination of other traditional methods.

### 4. Results and discussion

In this section we present the general results of the reviewed papers. We discuss the classification of papers according to the year of publication, scientific journal, author and conceptual scenery. Moreover, we present a more detailed analysis and discussion of the systematic review for each time period, I, II, III and IV.

4.1. General results

On the classification of papers according to the year of publication. As indicated in Figure 4, the number of papers published in each year from January 1992 to December 2015 ranges on 0 to 25 papers, with a evident growth in all the range and a fast increment after 2000, with an average of 7.8 and standard deviation of 7.6 papers by year. In order to input in the analysis the historical occurrence we divide the studied period of time in four parts. The historical economic context expressed by Basel I, II and III encounters - 1988, 2004 and 2013, respectively - may have had an increase the number of papers with possible time lag in reviewing and revising the submitted manuscripts. Thus, we consider the following four time period sceneries. The first scenery is obtained by considering papers published before 2006 (Year ≤2006), hereafter ’I’; the second scenery is obtained by the papers published between 2006 and 2010 (2006 <Year≤2010), hereafter ’II’; the third scenery is obtained by the papers published between 2010 and 2010 (2010 <Year≤2012), hereafter ’III’; and the last time scenery is for papers published after 2012 (Year> 2012) referred to ’IV’. The respective number of papers in each time period scenery equals to 45, 51, 39 and 54 papers. Figure 4: Number of credit scoring papers published by year.

On the classification of papers according to the scientific journal. The reviewed papers were published by 73 journals and the frequencies are shown in Table 2. Most of these papers are related to scientific journals of computer science, decision sciences, engineering and mathematics. As shown in Table 2, the largest number of papers were published by ’Expert Systems with Applications’ and ’Journal of the Operational Research Society’ which account for 27.81% and 10.70% of the 187 reviewed paper, respectively. In the four time periods, the journal ’Expert Systems with Applications’ exhibits moderately an in- creasing number of papers in credit scoring, while the ’Journal of the Operational Research Society’ exhibits a decreasing number of papers in the same context. ’Knowledge-Based Systems’ amounts to an exponential increase of these papers. Table 2: Distribution of reviewed papers according to the journal title in the four time periods. Journal I II III IV Total % Expert Systems with Applications 27.81 Journal of the Operational Research Society 10.70 European Journal of Operational Research

8.56

Knowledge-Based Systems

3.74

Applied Stochastic Models in Business and Industry

2.14

Computational Statistics and Data Analysis

1.60

IMA Journal Management Mathematics

1.60

International Journal of Neural Systems

1.60

Others 42.25 Total † These include papers from ACM Trans. on Knowledge Discovery from Data, Decision Support Systems, Journal of the Royal Stat. Society, Inter. Journal of Comp. Intelligence & Applications, Applied Math. & Comp., Applied Soft Computing, Comm. in Statistics, Comp. Statistics, Credit and Banking and others. On the classification of papers according to the authors. In the 187 reviewed papers, there are 525 different co-authors. The frequency of appearance of those is presented in Table 3, where only co-authors with over 4 appearances are shown. Baesens B., Van- thienen J., Hand D.J. and Thomas L.C. are the researchers who published the largest number of papers, which represented 3.0%, 1.9%, 1.5% and 1.5%, respectively. As may be seen in Table 3 these researchers are mostly from Belgium, United Kingdom, Taiwan, US, Chile and Brazil. On the classification of papers according to conceptual scene. The twelve questions applied in the systematic review for all 187 reviewed papers are shown in the Table A.2 of the Appendix. In the next section, the analysis and discussion of these results are performed, they allow us to understand the methodological progress occurred in credit scoring analysis on the past two decades.

4.2. Results for different time periods

On the main objectives in credit scoring analysis. As shown in Figure 5 the most com-

Table 3: Distribution of reviewed papers according to the author/co-author in the four time periods. AUTOR Affliation,Country I II III IV Total % Baesens, B. Katholieke Univ. Leuven, Belgium

3.0

Vanthienen, J. Katholieke Univ. Leuven, Belgium

1.9

Hand, D.J. Imperial College London, UK

1.5

Thomas, L.C. University of Southampton,UK

1.5

Mues, C. University of Southampton,UK

1.3

Van Gestel, T. Katholieke Univ. Leuven, Belgium

1.3

Tsai, C.-F. Nat. Chung Cheng University, Taiwan

1.1

Bravo, C. Universidad de Chile, Chile

0.8

Louzada, F. Universidade de Sao Paulo, Brazil

0.8

Shi, Y. University of Nebraska Omaha, US

0.8

Others 85.9 Total 100.0 Figure 5: Main objectives of the credit scoring analysis. mon goal of the papers is the proposition of new methods in credit scoring, representing 51.3% of all 187 reviewed papers. This preference is maintained for the four time peri- ods. Figure 6 shows the frequencies of general techniques used as new methods in credit scoring. The hybrid is the most common method with almost 20%, followed by combined methods with almost 15% and support vector machine along with neural networks with around 13%. Due to the sheer number of methods involved and different kinds of behavior in each dataset, the second most popular main objective is the comparison of traditional techniques. However, it is becoming less common in the latest years (III and IV). The

third most usual main objective is the conceptual discussion, which is most common in IV time period. Other main objectives do not reach 10% of the total of papers reviewed. The performance measures studies are more common in past years (I time period). Also, there is stability in the four time periods of literature review and other issues. The research evolution of a new field, such as credit scoring, starts with the discovery that it is poorly investigated by researchers. Moreover, the academic and professional interest in a particular research area is usually boosted by new environmental changes. In the case of credit scoring, the main environmental changes are the rapid increase of storage information and the processing capacity, combined with the creation of the Basel accords, which means a change in why and how to control credit risk. The conceptual discussion set definitions, ideas and problems to be faced. The increasing number of researchers interested in credit scoring culminated in the development and adaptation of techniques for tackling the main questions. After the techniques were developed, methods for comparing those are proposed. At last, a field of research will eventually reaches a state-of-the-art phase, followed by new researchers questioning the paradigm, ideas and disrupting the status quo of the credit scoring area. Currently, credit scoring is going through the process of tools development, as shown in Figure 4. Figure 6: The principal techniques in proposition of new methods in credit scoring. On the main classification techniques. As a classification technique is applied as a credit scoring model, the choice of technique is often related to the subjectivity of the analyst or to state-of-the-art methods. Ideally, a precise prediction indicates whether a credit extended to an applicant will probably result in profit for the lending institution. Figure 7 shows the circular bar plots concerning the main classification techniques applied in all considered periods as well as their utilization over time, this Figure only considers the techniques indicated in Section 2.2. In general, the neural networks and support vector machine are the most common used techniques in credit scoring (17.6%), the discriminant

General I II III IV Figure 7: The main classification techniques in credit scoring. analysis remained as a rarely used technique (1.7%). In the first time period analyzed, the most common technique is the neural network (20.6%). However, neural networks and hybrid methods remained at constant use in all follow- ing periods considered with a higher frequency. Support vector machine was most used between 2006 and 2010 II time period (21.4%), this method is the fourth most commonly used in general, although with a fast increasing in past and decreasing its participation over recent years. The trees, bayesian net, linear regression and logistic regression tech-

niques had this same percentage in this period. However, logistic regression was most used (15.2%) in recent years and matching the use of neural networks in IV time period. In addition, there is a strong decrease in the use of the genetic, fuzzy and discriminant analysis methods and a remarkable growth of combined techniques which are the most used method in recent years, IV time period, with 21.2%. Hybrid methods have always been highly used, but were not the highlights in any time period. In comparison with Figure 6, the hybrid and combined methods are mostly used in new methods to propose rating in credit scoring, followed by support vector machine and neural networks. (a) (b) Figure 8: (a) the type of used datasets and (b) the type of variables in datasets. On the datasets used in credit scoring. Figures 8 (a) and 8 (b) show information about the datasets used in credit scoring reviewed papers. As Indicated by 8 (a), the most common type of datasets is private in all time periods, followed by public dataset and lastly the use of both types. In other words, the authors usually employ only private datasets in their credit scoring applications. This fact seems to be independent of the time period. As indicated by 8 (b), authors prefer to use datasets that have continuous and discrete variables. However, in I the datasets with only discrete variables were more common than those with only continuous variables. Discarding Lan et al. (2006), which used 16 datasets in their work, Table 4 shows the basic statistics of the number of datasets used in reviewed papers. In general, the papers consider an average of 2.18 datasets in their content. Figure 9 shows the behaviour of the number of datasets in the four times periods, and indicates a growth in the number of datasets used in the period I, II and III and an average decrease in IV with a growth in the standard deviation. On the preprocessing data methods in credit scoring. In regards to preprocessing methods in credit scoring, this review covers two relevant aspects: the feature (variable) selection and missing data procedures. Figure 10 (a) shows that, independently of the

Table 4: Statistical summary of the number of used datasets. Time period Min. 1st Qu. Median Mean 3rd Qu. Max. Sdv I

1.00

1.00

1.00

1.80

2.00

8.00

1.69

II

1.00

1.00

2.00

2.05

2.00

7.00

1.40

III

1.00

1.00

2.00

2.55

3.00

8.00

1.85

IV

1.00

1.00

1.00

2.31

3.00

10.00

2.32

General

1.00

1.00

1.00

2.18

3.00

10.00

1.84

Figure 9: The behavior of the number of dataset used in credit scoring studies. time period, the feature selection is performed in most studies. However, in about 49% of the papers this procedure is not used. Figure 10 (b) shows that the missing data imputation it is a procedure often not used in credit scoring analysis (90%). On the validation of the approaches. The validation of the approaches are a part of the procedures that ensures the authors of the examination of the performance and comparability of their methods. In general, as indicated by Figure 11 (a), more than 80% of the papers do not consider exhaustive simulations in their procedures. Likewise, as indicated in Figure 11 (b), almost 45% of all reviewed papers consider the Australian or German credit dataset, and during the II time period it became an even more common practice. Table 5 shows the overall classification performance on Australian and German credit datasets for 30 reviewed papers. Concerning the splitting of the datasets, Figure 12 shows that K-Fold cross validation and holdout methods were more common in general, and in more recent time periods, the K-fold cross validation became the most widely used method. The splitting of the dataset in three parts (train/validation/test) is more used

(a) (b) Figure 10: (a) the using of feature selection and (b) the using of missing data imputation. than the leave-one-out procedure. (a) (b) Figure 11: (a) the using of exhaustive simulations and (b) the using of the Australian or German credit dataset. On the misclassification cost criterion. Figure 13 shows that to measure the mis- classification cost, the most common criteria used in the reviewed papers are the metrics based on confusion matrix (45%). Although this criterion was not in use solely in the I time period, it was widely used in others. The utilization of the ROC Curve was more common in the past period and about 10% of all the reviewed papers used both or other criteria. On the classification methods used in comparison studies. Regarding the traditional techniques used in comparison studies, Figure 14 shows the circular bar plots concerning techniques applied in all considered periods. The most used technique in comparison

Table 5: Overall classification performance on Australian and German credit datasets. Paper AUS GER Paper AUS GER Baesens et al. (2003) 90.40 74.60 Nieddu et al. (2011) 87.30 79.20 Hsieh (2005) 98.00 98.50 Marcano-Cedeno et al. (2011) 92.75 84.67 Somol et al. (2005) 92.60 83.80 Ping and Yongheng (2011) 87.52 76.60 Lan et al. (2006) 86.96 74.40 Yu and Li (2011) 85.65 72.60 Hoffmann et al. (2007) 85.80 73.40 Chang and Yeh (2012) 85.36 77.10 Huang et al. (2007) 87.00 78.10 Wang et al. (2012a) 88.17 78.52 Tsai and Wu (2008) 97.32 78.97 Hens and Tiwari (2012) 85.98 75.08 Tsai (2008) 90.20 79.11 Vukovic et al. (2012) 88.55 77.40 Tsai (2009) 81.93 74.28 Marques et al. (2012a) 86.81 76.60 Luo et al. (2009) 86.52 84.80 Ling et al. (2012) 87.85 79.55 Lahsasna et al. (2010b) 88.60 75.00 Sadatrasoul et al. (2015) 84.83 73.51 Chen and Li (2010) 86.52 76.70 Zhang et al. (2014) 88.84 73.20 Zhang et al. (2010) 91.97 81.64 Liang et al. (2014) 86.09 74.16 Liu et al. (2010) 86.84 75.75 Tsai et al. (2014) 87.23 76.48 Wang et al. (2011) 86.57 76.30 Zhu et al. (2013) 86.78 76.62 Figure 12: The type of validation methods. studies is logistic regression (23.14%) which has always had a high frequency of use in all considered periods. The neural networks is the second most used technique (21.0%) with a high usage in II time period. The support vector machine was widely and recently

Figure 13: The misclassification criterions. used in comparison studies, but in general it is the fourth most frequently used technique (14.8%). The trees remained as the third most used technique in all periods. In the reviewed papers, no study performs comparisons using combined techniques.

### 5. Is there a better method? A comparison study

In this section, all presented methods are compared using two frameworks, marked out by two predictive performance measures, AC (Approximate Correlation) and FM (F1-score Measure) for three different benchmark datasets: (A) Australian Credit, (B) Credit German and (C) Japanese Credit, available in UCI Machine Learning Repository (http://archive.ics.uci.edu/ml/). For each dataset we performed 1000 replications in a handout validation approach (70% training sample and 30% test sample) under a balanced base (p = 0.5, 50% of bad payers) and a unbalanced base (p = 0.1, 10% of bad payers). The methods were implemented in Sofware R 3.0.2 through RBase with the packages: nnet, MASS, rpart, rgp, e1071 and frbs on a HP Pavilion PC i7-3610QM

2.30GHz CPU, RAM 8.GB, Windows 7 64-bit.

Taking into account the all comparisons, Figures 15 and 16, we noticed the highlight of two methods, SVM and FUZZY, that permeate this comparison study as the two best techniques of greater predictive performance for both measures evaluated, this fact is confirmed by the Kruskal-Wallis test at a significance level of 5% (p −values < 2e −16).

General I II III IV Figure 14: The techniques used in the paper’s comparison studies. However we noticed that in most cases there is a shift of the predictive performance of both when occurs unbalance in the number of bad payers. For p = 0.5 FUZZY is given as

0.0

0.2

0.4

0.6

0.8

1.0

p=0.5 AC (A) FUZZY SVM TREES LOGISTIC LREG LDA NN NB GENETIC

0.0

0.2

0.4

0.6

0.8

1.0

p=0.1 SVM FUZZY TREES LOGISTIC NB LDA LREG NN GENETIC

0.0

0.2

0.4

0.6

0.8

1.0

AC (B) FUZZY SVM NN TREES LREG LDA LOGISTIC NB GENETIC

0.0

0.2

0.4

0.6

0.8

1.0

SVM FUZZY NN LREG LOGISTIC TREES LDA GENETIC NB

0.0

0.2

0.4

0.6

0.8

1.0

AC (C) FUZZY SVM NN TREES LREG LDA LOGISTIC GENETIC NB

0.0

0.2

0.4

0.6

0.8

1.0

FUZZY TREES SVM NB LOGISTIC NN LDA LREG GENETIC Figure 15: Approximate Correlation results. the method with greater predictive performance, with SVM as the second method. For p =

0.1 SVM is given as the method with greater predictive performance, with FUZZY as the

second method. Alternatively, TREES often the third best method and its independent of the unbalance. In addition, we noticed most often that NN lost the predictive performance when there is imbalance. The LOGISTIC, NB and LDA methods do not seem present any standard, with predictive performance behavior between the median methods. GENETIC and LREG are considered as the smaller predictive performance when there is imbalance.

0.6

0.7

0.8

0.9

1.0

p=0.5 FM (A) FUZZY SVM TREES LOGISTIC NB NN LREG LDA GENETIC

0.6

0.7

0.8

0.9

1.0

p=0.1 SVM FUZZY LOGISTIC TREES LDA NN NB LREG GENETIC

0.6

0.7

0.8

0.9

1.0

FM (B) FUZZY SVM NN TREES LOGISTIC LDA LREG NB GENETIC

0.6

0.7

0.8

0.9

1.0

FUZZY SVM LOGISTIC LDA NN TREES NB LREG GENETIC

0.6

0.7

0.8

0.9

1.0

FM (C) FUZZY SVM NN TREES LOGISTIC NB LREG LDA GENETIC

0.6

0.7

0.8

0.9

1.0

FUZZY SVM TREES LOGISTIC NN LDA NB LREG GENETIC Figure 16: F1-score measure results. Table 6 displays computational time (in seconds) for the implementation of meth- ods for each replication. Among the methods with greater predictive performance, SVM (0.37s) has a much lower computational effort than FUZZY (48.92s). GENETIC and FUZZY are the methods with higher computational effort. In summary among the anal- ysed methods, SVM stands out as a method of high predictive performance and low computational effort than others.

Table 6: Time in seconds for each method’s replication Dataset GENETIC FUZZY NN LOGISTIC SVM NB TREES LDA LREG (A) 41.69 39.69

0.66

0.24

0.34

0.34

0.25

0.30

0.23

(B) 42.58 24.31

0.41

0.23

0.31

0.33

0.27

0.23

0.23

(C) 146.35 82.77

1.38

0.74

0.47

0.45

0.28

0.25

0.24

AVERAGE 76.87 48.92

0.82

0.40

0.37

0.37

0.27

0.26

0.23

### 6. Final comments

We present in this paper a methodologically structured systematic literature review of binary classification techniques for credit scoring financial analysis. An amount of 187 papers on credit scoring published in scientific journals during the two last decades (1992-2015) were analysed and classified. Based on the survey, we observed an increasing number of papers in this area and noticed that credit scoring analysis is a current and significant financial area. A plenteous area for the application of statistical and data mining tools. Although, regardless of the time period, the most common main objective of the re- vised papers is to propose a new method for rating in credit scoring, especially with hybrid techniques, it is observed a similarity between the predictive performance of the meth- ods. This result is corroborated by Hand (2006). Moreover, comparison with traditional techniques was rarely performed in recent time periods. This fact show that, though the researchers are giving up to compare techniques, the pursuit of a general method with a high predictive performance continues. On the other hand, other types of researches in credit scoring are required as conceptual discussions based on data quality, database enrichment, time dependence, classes type and so on. While knowing these mishaps, for the moment, neural networks, support vector ma- chine, hybrid and combined techniques appear as the most common main tools. The logistic regression, trees and also neural networks are mostly used in comparisons of tech- niques as standards that must be overcome. In general, support vector machine appears as a method of high predictive performance and low computational effort than other meth- ods. Regarding datasets for credit scoring, the number has been increasing as well as the presence of a mixture of continuous and discrete variables. The majority of datasets however are private and there is a wide usage of the well known German and Australian datasets. This fact shows how difficult is to obtaining datasets on the credit scoring scenario, since there are issues related to maintenance of confidentiality of credit scoring databases. The K-fold cross validation and holdout are the most common validation methods. Care should be taken when interpreting the results of both methods, because they are different methods and subject to subjectivity of the random distribution of the database. The use of ROC Curve as unique misclassification criterion has decreased significantly in

the articles over the years. More recently it is most common the use of metrics based on confusion matrix. Also, there is a small number of papers that handles with missing data in credit scoring analysis and a high frequency of papers that applied feature selection procedures as pre-proceeding method. Although our systematic literature review is exhaustive, some limitations still persist. First, the findings were based on papers published in English and in scientific journals in- side the following databases: Sciencedirect, Engineering Information, Reaxys and Scopus. Although such databases covers more than 20,000 journal titles, other databases may be hereafter included in the survey. Secondly, as pointed out in Section 2, we did not include in the survey other forms of publication such as unpublished working papers, master and doctoral dissertations, books, conference in proceedings, white papers and others. More- over, high quality research is eventually published in scientific journals, other forms of publication may be included in this list in future investigations. Notwithstanding these limitations, our systematic review review provides important insights into the research literature on classification techniques applied to credit scoring and how this area has been moving over time. Acknowledgments: This research was sponsored by the Brazilian organizations CNPq and FAPESP and by Serasa Experian, through their research grant programs.

### References

Abdou, H., 2009. Genetic programming for credit scoring: The case of egyptian public sector banks. Expert Systems with Applications 36 (9), 11402–11417. Abdou, H., Pointon, J., El-Masry, A., 2008. Neural nets versus conventional techniques in credit scoring in egyptian banking. Expert Systems with Applications 35 (3), 1275– 1292. Abdoun, O., Abouchabaka, J., 2011. A comparative study of adaptive crossover operators for genetic algorithms to resolve the traveling salesman problem. International Journal of Computer Applications 31 (11), 49–57. Abell`an, J.n, J., Mantas, C., 2014. Improving experimental studies about ensembles of classifiers for bankruptcy prediction and credit scoring. Expert Systems with Applica- tions 41 (8), 3825–3830. Adams, N., Hand, D., Till, R., 2001. Mining for classes and patterns in behavioural data. Journal of the Operational Research Society 52 (9), 1017–1024. Akkoc, S., 2012. An empirical comparison of conventional techniques, neural networks and the three stage hybrid adaptive neuro fuzzy inference system (anfis) model for credit scoring analysis: The case of turkish credit card data. European Journal of Operational Research 222 (1), 168–178.

Antonakis, A., Sfakianakis, M., 2009. Assessing naivee bayes as a method for screening credit applicants. Journal of Applied Statistics 36 (5), 537–545. Aryuni, M., Madyatmadja, E., 2015. Feature selection in credit scoring model for credit card applicants in xyz bank: A comparative study. International Journal of Multimedia and Ubiquitous Engineering 10 (5), 17–24. Bache, K., Lichman, M., 2013. UCI machine learning repository. URL http://archive.ics.uci.edu/ml Baesens, B., Van Gestel, T., Stepanova, M., Van Den Poel, D., Vanthienen, J., 2005. Neural network survival analysis for personal loan data. Journal of the Operational Research Society 56 (9), 1089–1098. Baesens, B., Van Gestel, T., Viaene, S., Stepanova, M., Suykens, J., Vanthienen, J., 2003. Benchmarking state-of-the-art classification algorithms for credit scoring. Journal of the Operational Research Society 54 (6), 627–635. Bahnsen, A., Aouada, D., Ottersten, B., 2015. Example-dependent cost-sensitive decision trees. Expert Systems with Applications 42 (19), 6609–6619. Banasik, J., Crook, J., Thomas, L., 1999. Not if but when will borrowers default. Journal of the Operational Research Society 50 (12), 1185–1190. Banasik, J., Crook, J., Thomas, L., 2003. Sample selection bias in credit scoring models. Journal of the Operational Research Society 54 (8), 822–832. Bardos, M., 1998. Detecting the risk of company failure at the banque de france. Journal of Banking and Finance 22 (10-11), 1405–1419. Baxter, R., Gawler, M., Ang, R., 2007. Predictive model of insolvency risk for australian corporations. Conferences in Research and Practice in Information Technology Series 70, 21–28. Bekhet, H., Eletter, S., 2014. Credit risk assessment model for jordanian commercial banks: Neural scoring approach. Review of Development Finance 4 (1), 20–28. Ben-David, A., Frank, E., 2009. Accuracy of machine learning models versus hand craft. Expert Systems with Applications 36 (3 PART 1), 5264–5271. Berger, A., Frame, W., Miller, N., 2005. Credit scoring and the availability, price, and risk of small business credit. Journal of Money, Credit and Banking 37 (2), 191–222. Berkson, J., 1944. Application of the logistic function to bio-assay. Journal of the American Statistical Association 39 (227), 357–365.

Bijak, K., Thomas, L., 2012. Does segmentation always improve model performance in credit scoring? Expert Systems with Applications 39 (3), 2433–2442. Bishop, C. M., 1995. Neural networks for pattern recognition. Oxford university press. Blanco, A., Pino-Mej´ıas, R., Lara, J., Rayo, S., 2013. Credit scoring models for the microfinance industry using neural networks: Evidence from peru. Expert Systems with Applications 40 (1), 356–364. Bravo, C., Maldonado, S., 2015. Fieller stability measure: A novel model-dependent back- testing approach. Journal of the Operational Research Society 66 (11), 1895–1905. Bravo, C., Maldonado, S., Weber, R., 2013. Granting and managing loans for micro- entrepreneurs: New developments and practical experiences. European Journal of Op- erational Research 227 (2), 358–366. Bravo, C., Thomas, L., Weber, R., 2015. Improving credit scoring by differentiating de- faulter behaviour. Journal of the Operational Research Society 66 (5), 771–781. Breiman, L., 1996. Bagging predictors. Machine learning 24 (2), 123–140. Breiman, L., Friedman, J. H., Olshen, R. A., Stone, C. J., 1984. Classification and regres- sion trees. wadsworth & brooks. Monterey, CA. Brown, I., Mues, C., 2012. An experimental comparison of classification algorithms for imbalanced credit scoring data sets. Expert Systems with Applications 39 (3), 3446– 3453. Burton, D., 2012. Credit scoring, risk, and consumer lendingscapes in emerging markets. Environment and Planning A 44 (1), 111–124. Capotorti, A., Barbanera, E., 2012. Credit scoring analysis using a fuzzy probabilistic rough set model. Computational Statistics and Data Analysis 56 (4), 981–994. Chang, S.-Y., Yeh, T.-Y., 2012. An artificial immune classifier for credit scoring analysis. Applied Soft Computing Journal 12 (2), 611–618. Chen, F.-L., Li, F.-C., 2010. Combination of feature selection approaches with svm in credit scoring. Expert Systems with Applications 37 (7), 4902–4909. Chen, M.-C., Huang, S.-H., 2003. Credit scoring and rejected instances reassigning through evolutionary computation techniques. Expert Systems with Applications 24 (4), 433–441. Chen, W., Ma, C., Ma, L., 2009. Mining the customer credit using hybrid support vector machine technique. Expert Systems with Applications 36 (4), 7611–7616.

Chrzanowska, M., Alfaro, E., Witkowska, D., 2009. The individual borrowers recognition: Single and ensemble trees. Expert Systems with Applications 36 (3 PART 2), 6409– 6414. Chuang, C.-L., Huang, S.-T., 2011. A hybrid neural network approach for credit scoring. Expert Systems 28 (2), 185–196. Chuang, C.-L., Lin, R.-H., 2009. Constructing a reassigning credit scoring model. Expert Systems with Applications 36 (2 PART 1), 1685–1694. Cubiles-De-La-Vega, M.-D., Blanco-Oliver, A., Pino-Mej´ıas, R., Lara-Rubio, J., 2013. Improving the management of microfinance institutions by using credit scoring models based on statistical learning techniques. Expert Systems with Applications 40 (17), 6910–6917. Deng, Z., Huye, B., He, P., Li, Y., Li, P., 2015. An artificial immune network classification algorithm for credit scoring. Journal of Information and Computational Science 12 (11), 4263–4270. DeYoung, R., Frame, W., Glennon, D., Nigro, P., 2011. The information revolution and small business lending: The missing evidence. Journal of Financial Services Research 39 (41306), 19–33. Dong, Y., Hao, X., Yu, C., 2011. Comparison of statistical and artificial intelligence methodologies in small-businesses’ credit assessment based on daily transaction data. ICIC Express Letters 5 (5), 1725–1730. Dryver, A., Sukkasem, J., 2009. Validating risk models with a focus on credit scoring models. Journal of Statistical Computation and Simulation 79 (2), 181–193. Durand, D., 1941. Risk elements in consumer instalment financing. In: National Bureau of Economics. New York. Efromovich, S., 2010. Oracle inequality for conditional density estimation and an actuarial example. Annals of the Institute of Statistical Mathematics 62 (2), 249–275. Einav, L., Jenkins, M., Levin, J., 2013. The impact of credit scoring on consumer lending. RAND Journal of Economics 44 (2), 249–274. Falangis, K., Glen, J., 2010. Heuristics for feature selection in mathematical programming discriminant analysis models. Journal of the Operational Research Society 61 (5), 804– 812. Feng, L., Yao, Y., Jin, B., 2010. Research on credit scoring model with svm for network management. Journal of Computational Information Systems 6 (11), 3567–3574.

Ferreira, P., Louzada, F., Diniz, C., 2015. Credit scoring modeling with state-dependent sample selection: A comparison study with the usual logistic modeling. Pesquisa Op- eracional 35 (1), 39–56. Figini, S., Uberti, P., 2010. Model assessment for predictive classification models. Com- munications in Statistics - Theory and Methods 39 (18), 3238–3244. Finlay, S., 2008. Towards profitability: A utility approach to the credit scoring problem. Journal of the Operational Research Society 59 (7), 921–931. Finlay, S., 2009. Are we modelling the right thing? the impact of incorrect problem specification in credit scoring. Expert Systems with Applications 36 (5), 9065–9071. Finlay, S., 2010. Credit scoring for profitability objectives. European Journal of Opera- tional Research 202 (2), 528–537. Finlay, S., 2011. Multiple classifier architectures and their application to credit risk as- sessment. European Journal of Operational Research 210 (2), 368–378. Fisher, R. A., 1986. The use of multiple measurements in taxonomic problems. Annals of Eugenics 7, 179–188. Florez-Lopez, R., Ramon-Jeronimo, J., 2015. Enhancing accuracy and interpretability of ensemble strategies in credit risk assessment. a correlated-adjusted decision forest proposal. Expert Systems with Applications 42 (13), 5737–5753. Friedman, N., Geiger, D., Goldszmidt, M., 1997. Bayesian network classifiers. Machine Learning 29(2-3), 131–163. Garcia, V., Marques, A., Sanchez, J., 2014. An insight into the experimental design for credit risk and corporate bankruptcy prediction systems. Journal of Intelligent Infor- mation Systems 44 (1), 159–189. Gemela, J., 2001. Financial analysis using bayesian networks. Applied Stochastic Models in Business and Industry 17 (1), 57–67. Gestel, T., Baesens, B., Suykens, J., Van den Poel, D., Baestaens, D.-E., Willekens, M., 2006. Bayesian kernel based classification for financial distress detection. European Journal of Operational Research 172 (3), 979–1003. Giudici, P., 2001. Bayesian data mining, with application to benchmarking and credit scoring. Applied Stochastic Models in Business and Industry 17 (1), 69–81. Gzyl, H., Ter Horst, E., Molina, G., 2015. Application of the method of maximum en- tropy in the mean to classification problems. Physica A: Statistical Mechanics and its Applications 437, 101–108.

Hachicha, W., Ghorbel, A., 2012. A survey of control-chart pattern-recognition literature (1991–2010) based on a new conceptual classification scheme. Computers & Industrial Engineering 63 (1), 204–222. Han, J., Kamber, M., Pei, J., 2006. Data mining: concepts and techniques. Morgan kaufmann. Hand, D., 2001a. Modelling consumer credit risk. IMA Journal Management Mathematics 12 (2), 139–155. Hand, D., 2001b. Modelling consumer credit risk. IMA Journal Management Mathematics 12 (2), 139–155. Hand, D., 2005a. Good practice in retail credit scorecard assessment. Journal of the Operational Research Society 56 (9), 1109–1117. Hand, D., 2005b. Supervised classification and tunnel vision. Applied Stochastic Models in Business and Industry 21 (2), 97–109. Hand, D., 2006. Classifier technology and the illusion of progress. Statistical Science 21 (9), 1–14. Hand, D., Henley, W., 1997. Statistical classification methods in consumer credit scoring: A review. Journal of the Royal Statistical Society. Series A: Statistics in Society 160 (3), 523–541. Hand, D., Kelly, M., 2002. Superscorecards. IMA Journal Management Mathematics 13 (4), 273–281. Hardle, W., Mammen, E., Muller, M., 1998. Testing parametric versus semiparametric modeling in generalized linear models. Journal of the American Statistical Association 93 (444), 1461–1474. Harris, T., 2015. Credit scoring using the clustered support vector machine. Expert Sys- tems with Applications 42 (2), 741–750. He, J., Zhang, Y., Shi, Y., Huang, G., 2010. Domain-driven classification based on multiple criteria and multiple constraint-level programming for intelligent credit scoring. IEEE Transactions on Knowledge and Data Engineering 22 (6), 826–838. Hens, A., Tiwari, M., 2012. Computational time reduction for credit scoring: An in- tegrated approach based on support vector machine and stratified sampling method. Expert Systems with Applications 39 (8), 6774–6781. Hofer, V., 2015. Adapting a classification rule to local and global shift when only unla- belled data are available. European Journal of Operational Research 243 (1), 177–189.

Hofer, V., Krempl, G., 2013. Drift mining in data: A framework for addressing drift in classification. Computational Statistics and Data Analysis 57 (1), 377–391. Hoffmann, F., Baesens, B., Martens, J., Put, F., Vanthienen, J., 2002. Comparing a genetic fuzzy and a neurofuzzy classifier for credit scoring. International Journal of Intelligent Systems 17 (11), 1067–1083. Hoffmann, F., Baesens, B., Mues, C., Van, Gestel, T., Vanthienen, J., 2007. Inferring descriptive and approximate fuzzy rules for credit scoring using evolutionary algorithms. European Journal of Operational Research 177 (1), 540–555. Hsieh, N.-C., 2005. Hybrid mining approach in the design of credit scoring models. Expert Systems with Applications 28 (4), 655–665. Hsieh, N.-C., Hung, L.-P., 2010. A data driven ensemble classifier for credit scoring anal- ysis. Expert Systems with Applications 37 (1), 534–545. Hu, Y.-C., Ansell, J., 2007. Measuring retail company performance using credit scoring techniques. European Journal of Operational Research 183 (3), 1595–1606. Hu, Y.-C., Ansell, J., 2009. Retail default prediction by using sequential minimal opti- mization technique. Journal of Forecasting 28 (8), 651–666. Huang, C.-L., Chen, M.-C., Wang, C.-J., 2007. Credit scoring with a data mining approach based on support vector machines. Expert Systems with Applications 33 (4), 847–856. Huang, J.-J., Tzeng, G.-H., Ong, C.-S., 2006a. Two-stage genetic programming (2SGP) for the credit scoring model. Applied Mathematics and Computation 174 (2), 1039– 1053. Huang, Y.-M., Hung, C.-M., Jiau, H., 2006b. Evaluation of neural networks and data mining methods on a credit assessment task for class imbalance problem. Nonlinear Analysis: Real World Applications 7 (4), 720–747. Huysmans, J., Baesens, B., Vanthienen, J., Van Gestel, T., 2006. Failure prediction with self organizing maps. Expert Systems with Applications 30 (3), 479–487. John, G., Miller, P., Kerber, R., 1996. Stock selection using rule induction. IEEE Expert- Intelligent Systems and their Applications 11 (5), 52–58. Jung, K., Thomas, L., 2008. A note on coarse classifying in acceptance scorecards. Journal of the Operational Research Society 59 (5), 714–718. Kao, L.-J., Chiu, C.-C., Chiu, F.-Y., 2012. A bayesian latent variable model with classifi- cation and regression tree approach for behavior and credit scoring. Knowledge-Based Systems 36, 245–252.

Karlis, D., Rahmouni, M., 2007. Analysis of defaulters’ behaviour using the poisson- mixture approach. IMA Journal Management Mathematics 18 (3), 297–311. Kennedy, K., Mac Namee, B., Delany, S., O’Sullivan, M., Watson, N., 2013a. A window of opportunity: Assessing behavioural scoring. Expert Systems with Applications 40 (4), 1372–1380. Kennedy, K., Namee, B., Delany, S., 2013b. Using semi-supervised classifiers for credit scoring. Journal of the Operational Research Society 64 (4), 513–529. Khashei, M., Rezvan, M., Hamadani, A., Bijari, M., 2013. A bi-level neural-based fuzzy classification approach for credit scoring problems. Complexity 18 (6), 46–57. Kocenda, E., Vojtek, M., 2011. Default predictors in retail credit scoring: Evidence from czech banking data. Emerging Markets Finance and Trade 47 (6), 80–98. Kolbe, R., Brunette, M., 1991. Content analysis research: An examination of applications with directives for improving research, reliability and objectivity. Journal of Consumer Research 18 (2), 243–250. Koutanaei, F., Sajedi, H., Khanbabaei, M., 2015. A hybrid data mining model of fea- ture selection algorithms and ensemble learning classifiers for credit scoring. Journal of Retailing and Consumer Services 27, 11–23. Koza, J. R., 1992. Genetic programming: on the programming of computers by means of natural selection (complex adaptive systems). Kruppa, J., Schwarz, A., Arminger, G., Ziegler, A., 2013. Consumer credit risk: Individual probability estimates using machine learning. Expert Systems with Applications 40 (13), 5125–5131. Laha, A., 2007. Building contextual classifiers by integrating fuzzy rule based classification technique and k-nn method for credit scoring. Advanced Engineering Informatics 21 (3), 281–291. Lahsasna, A., Ainon, R., Wah, T., 2010a. Credit scoring models using soft computing methods: A survey. International Arab Journal of Information Technology 7 (2), 115– 123. Lahsasna, A., Ainon, R., Wah, T., 2010b. Enhancement of transparency and accuracy of credit scoring models through genetic fuzzy classifier. Maejo International Journal of Science and Technology 4 (1), 136–158. Lan, Y., Janssens, D., Chen, G., Wets, G., 2006. Improving associative classification by incorporating novel interestingness measures. Expert Systems with Applications 31 (1), 184–192.

Lee, T.-S., Chen, I.-F., 2005. A two-stage hybrid credit scoring model using artificial neural networks and multivariate adaptive regression splines. Expert Systems with Ap- plications 28 (4), 743–752. Lee, T.-S., Chiu, C.-C., Chou, Y.-C., Lu, C.-J., 2006. Mining the customer credit using classification and regression tree and multivariate adaptive regression splines. Compu- tational Statistics and Data Analysis 50 (4), 1113–1130. Lee, T.-S., Chiu, C.-C., Lu, C.-J., Chen, I.-F., 2002. Credit scoring using the hybrid neural discriminant technique. Expert Systems with Applications 23 (3), 245–254. Lessmann, S., Baesens, B., Seow, H.-V., Thomas, L., 2015. Benchmarking state-of-the-art classification algorithms for credit scoring: An update of research. European Journal of Operational Research 247 (1), 124–136. Li, H., Hand, D., 2002. Direct versus indirect credit scoring classifications. Journal of the Operational Research Society 53 (6), 647–654. Li, S.-T., Shiue, W., Huang, M.-H., 2006. The evaluation of consumer loans using support vector machines. Expert Systems with Applications 30 (4), 772–782. Liang, D., Tsai, C.-F., Wu, H.-T., 2014. The effect of feature selection on financial distress prediction. Knowledge-Based Systems 73 (1), 289–297. Ling, Y., Cao, Q., Zhang, H., 2012. Credit scoring using multi-kernel support vector ma- chine and chaos particle swarm optimization. International Journal of Computational Intelligence and Applications 11 (3), 12500198:1–12500198:13. Lisboa, P., Etchells, T., Jarman, I., Arsene, C., Aung, M., Eleuteri, A., Taktak, A., Am- brogi, F., Boracchi, P., Biganzoli, E., 2009. Partial logistic artificial neural network for competing risks regularized with automatic relevance determination. IEEE Transactions on Neural Networks 20 (9), 1403–1416. Little, R. J., Rubin, D. B., 2002. Statistical analysis with missing data. Liu, F., Hua, Z., Lim, A., 2015. Identifying future defaulters: A hierarchical bayesian method. European Journal of Operational Research 241 (1), 202–211. Liu, X., Fu, H., Lin, W., 2010. A modified support vector machine model for credit scoring. International Journal of Computational Intelligence Systems 3 (6), 797–803. Liu, Y., Schumann, M., 2005. Data mining feature selection for credit scoring models. Journal of the Operational Research Society 56 (9), 1099–1108.

Louzada, F., Anacleto-Junior, O., Candolo, C., Mazucheli, J., 2011. Poly-bagging predic- tors for classification modelling for credit scoring. Expert Systems with Applications 38 (10), 12717–12720. Louzada, F., Cancho, V., Roman, M., Leite, J., 2012a. A new long-term lifetime distribu- tion induced by a latent complementary risk framework. Journal of Applied Statistics 39 (10), 2209–2222. Louzada, F., Ferreira-Silva, P., Diniz, C., 2012b. On the impact of disproportional samples in credit scoring models: An application to a brazilian bank data. Expert Systems with Applications 39 (9), 8071–8078. Lu, H., Liyan, H., Hongwei, Z., 2013. Credit scoring model hybridizing artificial intelli- gence with logistic regression. Journal of Networks 8 (1), 253–261. Lucas, A., 2001. Statistical challenges in credit card issuing. Applied Stochastic Models in Business and Industry 17 (1), 69–81. Luo, S.-T., Cheng, B.-W., Hsieh, C.-H., 2009. Prediction model building with clustering- launched classification and support vector machines in credit scoring. Expert Systems with Applications 36 (4), 7562–7566. Madyatmadja, E., Aryuni, M., 2014. Comparative study of data mining model for credit card application scoring in bank. Journal of Theoretical and Applied Information Tech- nology 59 (2), 269–274. Majeske, K., Lauer, T., 2013. The bank loan approval decision from multiple perspectives. Expert Systems with Applications 40 (5), 1591–1598. Marcano-Cedeno, A., Marin-De-La-Barcena, A., Jimenez-Trillo, J., Pinuela, J., Andina, D., 2011. Artificial metaplasticity neural network applied to credit scoring. International Journal of Neural Systems 21 (4), 311–317. Marques, A., Garcia, V., Sanchez, J., 2012a. Exploring the behaviour of base classifiers in credit scoring ensembles. Expert Systems with Applications 39 (11), 10244–10250. Marques, A., Garcia, V., Sanchez, J., 2012b. Two-level classifier ensembles for credit risk assessment. Expert Systems with Applications 39 (12), 10916–10922. Marron, D., 2007. ’lending by numbers’: Credit scoring and the constitution of risk within american consumer credit. Economy and Society 36 (1), 103–133. Martens, D., Baesens, B., Van, Gestel, T., Vanthienen, J., 2007. Comprehensible credit scoring models using rule extraction from support vector machines. European Journal of Operational Research 183 (3), 1466–1476.

Martens, D., Van Gestel, T., De Backer, M., Haesen, R., Vanthienen, J., Baesens, B., 2010. Credit rating prediction using ant colony optimization. Journal of the Operational Research Society 61 (4), 561–573. Maznevski, M., Kemp, R., Overstreet, G., Crook, J., 2001. The power to borrow and lend: investigating the cultural context as part of the lending decision. Journal of the Operational Research Society 52 (9), 1045–1056. McDonald, R., Sturgess, M., Smith, K., Hawkins, M., Huang, E., 2012. Non-linearity of scorecard log-odds. International Journal of Forecasting 28 (1), 239–247. Mitchell, T. M., 1997. Machine learning. 1997. Burr Ridge, IL: McGraw Hill 45. Mues, C., Baesens, B., Files, C., Vanthienen, J., 2004. Decision diagrams in machine learn- ing: An empirical study on real-life credit-risk data. Expert Systems with Applications 27 (2), 257–264. Nieddu, L., Manfredi, G., D’Acunto, S., la, Regina, K., 2011. An optimal subclass detec- tion method for credit scoring. World Academy of Science, Engineering and Technology 75, 349–354. Niklis, D., Doumpos, M., Zopounidis, C., 2014. Combining market and accounting-based models for credit scoring using a classification scheme based on support vector machines. Applied Mathematics and Computation 234, 69–81. Nikolic, N., Zarkic-Joksimovic, N., Stojanovski, D., Joksimovic, I., 2013. The application of brute force logistic regression to corporate credit scoring models: Evidence from serbian financial statements. Expert Systems with Applications 40 (15), 5932–5944. Nurlybayeva, K., Balakayeva, G., 2013. Algorithmic scoring models. Applied Mathemat- ical Sciences 7 (9-12), 571–586. Nwulu, N., Oroja, S., 2011. A comparison of different soft computing models for credit scoring. World Academy of Science, Engineering and Technology 78, 898–903. Nwulu, N., Oroja, S., Ilkan, M., 2012. A comparative analysis of machine learning tech- niques for credit scoring. Information 15 (10), 4129–4145. Ong, C.-S., Huang, J.-J., Tzeng, G.-H., 2005. Building credit scoring models using genetic programming. Expert Systems with Applications 29 (1), 41–47. Paleologo, G., Elisseeff, A., Antonini, G., 2010. Subagging for credit scoring models. European Journal of Operational Research 201 (2), 490–499.

Pang, S.-L., 2005. Study on credit scoring model and forecasting based on probabilistic neural network. Xitong Gongcheng Lilun yu Shijian/System Engineering Theory and Practice 25 (5), 43–48. Pavlidis, N., Tasoulis, D., Adams, N., Hand, D., 2012. Adaptive consumer credit classifi- cation. Journal of the Operational Research Society 63 (12), 1645–1654. Ping, Y., Yongheng, L., 2011. Neighborhood rough set and svm based hybrid credit scoring classifier. Expert Systems with Applications 38 (9), 11300–11304. Ravi, V., Krishna, M., 2014. A new online data imputation method based on general regression auto associative neural network. Neurocomputing 138, 106–113. RBNZ, S., March 2013. Statement of principles: Bank registration and supervision finan- cial stability. banking system handbook. Reddy, K., Ravi, V., 2013. Differential evolution trained kernel principal component wnn and kernel binary quantile regression: Application to banking. Knowledge-Based Sys- tems 39, 45–56. Rezac, M., 2011. Advanced empirical estimate of information value for credit scoring models. Acta Universitatis Agriculturae et Silviculturae Mendelianae Brunensis 59 (2), 267–274. ˇRez´aˇc, M., Toma, L., et al., 2013. Indeterminate values of target variable in development of credit scoring models. Acta Universitatis Agriculturae et Silviculturae Mendelianae Brunensis 61 (7), 2709–2716. Ripley, B. D., 1996. Pattern Recognition and Neural Networks. Cambridge University Press. Rohit, V. M., Kumar, S., Kumar, J., 2013. Basel II to basel III the way forward. Tech. rep., Infosys. Ruggieri, S., Pedreschi, D., Turini, F., 2010. Data mining for discrimination discovery. ACM Transactions on Knowledge Discovery from Data 4 (2). Saberi, M., Mirtalaie, M., Hussain, F., Azadeh, A., Hussain, O., Ashjari, B., 2013. A granular computing-based approach to credit scoring modeling. Neurocomputing 122, 100–115. Sadatrasou, S., Gholamian, M., Shahanaghi, K., 2015. An application of data mining classification and bi-level programming for optimal credit allocation. Decision Science Letters 4 (1), 35–50.

Sadatrasoul, S., Gholamian, M., Shahanaghi, K., 2015. Combination of feature selection and optimized fuzzy apriori rules: The case of credit scoring. International Arab Journal of Information Technology 12 (2), 138–145. Sarlin, P., 2014. A weighted som for classifying data with instance-varying importance. International Journal of Machine Learning and Cybernetics 5 (1), 101–110. Schapire, R. E., 1990. The strength of weak learnability. Machine learning 5 (2), 197–227. Setiono, R., Azcarraga, A., Hayashi, Y., 2015. Using sample selection to improve accuracy and simplicity of rules extracted from neural networks for credit scoring applications. International Journal of Computational Intelligence and Applications 14 (4). Setiono, R., Baesens, B., Mues, C., 2008. Recursive neural network rule extraction for data with mixed attributes. IEEE Transactions on Neural Networks 19 (2), 299–307. Setiono, R., Baesens, B., Mues, C., 2011. Rule extraction from minimal neural networks for credit card screening. International Journal of Neural Systems 21 (4), 265–276. Sharma, S., Osei-Bryson, K.-M., 2009. Framework for formal implementation of the busi- ness understanding phase of data mining projects. Expert Systems with Applications 36 (2 PART 2), 4114–4124. Shi, J., Zhang, S.-Y., Qiu, L.-M., 2013. Credit scoring by feature-weighted support vector machines. Journal of Zhejiang University: Science C 14 (3), 197–204. Shi, Y., 2009. Current research trend: Information technology and decision making in 2008. International Journal of Information Technology and Decision Making 8 (1), 1–5. Shi, Y., 2010. Multiple criteria optimization-based data mining methods and applications: A systematic survey. Knowledge and Information Systems 24 (3), 369–391. Sinha, A., Zhao, H., 2008. Incorporating domain knowledge into data mining classifiers: An application in indirect lending. Decision Support Systems 46 (1), 287–299. So, M., Thomas, L., Seow, H.-V., Mues, C., 2014. Using a transactor/revolver scorecard to make credit and pricing decisions. Decision Support Systems 59 (1), 143–151. Somol, P., Baesens, B., Pudil, P., Vanthienen, J., 2005. Filter- versus wrapper-based feature selection for credit scoring. International Journal of Intelligent Systems 20 (10), 985–999. Thomas, L., 2010. Consumer finance: Challenges for operational research. Journal of the Operational Research Society 61 (1), 41–52.

Thomas, L. C., Edelman, D., Crook, J., 2002. Credit Scoring and its applications. Mono- graphs on mathematical modeling and computation. SIAM. Tomczak, J., Zie¸ba, M., 2015. Classification restricted boltzmann machine for compre- hensible credit scoring model. Expert Systems with Applications 42 (4), 1789–1796. Tong, E., Mues, C., Thomas, L., 2012. Mixture cure models in credit scoring: If and when borrowers default. European Journal of Operational Research 218 (1), 132–139. Tsai, C.-F., 2008. Financial decision support using neural networks and support vector machines. Expert Systems 25 (4), 380–393. Tsai, C.-F., 2009. Feature selection in bankruptcy prediction. Knowledge-Based Systems 22 (2), 120–127. Tsai, C.-F., 2014. Combining cluster analysis with classifier ensembles to predict financial distress. Information Fusion 16 (1), 46–58. Tsai, C.-F., Hsu, Y.-F., Yen, D., 2014. A comparative study of classifier ensembles for bankruptcy prediction. Applied Soft Computing Journal 24, 977–984. Tsai, C.-F., Wu, J.-W., 2008. Using neural network ensembles for bankruptcy prediction and credit scoring. Expert Systems with Applications 34 (4), 2639–2649. Van Eyden, R., 1995. Statistical modelling versus neural networks in financial decision making. Neural Network World 5 (1), 99–108. Van Gestel, T., Martens, D., Baesens, B., Feremans, D., Huysmans, J., Vanthienen, J., 2007. Forecasting and analyzing insurance companies’ ratings. International Journal of Forecasting 23 (3), 513–529. Van Gool, J., Verbeke, W., Sercu, P., Baesens, B., 2012. Credit scoring for microfinance: Is it worth it? International Journal of Finance and Economics 17 (2), 103–123. Vapnik, V., 1998. Statistical learning theory. Verbraken, T., Bravo, C., Weber, R., Baesens, B., 2014. Development and application of consumer credit scoring models using profit-based classification measures. European Journal of Operational Research 238 (2), 505–513. Verstraeten, G., Van Den Poel, D., 2005. The impact of sample bias on consumer credit scoring performance and profitability. Journal of the Operational Research Society 56 (8), 981–992.

Vukovic, S., Delibasic, B., Uzelac, A., Suknovic, M., 2012. A case-based reasoning model that uses preference theory functions for credit scoring. Expert Systems with Applica- tions 39 (9), 8389–8395. Waad, B., Ghazi, B., Mohamed, L., 2013. A three-stage feature selection using quadratic programming for credit scoring. Applied Artificial Intelligence 27 (8), 721–742. Wang, G., Hao, J., Ma, J., Jiang, H., 2011. A comparative assessment of ensemble learning for credit scoring. Expert Systems with Applications 38 (1), 223–230. Wang, G., Ma, J., Huang, L., Xu, K., 2012a. Two credit scoring models based on dual strategy ensemble trees. Knowledge-Based Systems 26, 61–68. Wang, J., Hedar, A.-R., Wang, S., Ma, J., 2012b. Rough set and scatter search meta- heuristic based feature selection for credit scoring. Expert Systems with Applications 39 (6), 6123–6128. Wang, Y., Wang, S., Lai, K., 2005. A new fuzzy support vector machine to evaluate credit risk. IEEE Transactions on Fuzzy Systems 13 (6), 820–831. West, D., 2000. Neural network credit scoring models. Computers and Operations Re- search 27 (11-12), 1131–1152. Wolpert, D. H., 1992. Stacked generalization. Neural networks 5 (2), 241–259. Won, C., Kim, J., Bae, J., 2012. Using genetic algorithm based knowledge refinement model for dividend policy forecasting. Expert Systems with Applications 39 (18), 13472– 13479. Wu, D., Olson, D., Luo, C., 2014. A decision support approach for accounts receivable risk management. IEEE Transactions on Systems, Man, and Cybernetics: Systems 44 (12), 1624–1632. Wu, W.-W., 2011. Improving classification accuracy and causal knowledge for better credit decisions. International Journal of Neural Systems 21 (4), 297–309. Xiao, J., Xie, L., He, C., Jiang, X., 2012. Dynamic classifier ensemble model for customer classification with imbalanced class distribution. Expert Systems with Applications 39 (3), 3668–3675. Xiao, J., Zhu, B., Teng, G., He, C., Liu, D., 2014. One-step dynamic classifier ensemble model for customer value segmentation with missing values. Mathematical Problems in Engineering 2014.

Xiao, W., Zhao, Q., Fei, Q., 2006. A comparative study of data mining methods in consumer loans credit scoring management. Journal of Systems Science and Systems Engineering 15 (4), 419–435. Xiao, W.-B., Fei, Q., 2006. A study of personal credit scoring models on support vector machine with optimal choice of kernel function parameters. Xitong Gongcheng Lilun yu Shijian/System Engineering Theory and Practice 26 (10), 73–79. Xiong, T., Wang, S., Mayers, A., Monga, E., 2013. Personal bankruptcy prediction by mining credit card data. Expert Systems with Applications 40 (2), 665–676. Xu, X., Zhou, C., Wang, Z., 2009. Credit scoring algorithm based on link analysis ranking with support vector machine. Expert Systems with Applications 36 (2 PART 2), 2625– 2632. Yang, Y., 2007. Adaptive credit scoring with kernel learning methods. European Journal of Operational Research 183 (3), 1521–1536. Yang, Z., Wang, Y., Bai, Y., Zhang, X., 2004. Measuring scorecard performance. Lecture Notes in Computer Science (including subseries Lecture Notes in Artificial Intelligence and Lecture Notes in Bioinformatics) 3039, 900–906. Yap, B., Ong, S., Husain, N., 2011. Using data mining to improve assessment of credit worthiness via credit scoring models. Expert Systems with Applications 38 (10), 13274– 13283. Yu, J.-L., Li, H., 2011. On performance of feature normalization in classification with distance-based case-based reasoning. Recent Patents on Computer Science 4 (3), 203– 210. Zadeh, L. A., 1965. Fuzzy sets. Information and control 8 (3), 338–353. Zhang, D., Zhou, X., Leung, S., Zheng, J., 2010. Vertical bagging decision trees model for credit scoring. Expert Systems with Applications 37 (12), 7838–7843. Zhang, Z., Gao, G., Shi, Y., 2014. Credit risk evaluation using multi-criteria optimization classifier with kernel, fuzzification and penalty factors. European Journal of Operational Research 237 (1), 335–348. Zhao, Z., Xu, S., Kang, B., Kabir, M., Liu, Y., Wasinger, R., 2015. Investigation and im- provement of multi-layer perception neural networks for credit scoring. Expert Systems with Applications 42 (7), 3508–3516. Zhou, L., Lai, K., Yen, J., 2009. Credit scoring models with auc maximization based on weighted svm. International Journal of Information Technology and Decision Making 8 (4), 677–696.

Zhou, L., Lai, K., Yu, L., 2010. Least squares support vector machines ensemble models for credit scoring. Expert Systems with Applications 37 (1), 127–133. Zhu, H., Beling, P., Overstreet, G., 2002. A bayesian framework for the combination of classifier outputs. Journal of the Operational Research Society 53 (7), 719–727. Zhu, P., Hu, Q., 2013. Rule extraction from support vector machines based on consistent region covering reduction. Knowledge-Based Systems 42, 1–8. Zhu, X., Li, J., Wu, D., Wang, H., Liang, C., 2013. Balancing accuracy, complexity and interpretability in consumer credit decision making: A c-topsis classification approach. Knowledge-Based Systems 52, 258–267. Ziari, H., Leatham, D., Ellinger, P., 1997. Development of statistical discriminant math- ematical programming model via resampling estimation techniques. American Journal of Agricultural Economics 79 (4), 1352–1362. Zweig, M. H., Campbell, G., 1993. Receiver-operating characteristic (ROC) plots: a fun- damental evaluation tool in clinical medicine. Clinical Chemistry 29, 561–577.

### Appendix

Table A.1 Table A.1: List of questions and of possible responses to the proposed systematic review.

1. Which is the main objective of the paper?

6. Was missing values imputation performed?

a. proposing a new method for rating a. yes b. comparing traditional techniques b. no c. conceptual discussion d. feature selection

7. What is the number of datasets used in the paper?

e. literature review f. performance measures

8. Was performed exhaustive simulation study?

g. other issues a. yes b. no

2. What is the type of the main classification method?

a. neural networks

9. What is the type of validation of the approach?

b. support vector machine a. K-fold cross c. linear regression b. Handout d. trees c. train/validation/test e. logistic regression d. leave one out f. fuzzy e. other g. genetic h. discriminant analysis 10. What is the type of misclassification cost criterion? i. bayesian net a. ROC curve j. hybrid b. metrics based on confusion matrix k. combined c. both l. other d. other

3. Which type the datasets used?

11. Does the paper use the Australian or the German datasets? a. public a. yes b. particular b. no c. both 12. Which is the principal classification method used in comparison study?

4. Which is the type of the explanatory variables?

a. neural networks a. categorical b. support vector machine b. continuous c. linear regression c. mixed d. trees e. logistic regression

5. Does the paper perform variable selection methods?

f. fuzzy a. yes g. genetic b. no h. discriminant analysis i. bayesian net j. other

Table A.2 Table A.2: Indexing of 187 reviewed papers (1992-2015). Reviewed paper Q01 Q02 Q03 Q04 Q05 Q06 Q07 Q08 Q09 Q10 Q11 Q12 Van Eyden (1995) b a ae John et al. (1996) a b d Ziari et al. (1997) g d b c a b b b a b eh Hand and Henley (1997) e Bardos (1998) c h b a a b b c h Hardle et al. (1998) a e b c a b a b b e Banasik et al. (1999) c l b a b b b b a e West (2000) b a a c b b b a b adej Giudici (2001) a i a a a b a a d a i Maznevski et al. (2001) c Adams et al. (2001) b l b c b b a b Hand (2001a) c Lucas (2001) c Gemela (2001) e i i Li and Hand (2002) a b a b a b a b e Zhu et al. (2002) a i b c b aehi Lee et al. (2002) a j b c a b b a b aehj Hand and Kelly (2002) a c b a b b b b c Hoffmann et al. (2002) b f b c b b b b a b dfg Chen and Huang (2003) c ag a c a b b a a a ag Baesens et al. (2003) b hebaidl c c b b b b c a abdehij Banasik et al. (2003) a c c a a b b c b c Mues et al. (2004) a ag a a b a a adg Yang et al. (2004) f c Hand (2005b) c Berger et al. (2005) g Lee and Chen (2005) a j b c a a b a a b aehj Hsieh (2005) a j a c b b b a a a j Ong et al. (2005) b g a c b b b b adeg Verstraeten and Van Den Poel (2005) g e b c a b b b c e Baesens et al. (2005) b al b c b a b b a b aj Hand (2005a) f Liu and Schumann (2005) d b c a b b a a b de Somol et al. (2005) d l a b a b b a a Wang et al. (2005) b j c c a a b b abcej Lee et al. (2006) b k b a a a b c a b adehj Huang et al. (2006a) a g a c b b b b deg Huysmans et al. (2006) a j a c b b b b a b a Li et al. (2006) a b b c a b b a b ab Lan et al. (2006) f l a c b b b a a a adhi Gestel et al. (2006) a b b c a a b d c b beh Huang et al. (2006b) b a b a b a a a a b adi Xiao et al. (2006) b c c a a a a b bdehj Marron (2007) c Hoffmann et al. (2007) a k c c b b a b a a adghi Karlis and Rahmouni (2007) a c b c b b c b bcd Van Gestel et al. (2007) b b c a a b d b b bce Laha (2007) a f a c b b b b b a f Huang et al. (2007) a j a c a b b a b a abdgj Baxter et al. (2007) b b b a b b e a b bde Martens et al. (2007) b b a c b b b b b a b Hu and Ansell (2007) b b b a b b a c b abdei Yang (2007) a b b b a b b a b b be Setiono et al. (2008) a a c c b b b b b a ad Tsai and Wu (2008) a a a c b b b b b a a Jung and Thomas (2008) c Finlay (2008) b ec b c a b b c d b ce Continued on next page

Table 7 – Continued from previous page Paper Q01 Q02 Q03 Q04 Q05 Q06 Q07 Q08 Q09 Q10 Q11 Q12 Tsai (2008) b a c b b b b b a ab Abdou et al. (2008) b b c a b b b b b aeh Sinha and Zhao (2008) b b b b b b a c b deij Dryver and Sukkasem (2009) f e b b b a bd e Chuang and Lin (2009) a b a c b b b a b a b Shi (2009) a j a c a b b c b a adehj Xu et al. (2009) e Sharma and Osei-Bryson (2009) g Tsai (2009) d a a c a b b a b a a Chrzanowska et al. (2009) a d b c a b b b b b d Ben-David and Frank (2009) b b c b b b a bd b bdegij Chen et al. (2009) a j b c a b b b b b bdj Antonakis and Sfakianakis (2009) b i c c b b b b c a dehi Luo et al. (2009) b a c b b b a b a bgj Finlay (2009) b b c a b b c b b ceg Lisboa et al. (2009) a a b c b a a a b a Abdou (2009) b g b c a b b b b b gj Zhou et al. (2009) a b a c b b b a a a bcde Hu and Ansell (2009) b l b a a b b a cd b abdei Lahsasna et al. (2010b) a f a c a b b c b a abdfgj Thomas (2010) c Zhou et al. (2010) a b c c b b b c c a bdegij Figini and Uberti (2010) g Hsieh and Hung (2010) a k a c a b b a b a abi Shi (2010) e l b b b b a bd b Paleologo et al. (2010) a k b c a a b a a b abd Efromovich (2010) a c b b b a b c Martens et al. (2010) c l c Lahsasna et al. (2010a) e Finlay (2010) b b c b b b ab b b Falangis and Glen (2010) d l a a b a b a a Ruggieri et al. (2010) a l a c b b b d a He et al. (2010) a l c b b b b a a abd Chen and Li (2010) d a c a b b a c a b Feng et al. (2010) a b a c a b b b a b b Zhang et al. (2010) a k a c a b b a a a abd Liu et al. (2010) a j a c b b b b a a bgj Wang et al. (2011) b k c c b b b b a a abde Nieddu et al. (2011) a l a c b b b a a a de DeYoung et al. (2011) c Rezac (2011) g a b b Finlay (2011) a k b a a b b b a b deh Chuang and Huang (2011) a a a b a b b c a a aeh Dong et al. (2011) a b c b b b b b abdh Nwulu and Oroja (2011) b ab a b b b b b a a ab Marcano-Cedeno et al. (2011) a a b c a b b b a a a Setiono et al. (2011) a a b c b b b b c a adg Wu (2011) a i a c a b b a a a abdei Ping and Yongheng (2011) a j a c a b b a b a aehj Louzada et al. (2011) a k b c b b a b c b Yap et al. (2011) c ed b c a b b b c b de Yu and Li (2011) d Ka a c b b d b a Kocenda and Vojtek (2011) a ed b c a b b b a b de McDonald et al. (2012) d a b eh Chang and Yeh (2012) a l a c a b a a b a abdi Wang et al. (2012a) a k a b a b b a b a ade Burton (2012) c Xiao et al. (2012) a k c c b b b c c a a Bijak and Thomas (2012) g d b a a b a c b b de Brown and Mues (2012) b c c a b b a a a ade Continued on next page

Table 7 – Continued from previous page Paper Q01 Q02 Q03 Q04 Q05 Q06 Q07 Q08 Q09 Q10 Q11 Q12 Van Gool et al. (2012) e b c a b b b c b e Capotorti and Barbanera (2012) a j b a b b b b b j Tong et al. (2012) a l b c a a b a c b ej Wang et al. (2012b) d a c a b b a b a ade Hens and Tiwari (2012) a b a c a b b a b a abg Vukovic et al. (2012) a j a c b b b a b a j Louzada et al. (2012b) b e b c b b a b b b e Marques et al. (2012a) b k a a b b b a c a bdei Ling et al. (2012) a b a c a b b a b a abdegh Marques et al. (2012b) a k a c a b b a c b abde Louzada et al. (2012a) a l c c b b a d b e Akkoc (2012) a j b c a b b a c b aehj Nwulu et al. (2012) b ba ab Pavlidis et al. (2012) a j b c b b a e a b e Kao et al. (2012) a d b c b b b b b b abdeh Won et al. (2012) a g b a b b a b b b dg Setiono et al. (2015) a k a c b b b b c a a Florez-Lopez and Ramon-Jeronimo (2015) b k a c b b b a b a hejbda Gzyl et al. (2015) c l b jb Bahnsen et al. (2015) c d b c b b b c b b d Zhao et al. (2015) a a a c b b b c b a Harris (2015) a b c c b b b a c a ebj Koutanaei et al. (2015) a k b c a b a b b b daib Lessmann et al. (2015) e b Aryuni and Madyatmadja (2015) d i b b a b b b b Bravo et al. (2015) c b c b b b a a b ea Deng et al. (2015) a l a c b b b a b a ba Tomczak and Zie¸ba (2015) a l b c b b b a b a bade Sadatrasou et al. (2015) a j b c b b b b b Hofer (2015) c b b b b b e Ferreira et al. (2015) c e a b b b a b b b e Sadatrasoul et al. (2015) a j c c a b b b b a f Bravo and Maldonado (2015) c e b e Liu et al. (2015) a l b b a a b Wu et al. (2014) a j b b b b b b eda Verbraken et al. (2014) f b b ea Ravi and Krishna (2014) g a b b Zhang et al. (2014) a l c c b b a a a a bf Abell`an and Mantas (2014) a k a c b b b a b Niklis et al. (2014) a j b b b a b eb So et al. (2014) a c b b Liang et al. (2014) d a c a b b a b a ehgdi Tsai et al. (2014) b k a c b b b a b a bad Madyatmadja and Aryuni (2014) b b id Tsai (2014) a k a c b b b a b a aejd Bekhet and Eletter (2014) a a b c b b b b b b e Sarlin (2014) a l b b b b b b b Xiao et al. (2014) a k c c b a a a b b b Garcia et al. (2014) e b Saberi et al. (2013) a a c c a b b b d a ˇRez´aˇc et al. (2013) c d b Zhu et al. (2013) a l a c b b a b a hajbe Waad et al. (2013) d c c a b b a eiad Cubiles-De-La-Vega et al. (2013) a c a c a b a a a a Khashei et al. (2013) a a b c b b b a b b hjabd Nikolic et al. (2013) a e b c a b b b b b e Bravo et al. (2013) c Einav et al. (2013) a c Kruppa et al. (2013) a e b c a b b b d b ejd Kennedy et al. (2013b) a l a c b b b c d a ihejb Continued on next page

Table 7 – Continued from previous page Paper Q01 Q02 Q03 Q04 Q05 Q06 Q07 Q08 Q09 Q10 Q11 Q12 Majeske and Lauer (2013) a i b b b b Zhu and Hu (2013) a b a c a b a b b a b Shi et al. (2013) a b a c a b b a b a b Kennedy et al. (2013a) c e b d b Xiong et al. (2013) a b b c b b b b b b b Reddy and Ravi (2013) a j a c a a a b a Nurlybayeva and Balakayeva (2013) e Lu et al. (2013) a j a c a b b a c a bea Blanco et al. (2013) a a b c a b b a b b eha Hofer and Krempl (2013) c b c a b b b
