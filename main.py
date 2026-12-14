import summarizer

notes = """
The American Civil War was fought from 1861 to 1865 between the United States (the Union) and 11 seceding Southern states (the Confederacy), primarily over slavery, the expansion of slavery into new territories, and whether the nation was an indivisible union or a dissolvable confederation of states.

Key Causes & Spark

• Slavery & Sectionalism: The Southern economy relied heavily on enslaved labor for plantations (especially cotton), while the industrializing North largely used free labor. Clashes centered on whether slavery could spread to western territories.
• 1860 Election & Secession: Abraham Lincoln won the presidency in 1860 on a platform opposing slavery's expansion. Seven Deep South states seceded first, forming the Confederate States of America under President Jefferson Davis, with four more joining after fighting broke out.
• Fort Sumter (April 1861): Confederate forces fired on this federal fort in Charleston Harbor, South Carolina, officially starting the war.

Major Turning Points & Battles

• First Bull Run (1861): An early Confederate victory that showed the war would not be quick or easy.
• Antietam (1862): The bloodiest single day in American military history; the Union check gave Lincoln the opening to issue the Emancipation Proclamation (effective Jan 1, 1863), declaring enslaved people in Confederate-held areas free and shifting the war's moral aim.
• Gettysburg & Vicksburg (July 1863): Major Union victories that blunted Confederate momentum in the East and gave the Union control of the Mississippi River, splitting the Confederacy.
• Appomattox Court House (April 1865): Confederate Gen. Robert E. Lee surrendered to Union Gen. Ulysses S. Grant, effectively ending the war. Days later, on April 14–15, 1865, Lincoln was assassinated.

Scale & Aftermath

• Human Cost: Over 620,000 soldiers died (with total casualties—including wounded—reaching well over a million), and around 200,000 Black soldiers and sailors served in Union forces.
• Constitutional & Political Shifts: The 13th Amendment (1865) abolished slavery nationwide, followed by the 14th and 15th Amendments establishing citizenship/equal protection and voting rights for Black men. Federal authority expanded significantly.
• Reconstruction & Memory: The South faced severe physical and economic devastation while trying to rebuild and establish civil rights during Reconstruction, alongside long-lasting debates over race, federal vs. state power, and post-war memory.
"""

summary = summarizer.summarize(notes=notes)

print(summary)